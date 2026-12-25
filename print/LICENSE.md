**English** | [한국어](LICENSE.ko.md)

# License and sources

The 3D models, 3MF files and cutting templates in this folder, and the pictures, videos and 3D file in [`media/`](../media), are licensed under **CC BY-NC-SA 4.0** (Attribution-NonCommercial-ShareAlike).
Full text: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

**No commercial use.** This can include selling parts, finished robots or kits. If you share them again, credit the sources below, say what you changed, and use the same license.

## Sources
- **kryakva** - Copyright 2026 Alex, https://github.com/axsystemshq/kryakva (commit `a355eb6`)
  Models from `print/microduck-p2s-0.4.3mf` and `cad/`. CC BY-NC-SA 4.0
- kryakva is a replica of the **Pollen Robotics Microduck**. https://github.com/pollen-robotics/microduck , https://github.com/pollen-robotics/microduck_rl (3D models CC BY-NC-SA 4.0)
  The author of kryakva states that they redrew the printed parts and that no Pollen model files are included. **The feet and soles are the exception: we made them from Pollen's model files.**

This set is not an official release of Pollen Robotics or the author of kryakva, and neither has endorsed or approved it.

## Changes (2026-12-24)
- Extracted an STL for each part from the 3MF (shape unchanged)
- `servo_zero_jig`: converted the original `cad/calibration_plate.step` to STL (shape unchanged)
- `foot_left`, `foot_right`, `sole_left`, `sole_right`: joined the outer surfaces of `foot` and `sole` from Pollen Robotics microduck_rl (commit `5cb94ac`) to kryakva's ankle joint and inner ribs (`tools/make_pollen_feet.py`)
- `cable_guide`: newly drawn, borrowing the idea of the cable guide in the Pollen Robotics Microduck
- `shoe_left`, `shoe_right` in `eva-shoe/`: merged `foot` and `sole`, and cut the bottom back by 2 mm to make room for EVA foam
- `jaw_spacer`: `jaw_soft` cut to a height of 4.8 mm
- `test_shoe_joint`: a test piece cut from the shoe
- `wheel_oring`: added a ring with an O-ring groove to `rim`
- Removed the TPU parts (`jaw_soft`, `soft_mouth_top`, `tire`) and changed the material of `zero clamp` from ASA to PLA+/PETG
- Made new projects for the Bambu Lab A1 with eSUN PLA+

The scripts in `tools/` were written for this repository.
