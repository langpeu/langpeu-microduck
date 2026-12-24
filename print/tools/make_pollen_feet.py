#!/usr/bin/env python3
"""Feet with Pollen's exact outside and kryakva's ankle joint: rigid foot (PLA+) and soft sole (TPU).
CC BY-NC-SA 4.0. Modified from Pollen Robotics Microduck, https://github.com/pollen-robotics/microduck_rl (foot, sole)
and kryakva (c) 2026 Alex, https://github.com/axsystemshq/kryakva (ankle joint, ribs).
usage: make_pollen_feet.py MICRODUCK_RL_DIR KRYAKVA_DIR PRINT_DIR [ASSEMBLY_STL_DIR]    needs: mujoco numpy trimesh manifold3d scipy shapely"""
import sys, pathlib
import numpy as np, trimesh, mujoco
from scipy.spatial import HalfspaceIntersection
from shapely.geometry import MultiPoint
from trimesh.transformations import rotation_matrix as Rm
RL, KR, OUT = map(pathlib.Path, sys.argv[1:4]); ASM = pathlib.Path(sys.argv[4]) if len(sys.argv) > 4 else None
E = dict(engine='manifold'); B = trimesh.boolean
U, D, I = (lambda *m: B.union(list(m), **E)), (lambda *m: B.difference(list(m), **E)), (lambda *m: B.intersection(list(m), **E))
H = trimesh.convex.convex_hull; sd = trimesh.proximity.signed_distance
def slab(a, b): m = trimesh.creation.box((200, 200, b-a)); m.apply_translation((0, 0, (a+b)/2)); return m
def inset(h, t):
    n = h.face_normals; o = (h.triangles_center*n).sum(1)
    return H(HalfspaceIntersection(np.unique(np.round(np.c_[n, -(o-t)], 5), axis=0), h.center_mass).intersections)
def left(xml, names):        # left foot parts in mm, axes of the zero pose, origin on the ankle axis
    m = mujoco.MjModel.from_xml_path(str(xml)); d = mujoco.MjData(m); mujoco.mj_forward(m, d); a = d.xanchor[m.joint('left_ankle').id]; out = {}
    for g in range(m.ngeom):
        if m.geom_type[g] != mujoco.mjtGeom.mjGEOM_MESH: continue
        k = m.geom_dataid[g]; n = m.mesh(k).name
        if n in names and n not in out:
            v = m.mesh_vert[m.mesh_vertadr[k]:][:m.mesh_vertnum[k]]; f = m.mesh_face[m.mesh_faceadr[k]:][:m.mesh_facenum[k]]
            out[n] = trimesh.Trimesh((v@d.geom_xmat[g].reshape(3, 3).T+d.geom_xpos[g]-a)*1000, f)
    return [out[n] for n in names]
ps, pf = left(RL/'src/mjlab_microduck/robot/microduck/robot_allcollisions.xml', ['sole_left__insert_molding', 'foot_left'])
kf, ka = left(KR/'training/model/robot_allcollisions.xml', ['foot_left', 'ankle_left'])
RIM, TOP = -12.1, -9.55     # top of the sole; face under the ankle
outer = H(I(ps, slab(-40, RIM)).vertices)
lo = H(I(pf, slab(-40, RIM-.4)).vertices); t = lo.vertices[lo.vertices[:, 2] > RIM-.45]; low = H(np.vstack([lo.vertices, t+[0, 0, .4]]))
band, lips = H(I(pf, slab(RIM, TOP)).vertices), H(pf.vertices)
sole = D(outer, low)
shell = U(D(low, inset(low, 2.2)), D(band, inset(H(np.vstack([band.vertices, low.vertices])), 2.2)))
floor = trimesh.creation.extrude_polygon(MultiPoint(inset(low, 2.0).vertices[:, :2]).convex_hull, 30); floor.apply_translation((0, 0, RIM-30))
shell = D(shell, floor)      # no closed floor: kryakva's ribs carry the sole
for s in ((.15, 0, 0), (-.15, 0, 0), (0, .15, 0), (0, -.15, 0), (0, 0, -.15), (0, 0, 0)): m = ka.copy(); m.apply_translation(s); shell = D(shell, m)
foot = U(I(kf, low, slab(-40, RIM)), I(kf, band, slab(RIM, TOP)), I(kf, lips, slab(TOP, 0)), shell)
foot = max(foot.split(only_watertight=False), key=lambda m: m.volume)
# checks
p = trimesh.sample.sample_surface(ps, 30000, seed=1)[0]; p = p[p[:, 2] < RIM-.2]; k = -sd(low, p) > 1.2; assert sd(outer, p)[k].max() < .1, 'the hull is not the outside of the sole'
q = trimesh.sample.sample_surface(outer, 20000, seed=2)[0]; w = -sd(low, q[q[:, 2] < RIM-.1]); print('sole wall mm: min %.2f median %.2f' % (w.min(), np.median(w)))
vol = lambda a, b: float(I(a, b).volume)
print('overlap mm3: ankle/foot %.3f foot/sole %.3f ankle/sole %.3f' % (vol(ka, foot), vol(foot, sole), vol(ka, sole)))
for a in (1, 3, 5, 10):
    r = []
    for f in (foot, kf): m = f.copy(); m.apply_transform(Rm(np.radians(a), [0, 1, 0], [-15.8, 0, -9.6])); r.append(vol(ka, m))
    print(f'  toe {a} deg down: new {r[0]:.2f}, original {r[1]:.2f}'); assert r[0] <= r[1]+.1
fn, fa = outer.face_normals, outer.area_faces; j = np.where(fn[:, 2] < -.9)[0]; n = fn[max(j, key=lambda i: fa[(fn@fn[i]) > .9999].sum())]      # the flat patch, 5 degrees from level
def bed(m): b = m.bounds; m.apply_translation([-(b[0, 0]+b[1, 0])/2, -(b[0, 1]+b[1, 1])/2, -b[0, 2]]); return m
def save(m, p):
    p.parent.mkdir(parents=True, exist_ok=True); m.export(p); r = trimesh.load(p); assert r.is_watertight and r.body_count == 1 and r.volume > 0, p; print(p.name, '%.2f cm3' % (r.volume/1000), r.extents.round(1))
for side, k in (('left', 1), ('right', -1)):
    f, s, nn = foot.copy(), sole.copy(), n*[1, k, 1]
    if k < 0:
        for m in (f, s): m.apply_transform(np.diag([1, -1, 1, 1.])); m.volume < 0 and m.invert()
    if ASM: ASM.mkdir(parents=True, exist_ok=True); f.export(ASM/f'foot_{side}.stl'); s.export(ASM/f'sole_{side}.stl')
    f.apply_transform(Rm(np.pi, [1, 0, 0])); s.apply_transform(Rm(np.arccos(-nn[2]), np.cross(nn, [0, 0, -1.])))      # joint side down; flat patch down
    save(bed(f), OUT/f'stl/foot_{side}_x1_PLAplus.stl'); save(bed(s), OUT/f'stl-tpu/sole_{side}_x1_TPU.stl')
