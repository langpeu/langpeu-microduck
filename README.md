<div align="center">

**English** | [한국어](README.ko.md)

# 🦆 Microduck Clone

**A small two-legged duck robot you can print at home, designed to walk and to get back up when it falls.**

*A home-printable build of Pollen Robotics' Microduck. The 3D files and media are non-commercial.*

![Servos](https://img.shields.io/badge/Servos-15_×_HD--1910-f28c1e?style=for-the-badge)
![Computer](https://img.shields.io/badge/Computer-Radxa_Zero_3W-25406e?style=for-the-badge)
![Printer](https://img.shields.io/badge/Printer-Bambu_Lab_A1-3f8f4f?style=for-the-badge)
![3D models](https://img.shields.io/badge/3D_models-CC_BY--NC--SA_4.0-6b4fa0?style=for-the-badge)

<img src="media/hero.png" alt="3D model of the Microduck clone" width="520">

[**🛒 Parts list (BOM)**](docs/bom.md) · [**Turn it around**](#-turn-it-around) · [**Assembly video**](#-assembly-video) · [**Walking**](#-walk-fall-get-up) · [**Pictures**](#-pictures) · [**Build steps**](#-build-steps) · [**Credits**](#-credits)

</div>

> [!IMPORTANT]
> **This design has not been built and tested as a real robot yet.** Every picture and video on this page is a 3D model or a computer simulation.
> It uses a lithium battery and high currents. Follow the [wiring guide](docs/wiring.md), and have someone who knows electronics check your work before you switch it on.

## ✨ At a glance

| | |
|---|---|
| 📏 **Size** | About 27 cm tall |
| ⚙️ **Joints** | 15 servos (10 in the legs, 4 in the neck and head, 1 in the beak) |
| 🧠 **Brain** | Radxa Zero 3W, a Rust control program running 50 times a second, and a learned walking policy |
| 🔋 **Power** | NP-F550 battery, fuses and a power switch |
| 🎮 **Control** | PS5 DualSense wireless controller |
| 🖨️ **Printing** | PLA+: about 289 g, 7 plates, about 14 h 45 min. TPU soles: about 16 g, 1 h 35 min |
| 💰 **Parts** | About $694 for what it needs to walk ([see the parts list](docs/bom.md), without shipping, tax, or a few items we found no price for) |

## 🔄 Turn it around

<div align="center">
<img src="media/turntable.gif" alt="The robot turns once, then its shells become see-through and show the electronics inside" width="640">
</div>

**To turn it yourself,** [🧊 open it in 3D on GitHub](media/robot-assembled.stl) (one colour) or visit the [3D build page](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT), where you can move the joints and follow the assembly and wiring step by step (in Korean).

## 🔧 Assembly video

35 steps, from pressing the soles onto the feet to sliding in the battery.

<div align="center">
<img src="media/assembly.gif" alt="Parts join one after another until the robot is complete" width="640">
</div>

[▶️ Larger video you can pause (MP4)](media/assembly.mp4) · Screws and wires are not shown. Screw sizes are in the [printing guide](print/README.md) and [shopping list](docs/bom.md), wires in the [wiring guide](docs/wiring.md).

## 🚶 Walk, fall, get up

<div align="center">
<img src="media/walk.gif" alt="In simulation the robot walks, is pushed over, gets up by itself and walks again" width="640">
</div>

[▶️ Larger video (MP4)](media/walk.mp4)

This is a computer simulation with leg torque limited to 60%. **All 70 walking runs and all 80 stand-up runs succeeded.** That does not mean a real robot will do the same.

## 📸 Pictures

<table>
<tr>
<td align="center"><img src="media/front.jpg" alt="Front view" width="270"><br><b>Front</b></td>
<td align="center"><img src="media/side.jpg" alt="Side view" width="270"><br><b>Side</b></td>
<td align="center"><img src="media/back.jpg" alt="Back view" width="270"><br><b>Back</b> · just the battery</td>
</tr>
<tr>
<td align="center"><img src="media/xray.jpg" alt="View with see-through shells" width="270"><br><b>See-through</b> · electronics inside</td>
<td align="center"><img src="media/head.jpg" alt="Inside the head" width="270"><br><b>Inside the head</b> · computer, speaker, amplifier</td>
<td align="center"><img src="media/boom.jpg" alt="Exploded view" width="270"><br><b>Exploded view</b></td>
</tr>
<tr>
<td align="center"><img src="media/feet.jpg" alt="Feet" width="270"><br><b>Feet</b> · PLA+ with TPU soles</td>
<td align="center"><img src="media/sole.jpg" alt="Underside of the soles" width="270"><br><b>Soles</b> · rounded like Pollen's</td>
<td align="center"><img src="media/skate.jpg" alt="Robot on roller skates" width="270"><br><b>Rollers</b> · a later swap</td>
</tr>
</table>

## 🧰 Build steps

| Step | What to do | Documents |
|:---:|---|---|
| 1️⃣ | Read the whole plan and what each stage must pass | [Roadmap](docs/roadmap.md) |
| 2️⃣ | Buy the parts | [Shopping list](docs/bom.md) · [Spreadsheet](docs/bom.csv) · [Why this servo](docs/servo-selection.md) · [Why this board](docs/compute-board.md) |
| 3️⃣ | Print | [Printing guide](print/README.md) · [A1 project](print/a1/microduck_A1_eSUN-PLAplus.3mf) · [TPU soles](print/a1/soles_A1_TPU90A.3mf) |
| 4️⃣ | Set the servo IDs and zero points, then assemble | [Servo setup](docs/software-setup.md#1-servo-ids-and-zero-points-before-assembly-on-a-pc) · [Assembly video](media/assembly.mp4) |
| 5️⃣ | Wire it and check the power | [Wiring](docs/wiring.md) |
| 6️⃣ | Install the software and take the first steps | [Overview](software/README.md) · [Setup](docs/software-setup.md) · [Gamepad](docs/gamepad.md) |
| 7️⃣ | Later: roller skates | [Rollers](print/roller-later/README.md) |

> [!TIP]
> **Print only plates 1 and 2 first.** They take about 34 g and 2 hours. Check that the servo and bearings fit, then print the rest. Nothing is wasted: these are real parts and a tool you need.

> [!WARNING]
> - Never run the walking policy with the rollers fitted. No roller policy for this body has been published.
> - Never open a charger that plugs straight into a wall socket. It can shock you even when unplugged.
> - Hang the robot from a string for its first walk.

## 🙏 Credits

This is a **personal portfolio and research project, not for sale**, built on work that others have published. It is not an official release of Pollen Robotics or kryakva.

| Repository | What we took from it |
|---|---|
| [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) | Most of the 3D models, the power board, wiring, parts list, servo tools, policies and the modified control program |
| [pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl) | The outer shape of the feet and soles, simulation data |
| [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck) | The original control program, the idea for the cable clip |

For reference only: [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica), [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy), [AiBoBoMaker/MicroDuck-BoBoRedesign](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign), [exploreli/new_microduck](https://github.com/exploreli/new_microduck), [LuwuDynamics/xgoduck_hardware](https://github.com/LuwuDynamics/xgoduck_hardware), [Rhoban/bam](https://github.com/Rhoban/bam).

**What we did:** print files for the A1 and PLA+, Pollen-shaped feet joined to kryakva's ankle, fuses and a power switch, torque limits, tidier wiring, simulation checks, and documents in English and Korean. Our changes are listed in [print/LICENSE.md](print/LICENSE.md) and [software/kryakva/NOTICE](software/kryakva/NOTICE).

## 📄 License

- **`print/` and `media/`** (3D models, and pictures and videos made from them): [CC BY-NC-SA 4.0](print/LICENSE.md). Use them freely if you credit the sources, do not use them commercially, and share your changes under the same license. **You may not sell the robot, its parts or the files.**
- **`software/kryakva/`**: [Apache-2.0](software/kryakva/LICENSE)
