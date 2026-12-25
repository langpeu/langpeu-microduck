#!/usr/bin/env python3
"""Checks the ONNX policies in software/kryakva/policies without a robot.

    pip install numpy onnxruntime
    python3 scripts/check_policies.py

1) the three policies open in onnxruntime with 61 inputs and 14 outputs
2) home, clip_lo and clip_hi in runtime.json have the output length and match the reference recording (npz)
3) the walk policy, rerun on the 500 recorded ticks, gives the same actions (a) and filtered targets (target)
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
check(len(files) == 3, f"{len(files)} policy files")

for f in files:
    s = ort.InferenceSession(str(f), providers=["CPUExecutionProvider"])
    i, o = s.get_inputs(), s.get_outputs()
    out = s.run(None, {i[0].name: np.zeros((1, OBS), np.float32)})[0]
    check(len(i) == 1 and i[0].shape[-1] == OBS and out.shape == (1, ACT) and np.isfinite(out).all(),
          f"{f.name}: input {i[0].name}{i[0].shape} -> output {o[0].name}{o[0].shape}")
    m = json.loads((DIR / (f.stem + ".runtime.json")).read_text())
    check(all(len(m[k]) == ACT for k in ("home", "clip_lo", "clip_hi")), f"{f.stem}.runtime.json: joint arrays of length {ACT}")
    check(all(np.allclose(m[k], ref[k], atol=1e-6) for k in ("home", "clip_lo", "clip_hi"))
          and np.isclose(m["target_alpha"], ref["alpha"]) and m["action_scale"] == ref["scale"],
          f"{f.stem}.runtime.json: values match the reference recording")

s = ort.InferenceSession(str(next(DIR.glob("walk_*.onnx"))), providers=["CPUExecutionProvider"])
name = s.get_inputs()[0].name
a = np.concatenate([s.run(None, {name: x[None]})[0] for x in ref["obs"]])
err = np.abs(a - ref["a"]).max()
check(err < 1e-3, f"walk actions reproduced: largest error over 500 ticks {err:.2e} rad")

raw = np.clip(ref["home"] + ref["scale"] * a, ref["clip_lo"], ref["clip_hi"])
t = ref["target"]
pred = t[:-1] + ref["alpha"] * (raw[1:] - t[:-1])
err = np.abs(pred - t[1:]).max()
check(err < 1e-3, f"target filter reproduced: largest error {err:.2e} rad")

print("\nResult:", "all passed" if not bad else f"{bad} failed")
sys.exit(bool(bad))
