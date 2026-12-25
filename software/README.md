**English** | [한국어](README.ko.md)

# software

Copies of the source files needed for the HD-1910 + Radxa Zero 3W build. The installation order is in [docs/software-setup.md](../docs/software-setup.md).

## Structure

We use the Rust programs published by Pollen, with 23 modifications from kryakva and 1 torque-limit modification of our own on top.

| Layer | Contents | Language |
|---|---|---|
| Board | Radxa Zero 3W (RK3566, 2 GB) | |
| Operating system | Armbian, kernel 6.1.115 | |
| `robotd` | Reads the sensors and commands 15 servos 50 times per second | Rust |
| `padd` | Turns gamepad input into robot commands | Rust |
| `robotctl` | Status check and control commands | Rust |
| 3 policies | Walking, standing up, fall protection. 61 inputs, 14 joint outputs | ONNX |
| Servo console | Servo IDs, zero points, angle limits (runs on a PC) | Python |
| Training | MuJoCo simulation | Python |

The beak is not moved by a policy. `robotd` moves it separately. The phone app connection (`btd`), video streaming (`mediad`) and automatic updates (`updater`) of the official Pollen product are not in this installation bundle.

## Files we copied

The files in `kryakva/` come from [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) commit `a355eb632341df482e93cb84758b2375af81cac8`, **unmodified** (we added only `SHA256SUMS`). The source LICENSE places `software/`, `training/` and `hardware/` under Apache-2.0. For copyright and origin, see [LICENSE](kryakva/LICENSE) and [NOTICE](kryakva/NOTICE). The CC BY-NC-SA 4.0 mentioned in LICENSE applies to `cad/` and `print/` in the source, and no files from those folders are here.

| Folder | Contents | Location in the source |
|---|---|---|
| `kryakva/policies` | Walking, standing-up and fall protection policies, with their runtime settings and reference recordings | `training/policies` |
| `kryakva/servo_console` | Servo ID and zero-point setup, web console | `software/servo_console` |
| `kryakva/power_board` | Gerbers and drawings for the power distribution board | `hardware/power_board` |
| `kryakva/robotd` | Control program configuration `robotd.toml` | `software/robotd` |

The READMEs inside `kryakva/` are unchanged from the source, so they contain links to files that are not here. **Roller policies are neither here nor in the kryakva repository.** See [software-setup.md section 10](../docs/software-setup.md#10-later-roller-mode).

## What is not here

We did not copy the executables for the board (`robotd`, `padd`, ONNX Runtime and others) or `software/zero`, because they are large or include parts under GPL-2.0, BSD-3-Clause and MIT. Download them with `scripts/fetch_upstream.sh`.

## Checks

```bash
python3 scripts/check_policies.py                              # from the repository root
cd software/kryakva && sha256sum -c --quiet SHA256SUMS
```
