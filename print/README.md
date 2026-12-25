**English** | [한국어](README.ko.md)

# Print set: Bambu Lab A1 + eSUN PLA+, TPU for the soles only

**This is the only print set for this robot.** Its shape is almost the same as the Pollen source. To rotate it on screen or see the assembly order, open the [3D model](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT).

This set takes the parts of [kryakva](https://github.com/axsystemshq/kryakva) (a Microduck clone for Feetech HD-1910 servos), which was actually assembled and walked, and arranges them for the A1. We changed the feet to the same shape as Pollen's, and the beak to use EVA foam. **For non-commercial use only** ([LICENSE.md](LICENSE.md)).

> **Hardware status:** Parts without a "modified" mark in the table keep exactly the shape the original author built for real. **Nobody has yet printed or walked with the modified parts (feet, soles, neck cable loop, beak spacer, O-ring wheels) or this A1 project.** What we checked here goes only as far as geometry calculations and slicing.

![Finished robot](robot.png)

The last three parts in the picture below (marked "later") are for the rollers. You do not need them now.

![All parts](parts_overview.png)

## Quick start

1. Use Bambu Studio **2.9.2 (02.09.02.65, released 2026-12-08)** or later. It is the latest stable version as of 2026-12-24.
2. From `File`, use Open Project to open [`a1/microduck_A1_eSUN-PLAplus.3mf`](a1/microduck_A1_eSUN-PLAplus.3mf).
3. Check that the printer is `Bambu Lab A1 0.4 nozzle`, the filament is `eSUN PLA+ @BBL A1` (it may appear as `eSUN PLA+` in the list), and the plate is `Textured PEI Plate`.
4. Do the filament calibration first (see below).
5. Print **only plate 1 (white, about 11 g, 46 min) and plate 2 (orange, about 23 g, 1 h 17 min)**: `Slice plate` → `Print plate`. Check the fit, then print the rest.

We have not seen these menus on screen ourselves, so names and positions may differ slightly.

We sliced all 7 plates of this project without errors using the Linux command line of the same version. The total is **about 289 g, about 14 h 45 min** (estimate including supports; the TPU soles are separate, about 16 g, 1 h 35 min), so one 1 kg spool is enough. Slicing gave a "Timelapse (traditional) not supported" notice, and a notice that supports do not reach one small spot on the thigh. The shape is the same as the source. After printing, take a look at whether that spot sagged.

There is only **one color per plate**, so you do not need a color changer (AMS). White (plates 1, 3, 4, 5) is about 186 g and orange (plates 2, 6, 7) about 103 g. If you do not care about color, you can print everything from one spool.

## Filament: eSUN PLA+

| | Source (Bambu PLA Basic, P2S) | This set (eSUN PLA+, A1) |
|---|---|---|
| Nozzle / bed | 220 °C / P2S preset | 220 °C / 65 °C (Studio preset) |
| Max volumetric speed | 21 mm³/s (based on PLA Basic for the A1) | 16 mm³/s |
| Flow ratio | 0.98 | 0.98 |
| Elephant foot compensation | 0.15 mm | 0.075 mm (A1 default) |
| Layer / walls / infill | 0.2 mm / 2 / 15 % grid | Same |

- eSUN recommends 210 to 230 °C for the nozzle and 45 to 60 °C for the bed ([SpoolScout copy of the eSUN data](https://www.spoolscout.com/data-sheets/esun/pla-pla); access to the manufacturer's page was blocked, so we could not see the original. The spool label takes priority). The preset's 65 °C bed is above this, so if the first layer spreads, lower it to 60 °C.
- `PLA+HS` (high speed) is a different product. Check the name on the spool.
- In the `Calibration` tab, tune each once in this order: temperature → `Flow ratio` → `Flow Dynamics`. Hole dimensions depend on this.
- The heat deflection temperature is about 53 °C. Do not leave the robot in a car in summer or in direct sunlight.

### Heatsink clamp (`zero_clamp`)
The source uses ASA. The A1 has no enclosed chamber, so ASA has warping and odor problems and we do not recommend it. We included the clamp in PLA+, but it touches the board's heatsink directly, so it **may deform under heat and come loose**. For this one part we recommend PETG (which the A1 can print). If you use PLA+, check whether it has loosened after each of the first few uses.

## Print order and parts table

Everything fits on the A1 bed (256 × 256 mm). The largest part is the head bottom (131 × 122 mm). Layer 0.2 mm, infill 15 %. Weights are the value from slicing each part alone, multiplied by the quantity (supports included).

| Plate | File (`stl/`) | Part | Qty | Size mm | Walls | Supports | Weight g |
|---|---|---|---|---|---|---|---|
| 1 (white) | `servo_zero_jig_x1_PLAplus.stl` | Servo zero-point jig (tool) | 1 | 24 × 38 × 7 | 2 | None | about 4 |
| 2 (orange) | `ankle_left_x1_PLAplus.stl` | Left ankle | 1 | 40 × 25 × 37 | 2 | Tree | 7.8 |
| 2 (orange) | `foot_left_x1_PLAplus.stl` **modified** | Left foot | 1 | 54 × 40 × 16 | 2 | Normal (grid) | about 15 |
| 1,3 (white) | `hip_x2_PLAplus.stl` | Hip | 2 | 35 × 33 × 19 | 2 | Tree | 8.5 |
| 1,3 (white) | `yaw2roll_x2_PLAplus.stl` | Hip yaw-roll link | 2 | 20 × 26 × 23 | 2 | Tree | 6.7 |
| 3 (white) | `upper_leg_left_x1_PLAplus.stl` | Left thigh | 1 | 48 × 61 × 28 | 2 | Tree | 5.3 |
| 3 (white) | `upper_leg_right_x1_PLAplus.stl` | Right thigh | 1 | 48 × 61 × 28 | 2 | Tree | 5.3 |
| 3 (white) | `leg_x2_PLAplus.stl` | Shin | 2 | 58 × 20 × 8 | 2 | Tree | 8.8 |
| 3 (white) | `rigidity_plate_x2_PLAplus.stl` | Thigh stiffening plate | 2 | 45 × 58 × 2 | 2 | None | 4.0 |
| 3 (white) | `bearing_roll_x2_PLAplus.stl` | Roll bearing retaining plate | 2 | 23 × 40 × 4 | 2 | None | 2.4 |
| 6 (orange) | `ankle_right_x1_PLAplus.stl` | Right ankle | 1 | 40 × 25 × 37 | 2 | Tree | 7.8 |
| 3 (white) | `ankle_axle_x2_PLAplus.stl` | Ankle axle | 2 | 11 × 11 × 5 | 2 | Tree | 0.8 |
| 6 (orange) | `foot_right_x1_PLAplus.stl` **modified** | Right foot | 1 | 54 × 40 × 16 | 2 | Normal (grid) | about 15 |
| TPU | `stl-tpu/sole_left_x1_TPU.stl`, `sole_right_x1_TPU.stl` **modified** | Soles | 1 + 1 | 54 × 41 × 14 | 2 | Rim only | 15.5 |
| 4 (white) | `trunk_base_x1_PLAplus.stl` | Body servo base plate | 1 | 57 × 36 × 4 | 2 | None | 1.7 |
| 4 (white) | `left_shell_x1_PLAplus.stl` | Left body | 1 | 66 × 71 × 34 | 2 | Normal (grid), from bed only | 14.8 |
| 4 (white) | `right_shell_x1_PLAplus.stl` | Right body | 1 | 65 × 71 × 32 | 2 | Normal (grid), from bed only | 14.7 |
| 4 (white) | `power_support_x1_PLAplus.stl` | Battery holder | 1 | 54 × 84 × 20 | 2 | Normal (grid), from bed only | 21.7 |
| 4 (white) | `neck_x2_PLAplus.stl` | Neck plate | 2 | 11 × 20 × 2 | 2 | None | 1.1 |
| 4 (white) | `neck_pitch_x1_PLAplus.stl` | Neck pitch | 1 | 36 × 29 × 18 | 2 | Tree | 4.6 |
| 4 (white) | `bearing_neck_x1_PLAplus.stl` | Neck bearing plate | 1 | 36 × 22 × 3 | 2 | None | 0.7 |
| 4 (white) | `cable_guide_x1_PLAplus.stl` **added** | Neck cable loop | 1 | 12 × 29 × 11 | 2 | None | about 1 |
| 4 (white) | `yaw_roll_motion_x1_PLAplus.stl` | Head yaw-roll | 1 | 22 × 36 × 34 | 2 | Tree | 5.7 |
| 4 (white) | `motor_support_x1_PLAplus.stl` | Head servo/amp mount | 1 | 54 × 74 × 21 | 2 | Normal (grid) | 14.9 |
| 7 (orange) | `bottom_head_shell_x1_PLAplus.stl` | Head bottom | 1 | 131 × 122 × 20 | 2 | Normal (grid), from bed only | 36.0 |
| 5 (white) | `face_part_x1_PLAplus.stl` | Face plate (holds board and camera) | 1 | 45 × 87 × 12 | 2 | None | 6.4 |
| 7 (orange) | `noenoeil_x1_PLAplus.stl` | Eye rim | 1 | 30 × 30 × 10 | 2 | None | 2.7 |
| 5 (white) | `zero_clamp_x1_PLAplus.stl` | Board heatsink clamp | 1 | 64 × 29 × 7 | 2 | None | 2.2 |
| 5 (white) | `top_head_shell_x1_PLAplus.stl` | Head top | 1 | 92 × 110 × 93 | 2 | Tree | 53.9 |
| 7 (orange) | `jaw_x1_PLAplus.stl` | Lower beak | 1 | 91 × 70 × 29 | 2 | Tree | 11.4 |
| 7 (orange) | `jaw_spacer_x1_PLAplus.stl` **modified** | Lower beak spacer | 1 | 26 × 87 × 5 | 2 | None | 6.4 |

### What to check on plates 1 and 2
The hip, yaw-roll link, left ankle and left foot are not throwaway test pieces. They are **parts you will actually use**. The zero-point jig is a tool for [setting servo IDs and zero points](../docs/software-setup.md) and does not go into the robot.

- **Servo:** Does the HD-1910 horn fit the 4 holes in `hip` and `yaw2roll`, and do the M2 screws go in straight?
- **Bearings:** Do the 16×22×4 bearings press snugly by hand into their seats in `hip` and `yaw2roll`, and does the 10×15×3 bearing go into `ankle_left`?
- **Foot:** When you hook the heel groove of `foot_left` onto the ankle wedge and raise the front, does it seat without rattling? Do the inserts go in straight?

If the fit is tight, tune the flow ratio again before printing the rest. If the holes are still too small, raise `X-Y hole compensation` by +0.05 mm at a time and test again (we could not confirm this menu name).

## Feet and soles

The structure is the same as Pollen's: a **soft sole (TPU)** fits over a **hard foot (PLA+)**.

- **Shape:** The soles and the sides of the feet use the outer surface of the Pollen source as is (difference of 0.06 mm or less at the points we sampled). kryakva's sole has straighter sides and differed by up to 2 mm. The inner material and the ankle joint are kryakva's, which fit our servos.
- **Fitting the sole:** Remove the supports on the rim and trim it. Then insert the foot front first, spread the rim, and press it all the way in. If you can pull it off by hand, put thin double-sided tape around the inside.
- **Attaching the foot:** Hook the heel groove onto the ankle wedge → with the front lowered 5 to 10°, raise it into place → tighten the toe with one M2×6 countersunk screw. Set an M2×4×Ø3 insert in the toe hole beforehand.
- **Removing it:** Turn the power off, undo the toe screw and work in reverse. Do not touch the ankle or servo. Later, the rollers attach in the same place.
- In simulation, all 70 walking runs and all 80 standing-up runs succeeded, and it was slightly faster than with the previous sole (0.19 to 0.20 m/s). The softness of the TPU was not included in the calculation.

### Printing the TPU

[`a1/soles_A1_TPU90A.3mf`](a1/soles_A1_TPU90A.3mf) contains the 2 soles. They take about 16 g and 1 h 35 min, and sliced without warnings with the `Bambu TPU 90A @BBL A1` profile in Bambu Studio.

- **TPU 90A** is the hardness the original author used with a 0.4 mm nozzle. For another brand of TPU, change to that product's temperatures. 95A is easier to print but less soft. 85A has no A1 profile.
- **Do not load it in the AMS lite.** Feed it directly from the external spool holder.
- Dry the filament before printing. Wet filament causes stringing. This Bambu Studio profile says 65 to 75 °C for 18 hours in a dryer. For other brands, follow that product's temperature. Dried TPU can swell, so turn the spool by hand to check that it unwinds easily.
- **Do not put a cover on the printer (such as a Panda Shelter).** This profile does not use a chamber and cools with the fan at 100 %. Bambu Lab does not recommend covering the A1, and the nozzle clogs easily if it gets hot inside. Ventilate the room instead.
- The bed is set to 45 °C in the project. [Bambu's TPU 90A guide for the A1](https://wiki.bambulab.com/en/filament-acc/filament/tpu-85a-90a-printing-guide-for-a-series) recommends 30 to 35 °C, so if the first layer spreads or the part is hard to remove, lower it to 35 °C.
- When printing, **turn Flow Dynamics Calibration off** (same guide).
- Thin supports 1.6 mm high form under the rounded rim. Trim them with a knife.

If you do not want to use TPU, you can fit the [EVA shoes](eva-shoe/README.md) instead.

## Beak (instead of soft parts)

Without the source's 2 soft parts, the lower beak still closes all the way. It still stops where the hard rims meet, and there are no exposed screws. But inside there is an **empty space about 9 mm high**, so small objects are not gripped and slip into it.

So on the bottom we glue foam B1 to a PLA+ spacer (4.8 mm), and on top we glue foam B2 into a shallow recess. The closed gap becomes **0.5 mm**, the same as the source. We did not simply stack several layers of foam because this gap cannot be matched in 2 mm steps.

- Attach the spacer with double-sided tape, as in the source.
- Foam is softer than TPU and wears out faster. Treat it as good for picking up light objects. We have not tested the grip strength.

## Purchased parts removed or changed from the source

- **Removed:** ASA. If you skip the rollers, you also do not need the 8 MR126ZZ bearings and 4 M2.5×14 screws.
- **Added:** EVA foam 2 mm (for the beak and battery corners, one A4 sheet), thin double-sided tape
- **M2×4×Ø3 inserts:** body 9 + feet 2 = 11, plus 2 if you do the rollers

## Later: rollers

They are in [`roller-later/`](roller-later/README.md). They use the same ankle joint, so you do not change the ankles.

## How the files were made

The scripts are in [`tools/`](tools/README.md). We checked that every STL is a closed solid (watertight), and compared the types, quantities and volumes of the source parts against the source `assembly.step` and `parts.md`.

The feet are placed in the same orientation as the source (ankle side on the bed). The source's hand-painted supports were replaced with automatic supports, so after slicing, look at the underside of the feet in `Preview`.
