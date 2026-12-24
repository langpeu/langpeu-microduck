#!/usr/bin/env python3
"""software/kryakva/policies 의 ONNX 정책을 로봇 없이 점검합니다.

    pip install numpy onnxruntime
    python3 scripts/check_policies.py

1) 세 정책이 onnxruntime 에서 열리고 입력 61 / 출력 14 인지
2) runtime.json 의 home, clip_lo, clip_hi 길이가 출력과 같고 기준 기록(npz)과 값이 맞는지
3) walk 정책을 기준 기록 500틱에 다시 돌려 행동(a)과 필터를 거친 목표각(target)이 재현되는지
"""
import json
import pathlib
import sys

import numpy as np
import onnxruntime as ort

DIR = pathlib.Path(__file__).resolve().parent.parent / "software" / "kryakva" / "policies"
OBS, ACT = 61, 14
bad = 0


def check(ok, text):
    global bad
    bad += not ok
    print(("OK   " if ok else "FAIL ") + text)


ref = np.load(DIR / "walk_hd1910_p5_v2_reference_trace.npz", allow_pickle=False)
files = sorted(DIR.glob("*.onnx"))
check(len(files) == 3, f"정책 파일 {len(files)}개")

for f in files:
    s = ort.InferenceSession(str(f), providers=["CPUExecutionProvider"])
    i, o = s.get_inputs(), s.get_outputs()
    out = s.run(None, {i[0].name: np.zeros((1, OBS), np.float32)})[0]
    check(len(i) == 1 and i[0].shape[-1] == OBS and out.shape == (1, ACT) and np.isfinite(out).all(),
          f"{f.name}: 입력 {i[0].name}{i[0].shape} → 출력 {o[0].name}{o[0].shape}")
    m = json.loads((DIR / (f.stem + ".runtime.json")).read_text())
    check(all(len(m[k]) == ACT for k in ("home", "clip_lo", "clip_hi")), f"{f.stem}.runtime.json: 관절 배열 길이 {ACT}")
    check(all(np.allclose(m[k], ref[k], atol=1e-6) for k in ("home", "clip_lo", "clip_hi"))
          and np.isclose(m["target_alpha"], ref["alpha"]) and m["action_scale"] == ref["scale"],
          f"{f.stem}.runtime.json: 기준 기록과 값 일치")

s = ort.InferenceSession(str(next(DIR.glob("walk_*.onnx"))), providers=["CPUExecutionProvider"])
name = s.get_inputs()[0].name
a = np.concatenate([s.run(None, {name: x[None]})[0] for x in ref["obs"]])
err = np.abs(a - ref["a"]).max()
check(err < 1e-3, f"walk 행동 재현: 500틱 최대 오차 {err:.2e} rad")

raw = np.clip(ref["home"] + ref["scale"] * a, ref["clip_lo"], ref["clip_hi"])
t = ref["target"]
pred = t[:-1] + ref["alpha"] * (raw[1:] - t[:-1])
err = np.abs(pred - t[1:]).max()
check(err < 1e-3, f"목표각 필터 재현: 최대 오차 {err:.2e} rad")

print("\n결과:", "모두 통과" if not bad else f"{bad}개 실패")
sys.exit(bool(bad))
