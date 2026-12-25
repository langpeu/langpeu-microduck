[English](README.md) | **한국어**

# 서보 토크 해석

`docs/servo-selection.md` 의 숫자를 만드는 스크립트입니다.

```bash
pip install mujoco numpy scipy onnxruntime pandas
mkdir src && cd src
git clone https://github.com/axsystemshq/kryakva              axsystemshq_kryakva          # a355eb63
git clone https://github.com/exploreli/new_microduck          exploreli_new_microduck      # dc04012a
git clone https://github.com/pollen-robotics/microduck_rl     pollen-robotics_microduck_rl # 5cb94acc
git clone https://github.com/Rhoban/bam                       rhoban_bam                   # a3d02daa
cd .. && DUCK_SRC=$PWD/src python3 servo_torque.py    # verify static walk sole 중 골라서 실행 가능
python3 summarize.py
```

| 결과 파일 | 내용 |
|---|---|
| `results/verify_trace.csv` | kryakva 기준 트레이스와의 대조 |
| `results/static.csv` | 정지, 스쿼트, 한 발 자세의 관절 토크 |
| `results/walk.csv` | 보행 폐루프 (조건마다 5회, 15초) |
| `results/sole.csv` | 바닥 마찰, 발바닥 두께 오차 (조건마다 8회, 15초) |
| `results/summary.csv` | 서보별 여유 |

로봇 모델과 정책은 이 저장소에 넣지 않았습니다. 각 원본 저장소의 라이선스를 따릅니다.
