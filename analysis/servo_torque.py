#!/usr/bin/env python3
"""마이크로덕 관절 토크 분석: 정적(QP) + 보행 폐루프(MuJoCo + BAM 서보 모델).

사용법:  DUCK_SRC=<저장소를 받은 폴더> python3 servo_torque.py [verify] [static] [walk] [sole]
필요:    pip install mujoco numpy scipy onnxruntime
DUCK_SRC 아래에 있어야 하는 폴더 (커밋은 README.md 참고):
  axsystemshq_kryakva  exploreli_new_microduck  pollen-robotics_microduck_rl  rhoban_bam
결과:    results/*.csv
"""
import csv, importlib.util, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import mujoco
import numpy as np
from scipy.optimize import differential_evolution, lsq_linear
from scipy.spatial import ConvexHull

SRC = Path(os.environ.get("DUCK_SRC", "."))
OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(SRC / "rhoban_bam"))
from bam.model import load_model  # noqa: E402
from bam.mujoco import MujocoController  # noqa: E402

KRY = SRC / "axsystemshq_kryakva/training"
_s = importlib.util.spec_from_file_location("feetech_bam", KRY / "patches/files/src/mjlab_microduck/actuator/feetech_bam.py")
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)  # BAM 에 "hd1910" 등록

EXP = SRC / "exploreli_new_microduck"
MODELS = {
    "HD1910_kryakva": KRY / "model/robot_walk.xml",
    "XL330_pollen": SRC / "pollen-robotics_microduck_rl/src/mjlab_microduck/robot/microduck/robot_walk.xml",
    "XL330_exploreli": EXP / "mjlab_microduck/src/mjlab_microduck/robot/microduck/robot_walk.xml",
}
LEG = ["hip_yaw", "hip_roll", "hip_pitch", "knee", "ankle"]
HOME = dict(left_hip_yaw=0, left_hip_roll=-.0873, left_hip_pitch=-.3706, left_knee=-.0049, left_ankle=.3657,
            neck_pitch=.3491, head_pitch=.3491, head_yaw=0, head_roll=0,
            right_hip_yaw=0, right_hip_roll=.0873, right_hip_pitch=.3706, right_knee=.0049, right_ankle=-.3657)
G = 9.81


def write(name, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


# ------------------------------------------------------------------ 질량 추가
def add_mass(m, body, pos, dm):
    """바디 좌표 pos 에 점질량 dm [kg] 추가. 무게중심과 관성 텐서까지 갱신."""
    M, c, pos = m.body_mass[body], m.body_ipos[body].copy(), np.asarray(pos, float)
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, m.body_iquat[body])
    R = R.reshape(3, 3)
    par = lambda mm, r: mm * (r @ r * np.eye(3) - np.outer(r, r))
    c2 = (M * c + dm * pos) / (M + dm)
    I = R @ np.diag(m.body_inertia[body]) @ R.T + par(M, c - c2) + par(dm, pos - c2)
    ev, V = np.linalg.eigh(I)
    if np.linalg.det(V) < 0:
        V[:, 0] *= -1
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, V.flatten())
    m.body_mass[body], m.body_ipos[body], m.body_inertia[body], m.body_iquat[body] = M + dm, c2, ev, q


def modify(m, servo_dm=0.0, payload=0.0):
    """서보 15개 위치마다 servo_dm [kg], 몸통 원점 위 40 mm 에 payload [kg]."""
    for g in range(m.ngeom):
        if m.geom_dataid[g] < 0 or m.geom_contype[g]:
            continue
        if servo_dm and any(k in m.mesh(m.geom_dataid[g]).name for k in ("hd1910", "xl330")):
            add_mass(m, m.geom_bodyid[g], m.geom_pos[g], servo_dm)
    if payload:
        add_mass(m, m.body("trunk_base").id, [0, 0, .04], payload)
    mujoco.mj_setConst(m, mujoco.MjData(m))


def mesh_verts(m, g):
    """충돌 메시 꼭짓점 (바디 좌표)."""
    me = m.geom_dataid[g]
    v = m.mesh_vert[m.mesh_vertadr[me]:][:m.mesh_vertnum[me]]
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, m.geom_quat[g])
    return v @ R.reshape(3, 3).T + m.geom_pos[g]


# ------------------------------------------------------------------ 정적 해석
class Static:
    def __init__(self, key, servo_dm=0.0, payload=0.0):
        self.m = m = mujoco.MjModel.from_xml_path(str(MODELS[key]))
        modify(m, servo_dm, payload)
        self.d = d = mujoco.MjData(m)
        mujoco.mj_forward(m, d)
        self.jn = [m.joint(i).name for i in range(1, m.njnt)]
        self.qa = {n: m.jnt_qposadr[m.joint(n).id] for n in self.jn}
        self.va = {n: m.jnt_dofadr[m.joint(n).id] for n in self.jn}
        self.mass = m.body_mass.sum()
        self.sole = {}
        for s in ("left", "right"):  # 접지면: qpos0 에서 최저 0.5 mm 안 꼭짓점의 볼록 껍질
            g = m.geom(f"{s}_foot_collision").id
            b, v = m.geom_bodyid[g], mesh_verts(m, g)
            w = v @ d.xmat[b].reshape(3, 3).T
            k = w[:, 2] < w[:, 2].min() + 5e-4
            self.sole[s] = (b, v[k][ConvexHull(w[k][:, :2]).vertices])
        self.up_local = d.xmat[self.sole["left"][0]].reshape(3, 3).T @ np.array([0, 0, 1.])

    def set(self, joints, quat=(1, 0, 0, 0)):
        self.d.qpos[:], self.d.qvel[:] = 0, 0
        self.d.qpos[3:7] = quat
        for n, v in joints.items():
            self.d.qpos[self.qa[n]] = v
        mujoco.mj_forward(self.m, self.d)

    def corners(self, s):
        b, p = self.sole[s]
        return p @ self.d.xmat[b].reshape(3, 3).T + self.d.xpos[b]

    def knee_flexion(self):
        """물리적 무릎 굽힘각 [deg]. 0 = 다리를 완전히 편 상태 (시상면 투영)."""
        a = [self.d.xanchor[self.m.joint(f"left_{j}").id][[0, 2]] for j in ("hip_pitch", "knee", "ankle")]
        u, v = a[1] - a[0], a[2] - a[1]
        return np.degrees(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))

    def solve(self, mu=0.6):
        """양발 정지 평형: tau = 중력 - J^T f. f 는 마찰뿔 안에서 |tau|^2 이 가장 작은 분배."""
        m, d, cols = self.m, self.d, []
        for s in ("left", "right"):
            for p in self.corners(s)[::3]:
                J = np.zeros((3, m.nv))
                mujoco.mj_jac(m, d, J, None, p, self.sole[s][0])
                cols += [J.T @ np.array([a, b, 1.]) for a, b in ((mu, 0), (-mu, 0), (0, mu), (0, -mu))]
        C, b = np.array(cols).T, d.qfrc_bias
        W = 1e3
        x = lsq_linear(np.vstack([W * C[:6], C[6:], 1e-5 * np.eye(C.shape[1])]),
                       np.concatenate([W * b[:6], b[6:], np.zeros(C.shape[1])]), bounds=(0, np.inf), tol=1e-13, max_iter=500).x
        tau = b - C @ x
        return {n: tau[self.va[n]] for n in self.jn}, abs(tau[:6]).max()

    def crouch(self, knee_q, com_at=0.5):
        """몸통 수평, 양발 평평, 무릎 관절각 knee_q. 무게중심이 발 길이의 com_at 지점에 오는 엉덩이 각을 푼다."""
        def pose(hp):
            a = knee_q - hp  # 발바닥 수평 조건 (엉덩이 +y, 무릎 -y, 발목 +y 축)
            j = dict(HOME, left_hip_roll=0, right_hip_roll=0, left_knee=knee_q, right_knee=-knee_q,
                     left_hip_pitch=hp, right_hip_pitch=-hp, left_ankle=a, right_ankle=-a)
            self.set(j)
            return j

        def err(hp):
            pose(hp)
            x = self.corners("left")[:, 0]
            return self.d.subtree_com[0][0] - (x.min() + com_at * np.ptp(x))
        g = np.linspace(-1.57, 1.57, 158)
        e = np.array([err(v) for v in g])
        k = np.where(np.sign(e[1:]) != np.sign(e[:-1]))[0]
        if not len(k):
            return None
        k = min(k, key=lambda i: abs(g[i] + .37))
        lo, hi, el = g[k], g[k + 1], e[k]
        for _ in range(40):
            mid = (lo + hi) / 2
            if np.sign(err(mid)) == np.sign(el):
                lo = mid
            else:
                hi = mid
        j = pose(lo)
        assert np.ptp(self.corners("left")[:, 2]) < 1.5e-3, "발바닥이 수평이 아님"
        ok = all(self.m.jnt_range[self.m.joint(n).id][0] - 1e-6 <= v <= self.m.jnt_range[self.m.joint(n).id][1] + 1e-6 for n, v in j.items())
        return j, ok

    def single_leg(self, margin=0.001):
        """왼발 정지. 발목 롤 축이 없어 몸통을 기울여야만 무게중심이 발 위로 온다.
        전역 탐색으로 무게중심이 발 가장자리에서 margin 이상 안쪽인 최소토크 자세를 찾는다.
        부품 간섭은 발목 간격 60 mm 와 반대발 높이 5 mm 로만 근사한다."""
        names = [f"{s}_{j}" for s in ("left", "right") for j in LEG] + ["neck_pitch", "head_pitch", "head_roll", "head_yaw"]
        m, d, b = self.m, self.d, self.sole["left"][0]

        def place(x):
            j = dict(HOME, **dict(zip(names, x)))
            self.set(j)
            n = d.xmat[b].reshape(3, 3) @ self.up_local
            ax = np.cross(n, [0, 0, 1.])
            s = np.linalg.norm(ax)
            q = np.zeros(4)
            mujoco.mju_axisAngle2Quat(q, ax / s if s > 1e-9 else np.array([1., 0, 0]), np.arctan2(s, n[2]))
            self.set(j, q)

        def evaluate(x):
            place(x)
            L = self.corners("left")
            h = ConvexHull(L[:, :2])
            inside = -(h.equations[:, :2] @ d.subtree_com[0][:2] + h.equations[:, 2]).max()
            clear = self.corners("right")[:, 2].min() - L[:, 2].min() - .005
            gap = abs(d.xanchor[m.joint("left_ankle").id][1] - d.xanchor[m.joint("right_ankle").id][1]) - .06
            p = d.subtree_com[0].copy()
            p[2] = L[:, 2].mean()
            J = np.zeros((3, m.nv))
            mujoco.mj_jac(m, d, J, None, p, b)  # 한 발이면 접촉 합력이 유일: 무게중심 바로 아래 m*g
            return d.qfrc_bias - J.T @ np.array([0, 0, self.mass * G]), inside, 10 * max(0, -clear) + 10 * max(0, -gap)
        bounds = [tuple(m.jnt_range[m.joint(n).id]) for n in names]
        de = lambda f: differential_evolution(f, bounds, seed=0, maxiter=400, popsize=12, tol=1e-9, polish=False).x

        def f_in(x):
            _, ins, pen = evaluate(x)
            return -ins + pen

        def f_tau(x):
            t, ins, pen = evaluate(x)
            return np.abs(t[6:]).max() + 100 * max(0, margin - ins) + 100 * pen
        best_inside = -f_in(de(f_in))
        t, ins, pen = evaluate(de(f_tau))
        ok = ins > margin - 1e-4 and pen < 1e-5
        return {n: t[self.va[n]] for n in self.jn}, abs(t[:6]).max(), ins, best_inside, ok


CASES = [("HD1910_kryakva", 0, "HD-1910 (21 g)"), ("XL330_pollen", 0, "XL330 (18 g, Pollen 모델)"),
         ("HD1910_kryakva", .034, "STS3215 (55 g, 질량만 반영)"), ("HD1910_kryakva", .0362, "XL430 (57.2 g, 질량만 반영)")]


def static_job(a):
    key, dm, lab, pl = a
    S, rows = Static(key, dm, pl), []
    base = dict(case=lab, payload_g=round(pl * 1e3), mass_g=round(S.mass * 1e3, 1))
    val = lambda t: dict({n: round(max(abs(t[f"left_{n}"]), abs(t[f"right_{n}"])), 4) for n in LEG},
                         neck_pitch=round(abs(t["neck_pitch"]), 4), head_pitch=round(abs(t["head_pitch"]), 4))
    for kq in np.radians(np.arange(-75, 91, 15)):
        for com in (.35, .5, .65):
            c = S.crouch(kq, com)
            if c is None:
                continue
            f = S.knee_flexion()
            t, res = S.solve()
            rows.append(dict(base, pose="양발", knee_q_deg=round(np.degrees(kq)), knee_flex_deg=round(f, 1), com_frac=com, **val(t),
                             base_residual=f"{res:.1e}", in_joint_limits=c[1]))
    t, res, ins, best, ok = S.single_leg()
    rows.append(dict(base, pose="한발", com_frac=f"가장자리 안쪽 {ins*1e3:.1f} mm (기구 한계 {best*1e3:.1f} mm)",
                     **(val(t) if ok else {}), base_residual=f"{res:.1e}", in_joint_limits=ok))
    return rows


# ------------------------------------------------------------------ 보행 폐루프
def make_servo(kind, vin):
    if kind == "HD1910":  # kryakva 학습 설정: P=5, D=0, 지연 2~3 스텝, 유격 0.5도
        mdl = load_model(str(KRY / "actuators/hd1910_bam_bench1019_D0.json"))
        mdl.actuator.kp = 5.0
        lag, per, gap = (lambda r: int(r.choice([2, 3], p=[.75, .25]))), 4, np.radians(.5) / 2
    else:  # exploreli 학습 설정: BAM m6, kp 125, 1.75 A, 지연 3~6 스텝
        mdl = load_model(motor_name="xl330", model="m6")
        mdl.actuator.kp, mdl.actuator.max_current = 125.0, 1.75
        lag, per, gap = (lambda r: int(r.integers(3, 7))), 1, 0.0
    mdl.actuator.vin = vin
    return mdl, lag, per, gap


class Walker:
    """mu: 발-바닥 마찰계수. dz: (왼발, 오른발) 발바닥 두께 오차 [m], + 가 두꺼움."""

    def __init__(self, robot, vin, payload=0.0, seed=0, mu=1.0, dz=(0.0, 0.0)):
        import onnxruntime as ort
        o = ort.SessionOptions()
        o.intra_op_num_threads = 1
        onnx = KRY / "policies/walk_hd1910_p5_v2_iter7992_home5.onnx" if robot == "HD1910" else EXP / "microduck/src/agents/walk.onnx"
        self.sess = ort.InferenceSession(str(onnx), o)
        meta = self.sess.get_modelmeta().custom_metadata_map
        self.names = meta["joint_names"].split(",")
        if robot == "HD1910":
            ref = np.load(KRY / "policies/walk_hd1910_p5_v2_reference_trace.npz")
            self.home, self.al, self.lo, self.hi = ref["home"].astype(float), float(ref["alpha"]), ref["clip_lo"], ref["clip_hi"]
        else:
            self.home, self.al = np.array([float(v) for v in meta["default_joint_pos"].split(",")]), 1.0
            self.lo, self.hi = np.full(14, -10.), np.full(14, 10.)
        self.bam, self.lag, self.per, self.gap = make_servo(robot, vin)
        spec = mujoco.MjSpec.from_file(str(MODELS["HD1910_kryakva" if robot == "HD1910" else "XL330_exploreli"]))
        spec.worldbody.add_geom(type=mujoco.mjtGeom.mjGEOM_PLANE, size=[0, 0, .05], name="floor")
        for a in spec.actuators:
            a.set_to_motor()
            a.forcelimited, a.forcerange, a.ctrllimited, a.gear = True, (-3, 3), False, [1.0, 0, 0, 0, 0, 0]
        for j in spec.joints:
            if j.name in self.names:
                j.damping, j.frictionloss = np.zeros((3, 1)), 0.0
                j.solref_friction, j.solimp_friction = (-5.0e4, -2.0e2), (0.99, 0.9999, 0.001, 0.5, 2.0)
        self.m = m = spec.compile()
        m.opt.timestep = .005
        self.foot = [m.geom(f"{s}_foot_collision").id for s in ("left", "right")]
        d0 = mujoco.MjData(m)
        mujoco.mj_forward(m, d0)
        for g, e in zip(self.foot, dz):
            m.geom_condim[g], m.geom_priority[g], m.geom_friction[g, 0] = 3, 1, mu
            m.geom_pos[g] -= e * (d0.xmat[m.geom_bodyid[g]].reshape(3, 3).T @ np.array([0, 0, 1.]))
        modify(m, 0, payload)
        self.d, self.rng = mujoco.MjData(m), np.random.default_rng(seed)
        self.q = np.array([m.jnt_qposadr[m.joint(n).id] for n in self.names])
        self.v = np.array([m.jnt_dofadr[m.joint(n).id] for n in self.names])
        self.tb, self.gy, self.site = m.body("trunk_base").id, m.sensor("imu_ang_vel").adr[0], m.site("imu").id
        self.mass, self.ctl = m.body_mass.sum(), MujocoController(self.bam, self.names, m, self.d)
        self.reset()

    def reset(self):
        m, d = self.m, self.d
        mujoco.mj_resetData(m, d)
        d.qpos[2], d.qpos[self.q] = .5, self.home
        mujoco.mj_forward(m, d)
        d.qpos[2] -= min((mesh_verts(m, g) @ d.xmat[m.geom_bodyid[g]].reshape(3, 3).T + d.xpos[m.geom_bodyid[g]])[:, 2].min() for g in self.foot) - .001
        mujoco.mj_forward(m, d)
        self.ctl.reset()
        self.a, self.t, self.hist = np.zeros(14), self.home.copy(), [self.home.copy()] * 8
        self.rm, self.rmd = np.zeros(14), np.zeros(14)

    def obs(self, cmd):
        d = self.d
        R, S = d.xmat[self.tb].reshape(3, 3), d.site_xmat[self.site].reshape(3, 3)
        return np.concatenate([R.T @ (S @ d.sensordata[self.gy:self.gy + 3]), R.T @ np.array([0, 0, -1.]), d.qpos[self.q] - self.home,
                               d.qvel[self.v], self.a, cmd, np.zeros(10)]).astype(np.float32)

    def step(self, cmd, log=None):
        m, d, c = self.m, self.d, self.ctl
        self.a = self.sess.run(None, {"obs": self.obs(cmd)[None]})[0][0].astype(float)
        self.t = self.t + self.al * (np.clip(self.home + self.a, self.lo, self.hi) - self.t)
        L = self.lag(self.rng)
        for _ in range(4):
            if self.per == 1:
                L = self.lag(self.rng)
            self.hist = self.hist[1:] + [self.t.copy()]
            c.q_target[:] = self.hist[-1 - L]
            c.update()
            if self.gap:  # 기어 유격 (kryakva BacklashGapBamActuator 이식)
                tau, qd, h, dt = d.ctrl[c.act_indexes].copy(), d.qvel[self.v], self.gap, m.opt.timestep
                sd = np.sign(tau)
                eng = (sd != 0) & (self.rm * sd >= h - 1e-9)
                mf = self.rmd + tau / self.bam.armature.value * dt
                of = self.rm + (mf - qd) * dt
                self.rm, self.rmd = np.where(eng, sd * h, np.clip(of, -h, h)), np.where(eng | (abs(of) >= h), qd, mf)
                d.ctrl[c.act_indexes] = np.where(eng, tau, 0)
            mujoco.mj_step(m, d)
            if log is not None:
                s, fr = d.efc_type == mujoco.mjtConstraint.mjCNSTR_FRICTION_DOF.value, np.zeros(m.nv)
                np.add.at(fr, d.efc_id[s], d.efc_force[s])
                mot = d.qfrc_actuator[self.v]
                log.append((mot.copy(), mot + d.qfrc_passive[self.v] + fr[self.v], d.qvel[self.v].copy(), d.qpos[:3].copy(), d.xmat[self.tb][[0, 3]]))

    def run(self, cmd, T=20.0, settle=2.0):
        self.reset()
        cmd, log, fell = np.array(cmd, float), [], None
        for _ in range(int(settle / .02)):
            self.step(cmd * 0)
        for i in range(int(T / .02)):
            self.step(cmd, log)
            if self.d.xmat[self.tb][8] < .6 or self.d.qpos[2] < .06:
                fell = i * .02
                break
        return [np.array(x) for x in zip(*log)], fell


CMDS = {"정지": (0, 0, 0), "전진 0.3 m/s": (.3, 0, 0), "전진 0.4 m/s": (.4, 0, 0), "회전 0.5 rad/s": (0, 0, .5)}


def walk_job(a):
    cfg, cname, seed = a
    W = Walker(seed=seed, **cfg)
    (tm, tn, dq, p, xa), fell = W.run(CMDS[cname], T=15)
    yaw = np.unwrap(np.arctan2(xa[:, 1], xa[:, 0]))
    dur = len(p) * .005
    path = np.diff(p[::4, :2], axis=0)
    fwd = (path * np.stack([np.cos(yaw[::4][:-1]), np.sin(yaw[::4][:-1])], 1)).sum() / dur
    r = dict(robot=cfg["robot"], vin=cfg["vin"], payload_g=round(cfg.get("payload", 0) * 1e3), mu=cfg.get("mu", 1.0),
             dz_left_mm=cfg.get("dz", (0, 0))[0] * 1e3, dz_right_mm=cfg.get("dz", (0, 0))[1] * 1e3, mass_g=round(W.mass * 1e3, 1), cmd=cname, seed=seed,
             fell_s="" if fell is None else round(fell, 2), speed_mps=round(fwd, 3), yaw_rate=round((yaw[-1] - yaw[0]) / dur, 3))
    ab = np.abs(tn)
    for n in LEG + ["neck_pitch", "head_pitch"]:
        i = [k for k, x in enumerate(W.names) if x.endswith(n)]
        r[f"{n}_peak"] = round(ab[:, i].max(), 4)
        r[f"{n}_p99"] = round(max(np.percentile(ab[:, k], 99) for k in i), 4)
        r[f"{n}_rms"] = round(max(np.sqrt((tn[:, k] ** 2).mean()) for k in i), 4)
        r[f"{n}_motor_peak"] = round(np.abs(tm[:, i]).max(), 4)
        r[f"{n}_speed_p99"] = round(max(np.percentile(np.abs(dq[:, k]), 99) for k in i), 2)
    leg = [k for k, x in enumerate(W.names) if any(x.endswith(n) for n in LEG)]
    # 구동 방향(토크*속도>0) 표본 가운데 공칭 토크-속도 직선 tau <= stall*(1-|w|/w0) 를 넘는 비율
    drv = (tn[:, leg] * dq[:, leg]) > 0
    for lab, st, w0 in LINES:
        over = drv & (ab[:, leg] > st * np.clip(1 - np.abs(dq[:, leg]) / w0, 0, None))
        over |= ab[:, leg] > st
        r[f"over_{lab}_pct"] = round(100 * over.mean(), 3)
    return r


RPM = 2 * np.pi / 60
LINES = [("XL330_5V", .52, 103 * RPM), ("XL330_6V", .60, 123 * RPM), ("XL330_7V4외삽", .74, 151.7 * RPM), ("HD1910_6V", 1.177, 92 * RPM), ("HD1910_7V4", 1.471, 113 * RPM)]


def verify():
    """기준 트레이스 대조: 정책 출력, 목표각 필터, 같은 명령열을 넣은 폐루프의 통계."""
    r = np.load(KRY / "policies/walk_hd1910_p5_v2_reference_trace.npz")
    W, rows = Walker("HD1910", 7.4), []
    a = np.array([W.sess.run(None, {"obs": o[None]})[0][0] for o in r["obs"]])
    rows.append(dict(check="정책 출력 최대오차 [rad]", trace=0, sim=float(abs(a - r["a"]).max())))
    t, T = r["home"].astype(float), []
    for x in r["a"]:
        t = t + W.al * (np.clip(r["home"] + x, W.lo, W.hi) - t)
        T.append(t)
    rows.append(dict(check="목표각 필터 최대오차 [rad]", trace=0, sim=float(abs(np.array(T) - r["target"]).max())))
    Q, A = [], []
    for s in range(5):
        W = Walker("HD1910", 7.4, seed=s)
        qa = [(W.step(c), W.d.qpos[W.q].copy(), W.t.copy())[1:] for c in r["cmd"]]
        Q.append([x[0] for x in qa])
        A.append([x[1] for x in qa])
    Q, A = np.array(Q), np.array(A)

    def freq(x):
        n = len(x) * 8
        return np.fft.rfftfreq(n, .02)[np.argmax(abs(np.fft.rfft((x - x.mean()) * np.hanning(len(x)), n)))]
    for lab, sl in (("전진 0.3", slice(120, 300)), ("회전 0.5", slice(320, 400))):
        for j in LEG[1:]:
            i = W.names.index("left_" + j)
            rows.append(dict(check=f"{lab} left_{j} 각도 표준편차 [rad]", trace=float(r["q"][sl, i].std()), sim=float(Q[:, sl, i].std(1).mean())))
            rows.append(dict(check=f"{lab} left_{j} 추종오차 표준편차 [rad]", trace=float((r["target"] - r["q"])[sl, i].std()), sim=float((A - Q)[:, sl, i].std(1).mean())))
        i = W.names.index("left_hip_pitch")
        rows.append(dict(check=f"{lab} 보행 주파수 [Hz]", trace=float(freq(r["q"][sl, i])), sim=float(np.mean([freq(q[sl, i]) for q in Q]))))
    write("verify_trace.csv", rows)
    for x in rows:
        print(x)


if __name__ == "__main__":
    todo = sys.argv[1:] or ["verify", "static", "walk", "sole"]
    if "verify" in todo:
        verify()
    with ProcessPoolExecutor() as ex:
        if "static" in todo:
            jobs = [(k, dm, lab, pl) for k, dm, lab in CASES for pl in (0, .1, .2)]
            write("static.csv", [r for rows in ex.map(static_job, jobs) for r in rows])
        if "walk" in todo:
            cfgs = [dict(robot="HD1910", vin=v, payload=p) for v, p in ((7.4, 0), (7.4, .1), (7.4, .2), (6.0, 0))]
            cfgs += [dict(robot="XL330", vin=v, payload=p) for v, p in ((7.4, 0), (7.4, .1), (7.4, .2), (6.0, 0), (5.0, 0))]
            write("walk.csv", list(ex.map(walk_job, [(c, n, s) for c in cfgs for n in CMDS for s in range(5)])))
        if "sole" in todo:
            cfgs = [dict(robot="HD1910", vin=7.4, mu=mu) for mu in (.2, .3, .4, .5, .6, .7, .85, 1.0, 1.15, 1.3, 1.6)]
            cfgs += [dict(robot="HD1910", vin=7.4, dz=(z * 1e-3, z * 1e-3)) for z in (-2, -1, 1, 2)]
            cfgs += [dict(robot="HD1910", vin=7.4, dz=(z * 1e-3, 0)) for z in (-2, -1, 1, 2)]
            write("sole.csv", list(ex.map(walk_job, [(c, n, s) for c in cfgs for n in CMDS for s in range(8)])))
