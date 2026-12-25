**English** | [한국어](README.ko.md)

# robotd with reduced leg, neck and beak torque (not tested on hardware)

Each time it turns torque on, kryakva's robotd writes a torque limit of 1000 (maximum) to all 15 servos. That wipes out any lower value you set in the console. The robotd here **writes separately chosen values for the legs, neck and beak.**

| Servos | Setting name | Value | Relative to stall torque |
|---|---|---|---|
| Legs 10-14, 20-24 | `torque_limit` | 600 | About 60% (originally 100%) |
| Neck and head 30-33 | `head_torque_limit` | 500 | About 50% |
| Beak 34 | `mouth_torque_limit` | 300 | About 30% |

In our walking calculation the maximum torque used by the neck was 0.27 N·m, and 50% is about 0.73 N·m. We did not calculate standing up or falling. These values are meant to reduce the force if a finger gets pinched. **They do not mean that you will not get hurt.**

**Why the legs are at 60%:** When the knee folds all the way, a finger can get pinched between the shin and the thigh. By calculation the pinching force drops from about 73 N to 44 N, but that is still a painful force. In simulation, all 14 walking runs and all 32 standing-up runs succeeded, and the result was the same at 6.6 V, with the battery almost empty. We did not simulate the fall protection behaviour (`fallsafe`). If the real robot cannot stand up, try raising `torque_limit` in `robotd.toml` in steps of 100.

## Installation

Install kryakva's version as described in [software-setup.md section 5](../../docs/software-setup.md), then replace these three files together before you start `robotd`.

```bash
# On the PC, in the top folder of this repository
scp software/robotd-head-limit/bin/robotd software/robotd-head-limit/bin/robotctl duck@<Zero address>:/home/duck/duck-bench/bin/
scp software/robotd-head-limit/robotd.toml duck@<Zero address>:/home/duck/duck-bench/
```

- **Always replace the three files together.** If you change only the settings, the original robotd ignores the new names and **still uses maximum torque on the beak and neck.** It does not stop; it only logs a warning.
- After starting, check `journalctl -u robotd | grep "no such keys"`. If `head_torque_limit` or `mouth_torque_limit` shows up, the old robotd is running or a name is misspelled, so stop it immediately.
- Start with the robot hung up or lying down. Turn torque on, then stop robotd, and without turning the power off read address 48 in the servo console. It must be 600 for the legs, 500 for 30-33 and 300 for 34.
- If the servo keeps pushing when the beak closes, lower `mouth_torque_limit` further.

## Contents and what we checked

- `0024-torque-limit-per-group.patch`: the part we changed. It goes on top of Pollen microduck `95a7e91` with kryakva patches 0001 to 0023 applied.
- `bin/`: aarch64 executables built from that source (glibc 2.31 or later). `robotd.toml`: kryakva's file with two lines added.
- In tests with fake servos we confirmed that a different value is written to each servo, and all existing tests of the part we changed also passed. **We have not run it on real servos or a real board.**

Sources: [Pollen Robotics microduck](https://github.com/pollen-robotics/microduck), [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva). Both are under the Apache License 2.0 ([LICENSE](LICENSE)), and we modified them.
