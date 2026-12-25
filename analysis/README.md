**English** | [한국어](README.ko.md)

# Servo torque analysis

These scripts produce the numbers in `docs/servo-selection.md`.

```bash
pip install mujoco numpy scipy onnxruntime pandas
mkdir src && cd src
git clone https://github.com/axsystemshq/kryakva              axsystemshq_kryakva          # a355eb63
git clone https://github.com/exploreli/new_microduck          exploreli_new_microduck      # dc04012a
git clone https://github.com/pollen-robotics/microduck_rl     pollen-robotics_microduck_rl # 5cb94acc
git clone https://github.com/Rhoban/bam                       rhoban_bam                   # a3d02daa
cd .. && DUCK_SRC=$PWD/src python3 servo_torque.py    # you can choose which of these to run: verify static walk sole
python3 summarize.py
```

| Result file | Contents |
|---|---|
| `results/verify_trace.csv` | Comparison with the kryakva reference trace |
| `results/static.csv` | Joint torque for standing still, squatting and one-leg poses |
| `results/walk.csv` | Closed-loop walking (5 runs per condition, 15 seconds) |
| `results/sole.csv` | Floor friction and sole thickness error (8 runs per condition, 15 seconds) |
| `results/summary.csv` | Margin for each servo |

The robot models and policies are not included in this repository. They are covered by the license of each original repository.
