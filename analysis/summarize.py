#!/usr/bin/env python3
"""results/static.csv, walk.csv 에서 서보별 여유를 계산해 results/summary.csv 로 저장."""
from pathlib import Path
import pandas as pd
R = Path(__file__).resolve().parent / "results"
K = 0.0980665
# 이름, 전압, 스톨, 정격(없으면 None), 정적 사례, 보행 로봇, 보행 전압, 출처
S = [("XL330-M288-T", 5.0, .52, None, "XL330", "XL330", 5.0, "ROBOTIS e-manual"),
     ("XL330-M288-T", 6.0, .60, None, "XL330", "XL330", 6.0, "ROBOTIS e-manual"),
     ("XL330-M288-T", 7.4, .74, None, "XL330", "XL330", 7.4, "6 V 값의 전압 비례 외삽(정격 초과)"),
     ("HD-1910-C001", 6.0, 12 * K, 3.0 * K, "HD-1910", "HD1910", 6.0, "Feetech 규격서"),
     ("HD-1910-C001", 7.4, 15 * K, 3.7 * K, "HD-1910", "HD1910", 7.4, "Feetech 규격서"),
     ("STS3215-C001", 7.4, 19.5 * K, 5.0 * K, "STS3215", None, None, "판매처 표기"),
     ("XL430-W250-T", 7.4, 1.0 * 7.4 / 9, None, "XL430", None, None, "ROBOTIS 9 V 값의 전압 비례 외삽"),
     ("XL430-W250-T", 11.1, 1.4, None, "XL430", None, None, "ROBOTIS e-manual(3S 필요)")]
J = ["hip_yaw", "hip_roll", "hip_pitch", "knee", "ankle"]
st, wk, out = pd.read_csv(R / "static.csv"), pd.read_csv(R / "walk.csv"), []
for n, v, stall, rated, sc, rob, rv, src in S:
    for pl in (0, 100, 200):
        a = st[st.case.str.startswith(sc) & (st.payload_g == pl) & st.in_joint_limits.astype(str).eq("True")]
        two = a[a.pose == "양발"]
        r = dict(servo=n, volt=v, stall_Nm=round(stall, 3), rated_Nm=None if rated is None else round(rated, 3), payload_g=pl, robot_mass_g=a.mass_g.iloc[0],
                 squat_knee90_Nm=two[two.knee_flex_deg.between(87, 90)].knee.max(), squat_worst_Nm=two[J].max().max(), single_leg_Nm=a[a.pose == "한발"][J].max().max())
        r["squat_worst_pct_stall"] = round(100 * r["squat_worst_Nm"] / stall, 1)
        if rated: r["squat_worst_pct_rated"] = round(100 * r["squat_worst_Nm"] / rated, 1)
        w = wk[(wk.robot == rob) & (wk.vin == rv) & (wk.payload_g == pl)] if rob else wk[:0]
        if len(w):
            for s in ("rms", "p99", "peak"):
                c = w[[f"{j}_{s}" for j in J]]
                r[f"walk_{s}_Nm"], r[f"walk_{s}_joint"] = c.max().max(), c.max().idxmax().rsplit("_", 1)[0]
                r[f"walk_{s}_pct_stall"] = round(100 * c.max().max() / stall, 1)
            if rated: r["walk_rms_pct_rated"] = round(100 * r["walk_rms_Nm"] / rated, 1)
            r["falls"] = int(w.fell_s.notna().sum()); r["runs"] = len(w)
        out.append(dict(r, stall_source=src))
d = pd.DataFrame(out); d.to_csv(R / "summary.csv", index=False)
print(d.drop(columns=["stall_source"]).to_string())
