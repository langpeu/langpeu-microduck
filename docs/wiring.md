**English** | [한국어](wiring.ko.md)

# Wiring

Target setup: **15 Feetech HD-1910-C001 servos + Radxa Zero 3W + NP-F550 battery**

This document sets out the wiring of [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) commit `a355eb63`, with cautions added from the failure log of [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica) commit `48d4c290`. **We have not wired this up or powered it on with real hardware.** If a pin table here differs from the source, follow the source drawing.

| Content of this document | Source file |
|---|---|
| Pin tables, module jumpers | kryakva `hardware/wiring.md`, `hardware/wiring.png` |
| 13 cable types | kryakva `hardware/cables.md` |
| Power distribution board | kryakva `hardware/power_board/README.md` (copy: [software/kryakva/power_board](../software/kryakva/power_board/README.md)) |
| Servo IDs | kryakva `hardware/servo_setup.md` |
| Servo electrical specs | kryakva `docs/datasheets/feetech_hd1910/HD-1910-C001串型规格书-20260907.pdf` pages 2-3 |
| Cautions | fanhao375 `踩坑记录.md` |
| **Fuses and power switch (section 1)** | **Not in the source. This is our own added design and it has not been tested** |

## 1. Power path and protection

```
Battery + contact ─[main fuse 5 A, soldered directly to the contact]─ 16 AWG ─ switch VIN / VOUT ─ power board BAT+
Battery − contact ─ 16 AWG ─ switch GND ─ power board BAT−

Power board BAT+ ─ 16 AWG ┬─[3 A]─ V of servo 20   (start of left leg)
                          ├─[3 A]─ V of servo 24   (end of left leg)
                          ├─[3 A]─ V of servo 10   (start of right leg)
                          └─[3 A]─ V of servo 14   (end of right leg)
Power board BAT+ ─[5 A]─ 18 AWG ─ UC-01 screw terminal + ┬─ UBEC 5 V / 3 A → Zero 3W pin 4 (+5 V), pin 6 (−)
                                                         └─[3 A]─ V of servo 34 (5 head servos)
Power board BAT− ─ 16 AWG ─ 4 black leg wires (GND of servos 20, 24, 10, 14)
Power board BAT− ─ 18 AWG ─ UC-01 screw terminal −

Signal: power board L → servo 20, power board R → servo 10 (signal wire only)
        power board UC-01 connector → UC-01 port 2 (signal and GND only)
        UC-01 port 1 → servo 34 (signal and GND; V comes from the 3 A fuse above)
```

Solder every fuse in line with its wire and cover it with heat-shrink tubing. Do not add plastic boxes or holders. The order and pictures are in the [Build it tab of the model](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT).

- **On the 4 leg cables, remove both the V wire and the GND wire from the plug at the power board end.** Solder the red wires to the fuses. Gather the 4 black wires and solder them to BAT−. If GND runs through the small plugs and one of them is loose, the current of a whole leg crowds into the one remaining contact, and a fuse cannot prevent that. Leave the `L PWR` and `R PWR` connectors empty.
- On the cable between the power board and UC-01 port 2, **remove the middle V wire at both ends** and cover the ends. The UC-01 screw terminal and port 2 are connected to the same supply, so if you leave the wire in, the head current bypasses the fuse.
- For the same reason, **do not fit the source's power cable from the power board to servo 30 (cable 13).**

The battery voltage goes straight to the servos. The HD-1910 accepts 4 to 8.4 V and a fully charged 2S battery is 8.4 V, so there is **no headroom at the top.** Do not run tests that forcibly block a joint right after a full charge.

### Keeping it tidy

- **Neck:** Gather the 8 wires going to the head (18 AWG red and black, signal and GND, 4 IMU wires) in one **6 mm black braided sleeve**. A small clip (`cable_guide`, about 0.6 g) that fits into the 1 mm gap between the two neck servos holds it at the back of the neck. Let the sleeve slide inside the clip; do not tie it. The idea for the clip comes from the cable guide in Pollen's original.
- **Beside the switch:** Move the switch 4 mm to the right of centre and route the bundle out on the **left of the switch**. It must not pass under the switch or between the switch and the neck servo.
- **Fuses:** Stand the four 3 A leg fuses and the one 5 A head fuse side by side, bundle them with 2 cable ties, and place them at the front between the two hip servos.
- **Legs:** Run the wires along the inner thigh plate and tie them with a cable tie to the edge of the hole above the knee servo. Fold spare length into the thigh shell, not at the knee.
- **Marking:** Use black for all wires, and fit red, black, white and yellow heat-shrink tubing at both ends to tell them apart.
- Before switching on, move every joint slowly by hand all the way to its ends. We calculated the slack from the distances at the two end poses and did not test it in motion.

| What to cut | Length |
|---|---|
| Neck sleeve | 18 cm |
| 18 AWG red, black | 25 cm each |
| Signal and GND (25 cm servo cable as is) | 25 cm |
| IMU wires (28 AWG) | 3 wires of 30 cm, 1 wire of 34 cm |
| Slack: body → clip / clip → head | 7.5 cm / 6 cm |

⚠️ **Do not replace the signal and GND wires with thinner wire.** If the black power wire comes off, the head current returns through this GND. Use 28 AWG only for the IMU and the small sensors inside the head.

### The source has no protection

| What we checked | Result |
|---|---|
| Copper nets in the kryakva power board gerbers | Only `VCC`, `GND`, `SIG`. No fuse or switch |
| UC-01 schematic (`docs/datasheets/UC01-V1.6-SCH.pdf`) | No fuse or switch. The reverse-polarity protection MOSFET (U4) is **only on the screw terminal side**. kryakva feeds power in through servo port 2, so it **does not pass through this protection** |
| kryakva `hardware/wiring.md`, `bom.md`, assembly guide | No mention of a fuse or power switch. It turns on as soon as the battery is inserted |
| Pollen's HAT (not used in this setup, `elec_RPI_Robot_HAT` commit `74c56e26`) | No fuse in the BOM. According to fanhao375, the switch connector is on a sheet that is not connected to the actual circuit |

### Parts to add

| Part | Spec | Where it goes |
|---|---|---|
| **5 A fuse** | Axial-lead, slow-blow, 32 V DC or higher, **breaking capacity 50 A or higher** | 1 on the battery + contact, 1 on the head power wire |
| **3 A fuse** | Same type | 4 on the leg power wires, 1 for the head servos |
| **Power switch** | **Pololu 2815** Big MOSFET Slide Switch HP, 4.5 to 32 V DC, about 16 A | Open space behind the neck. Wrap it in heat-shrink tubing, leaving only the slider exposed |
| **Battery contacts** | 2, taken from an NP-F charger that **charges from USB 5 V** | Same method as the source. Off-the-shelf plates are about 8 mm thick and do not fit this body |
| Wire | 16 AWG and 18 AWG silicone, red and black | Keep the thick wires as short as possible |

⚠️ **Do not open a charger that plugs straight into a wall outlet.** Even unplugged, about 300 V can remain inside and give you an electric shock. Unplug the cable before opening a USB charger too. Do not plug an opened charger back into power; throw it away.

**Turn the robot off with the switch in normal use. In an emergency and for storage, turn it off by removing the battery.** A MOSFET switch does not fully disconnect the battery even when it is off. We checked the switch rating on the [Pololu product page](https://www.pololu.com/product/2815) and in search summaries of distributors, and did not test it on hardware. The similarly named MP and SP types are different products.

- **The neck closes toward the switch.** Before switching off, turn torque off with the gamepad PS button, and touch the robot only after it has gone limp. Set the rear angle limit of servo 30 to **30°**, not the source's 52°. At 30° it stays about 6 mm away from the switch; at 52° it touches.
- Solder one lead of the main fuse directly to the + contact. Nothing protects the wire ahead of the fuse, so keep it under 1 cm and cover it with two layers of heat-shrink tubing.
- Route the wires around the side so they are not pinched under the switch board.
- If a fuse blows, find the cause first, then cut it out and solder in a new one of the **same value**.

### Why 5 A

The current rating of contacts taken from a charger is unknown. So we chose a value at the low end of what is needed to move.

| State | Current | Basis |
|---|---|---|
| Torque off, 15 servos idle | 0.3 A | Datasheet item 5-7, 20 mA each |
| Walking, servos only | About 0.1 A average, 1 A peak | Our simulation. It may read lower than reality |
| Standing up, servos only | About 1.6 A averaged over 1 second, 2.7 A averaged over 0.1 second, 7.3 A peak | Maximum of 32 runs of our simulation |
| Average use, everything | About 2.6 A | Worked back from the figure in fanhao375 `docs/actuator-selection.en.md` of about 1 hour on 2600 mAh |
| Zero and 5 V parts, maximum | About 2.4 A | UBEC 5 V × 3 A converted to 7.4 V at 85% efficiency (the efficiency is assumed) |
| Abnormal: voltage collapse at P10 | About 26 A, within 0.24 seconds | fanhao375 `踩坑记录.md` "增益别一下加太多" |

fanhao375 also recommended 5 A. This is not based on a measurement of actual current, so treat it as a **starting value**. If the fuse blows while the robot is standing up, it loses torque and collapses. **Do not switch to a larger fuse.** Look for a short circuit, a jammed joint or a wrong gain.

### Risks that remain

These risks remain even after the fuses are fitted. This wiring has not yet been tested on hardware.

| Risk | Reason | What to do |
|---|---|---|
| **Battery contacts** | Contacts taken from a charger have an unknown rating and are weakly held. If the + contact touches − ahead of the fuse, **the fuse cannot protect you** | Fix them firmly with self-tapping screws and cover the solder joints with heat-shrink tubing. The first few times, feel whether the contacts are warm after use |
| **Head power wires** | If the black power wire comes off, all the head current returns through the GND of the thin signal cable. We also could not confirm the rating of the MOSFET (QM3006M6) on the UC-01 screw terminal side | Fit ferrules and tug on them. At first keep head movement tests short, and stop if the bus board or the wires get warm |
| **Thin wires and plugs** | Even a 3 A fuse can pass a current slightly above 3 A for a long time. JST PH connectors, which are the same size (2.0 mm), are rated at 2 A | Tug on the plugs to check them, and tie the wires so they do not get caught in the knees. Hang the robot up, test one joint at a time and feel the wires |
| **Head fuse blows** | If the 5 A head fuse blows, **the computer turns off but the leg servos keep holding torque** | If the robot stands as if frozen, hold it and remove the battery |
| **Exposed battery** | If the robot falls straight backward, the bottom edge of the battery hits first | Stick 2 mm EVA on the edge. It only softens the impact; it does not protect the battery. Use the robot only on the floor, and after a hard fall take the battery out and inspect it. Do not use or charge a dented battery |
| **Lowered torque limits are undone** | kryakva's robotd writes `torque_limit = 1000` (maximum) to address 48 of every servo each time it turns torque on (`robotd.toml`, source patches 0006 and 0011). Even if you halve it in the console, it goes back | Replace it with the robotd in [`software/robotd-head-limit/`](../software/robotd-head-limit/README.md) (legs 60%, neck 50%, beak 30%, not tested on hardware). Even after replacing it, keep your hands away. Do not turn the robot on near children or animals. Use `servo_report.py` to check that overload protection is on |
| **The battery itself** | Many NP-F550 batteries carry no markings | Choose a battery that has a built-in protection circuit and is marked with a continuous discharge of 5 A or more and KC certification |
| **Servo temperature protection at 80 °C** | PLA+ starts to soften at about 53 °C. The printed parts deform before the servo protects itself | Lower the servo temperature limit to 50 °C, and stop at 50 °C in the first tests as well. Set the angle limits and a low torque before any movement |
| **Pinched fingers** | The beak and neck close almost completely and the servos are strong. When the knee folds all the way, the gap between the shin servo and the thigh almost disappears (about 73 N by calculation at full torque, and still about 44 N when lowered to 60%). After a fall the robot moves to stand up by itself | While it is on, do not put fingers between the beak, neck and legs. Touch a fallen robot only after cutting the power or turning torque off. It is not a toy for young children |

### If something goes wrong with the battery

| Situation | What to do |
|---|---|
| **Swollen, crushed or torn, unusually hot, or smells** | Do not use or charge it. If you can remove it safely, take it out, put it on a non-flammable floor and keep it away from people and objects. Do not puncture or press it. Put tape over the contacts and ask your local authority how to dispose of it |
| **Smoke or fire** | Do not touch it. Get out, then call 119 (the emergency number for fire in Korea) |
| **Short circuit (sparks, blown fuse, hot wires)** | Remove the battery. Watch it for one hour. If it swells or gets hot, handle it as above. Pass [section 5 A](#5-checks-before-first-power-on) from the beginning, then start again with a fuse of the same value |
| **Over-discharge** | If the voltage measured with no load is below 6.0 V, do not use it in the robot. At 5.0 to 6.0 V, put it in a dedicated NP-F charger and watch it, but if the charger rejects it or it gets hot, throw it away. **Below 5.0 V (2.5 V per cell), do not charge it; throw it away** |

6.0 V and 5.0 V are our thresholds, based on typical cell voltages for 2S lithium-ion. If the battery maker gives its own values, follow those. At 6.6 V the robot software sits the robot down and then turns off **only the board**. The servos keep drawing power, so **always remove the battery when you are done.** Leaving it plugged in is the most common way to over-discharge it.

To charge, take the battery out of the robot and use a dedicated charger, with someone present.

## 2. Zero 3W 40-pin header

Pin numbers are **as seen from the side where the pins stick out**.

| Pin | Connects to | Wire colour | Voltage / function |
|---|---|---|---|
| 1 | IMU VCC | Red | 3.3 V |
| 2 | Amp VIN | Red | **5 V** |
| 3 | IMU SDA | Blue | I²C3 |
| 4 | UBEC +5 | Red | **5 V input** (board power) |
| 5 | IMU SCL | Green | I²C3 |
| 6 | UBEC − | Black | GND |
| 8 | UC-01 R | Yellow | UART2 `/dev/ttyS2` |
| 10 | UC-01 T | White | UART2 `/dev/ttyS2` |
| 12 | Amp BCLK (shared with mic SCK) | Purple | I²S3 |
| 13 | Amp SD (on/off) | Grey | GPIO |
| 14 | Common GND | Black | GND |
| 17 | ToF VIN, mic VDD | Red | 3.3 V |
| 29 | ToF SCL | Green | I²C5 |
| 31 | ToF SDA | Blue | I²C5 |
| 35 | Amp LRC (shared with mic WS) | Orange | I²S3 |
| 38 | Mic SD | Grey | I²S3 |
| 40 | Amp DIN | Brown | I²S3 |

⚠️ **There are two kinds of red wire.** Pins 1 and 17 are 3.3 V, pins 2 and 4 are 5 V. Feed the ToF only 3.3 V. Wrap tape of a different colour around the 5 V wires to tell them apart.

⚠️ **There is no protection circuit on the 5 V fed into pin 4.** If the polarity is reversed, the board burns out immediately. Do not plug in the UBEC output until you have measured it.

⚠️ **While the UBEC is supplying power, do not plug another 5 V source into the Zero's USB-C (OTG).** On board V1.12, the 40-pin 5 V and OTG VBUS are the same line (fanhao375 `tools/radxa/镜像使用说明.md`). For normal access use Wi-Fi and SSH.

## 3. Jumpers on each module

| Module | What to do |
|---|---|
| **UC-01** | Set the level switch to **3.3 V**. Use only pins R, T and G and leave V empty. Leave USB-C empty while it is connected to the Zero |
| **IMU LSM6DSV16X** (body) | AD0 → GND, CS → VCC. I²C address `0x6a`. The wires go through the neck to the head |
| **ToF VL53L8CX** | Connect SPI_I2C_N and NCS together and to GND. Leave MISO, INT and LPn empty. Address `0x29` |
| **Mic ICS-43434** | L/R → GND. Solder SCK and WS to the back of the amp's BCLK and LRC pads; take VDD from ToF VIN |
| **Amp MAX98357A** | Solder the speaker wires to the board; leave GAIN empty |
| **Camera IMX219** | Ribbon cable to the Zero camera connector. **Check which way the contacts face at both ends.** Just because it goes in does not mean it is in the right way |

Join the GND of the UC-01, ToF, IMU, mic and amp together and connect them to pin 14 with a single wire.

For the IMU orientation, the sensor's X axis is the robot's left, the Y axis is up and the Z axis is forward. Fix it firmly with screws. On fanhao375's robot the IMU was mounted at an 8.5° tilt, and because of that the robot fell backward as soon as the policy took over control.

## 4. Servo IDs and chains

| Joint | Right | Left | | Joint | ID |
|---|---|---|---|---|---|
| Hip yaw | 10 | 20 | | Neck pitch | 30 |
| Hip roll | 11 | 21 | | Head pitch | 31 |
| Hip pitch | 12 | 22 | | Head yaw | 32 |
| Knee | 13 | 23 | | Head roll | 33 |
| Ankle | 14 | 24 | | Beak | 34 |

The tens digit is the body part (1 right leg, 2 left leg, 3 head) and the units digit is the order from the body out to the tip. Left and right are **from the robot's point of view**.

```
Power board L ─ 20 ─ 21 ─ 22 ─ 23 ─ 24 ─ power only (3 A fuse)
Power board R ─ 10 ─ 11 ─ 12 ─ 13 ─ 14 ─ power only (3 A fuse)
UC-01 port 1 ─ 34 ─ 33 ─ 32 ─ 31 ─ 30
```

Each leg is fed with power from both ends. If you forget the power cable at the far end (cable 6), communication still works but the voltage drops under load. The head is fed from one end only, so that nothing bypasses the fuse.

### Servo bus cables (AMP 2.0-3P, wired 1:1)

⚠️ **Do not plug in cables 1, 6 and 12 as they come.** If you do, current bypasses the fuses. Modify them first as described in [section 1](#1-power-path-and-protection).

| No. | Section | Length | Quantity |
|---|---|---|---|
| 1 | Hip yaw (20 / 10) ← **only the signal wire plugs into power board L / R.** Solder the power wire to BAT+ through a 3 A fuse, and the GND wire to BAT− | 10 cm (4 cm in the source; longer here because it goes through the fuse) | 2 |
| 2 | yaw → roll | 15 cm (supplied with servo) | 2 |
| 3 | roll → pitch | 15 cm (supplied with servo) | 2 |
| 4 | pitch → knee | 6 cm | 2 |
| 5 | Knee → ankle | 15 cm (supplied with servo) | 2 |
| 6 | Free port on ankle ← **do not plug into the power board.** Solder the power wire to BAT+ through a 3 A fuse, and the GND wire to BAT− | 20 cm | 2 |
| 7 | UC-01 port 1 → beak (34) | 15 cm (supplied with servo) | 1 |
| 8 | 34 → 33 | 15 cm (supplied with servo) | 1 |
| 9 | 33 → 32 | 6 cm | 1 |
| 10 | 32 → 31 | 15 cm (supplied with servo) | 1 |
| 11 | 31 → 30 | 4 cm | 1 |
| 12 | UC-01 port 2 → power board UC-01, **signal and GND only.** Remove the middle power wire at both ends | 25 cm | 1 |
| 13 | Power board pads → 30 in the source (9 cm) | **Do not fit** | 0 |

The connector pins are **1 = signal, 2 = power, 3 = GND** (datasheet item 6-7). The Dynamixel XL330 is the other way round, with 1 = GND and 3 = signal. Check 1–1, 2–2 and 3–3 with a multimeter on every cable you make yourself. The middle wire is always power, and if power goes to another pin, parts burn out.

According to the datasheet, all three wires of the supplied cable are black. Tell them apart by **pin position**, not colour.

## 5. Checks before first power-on

Start without the battery. Have a multimeter and an **adjustable power supply with a current limit** ready. If even one step differs, do not go on to the next.

### A. Power off (continuity mode)

| # | Where to measure | Normal |
|---|---|---|
| 1 | Power board `BAT+` ↔ `BAT−` | No continuity |
| 2 | Power board `BAT+` ↔ V of the 5 connectors | Continuity on all |
| 3 | Power board `BAT−` ↔ G of the 5 connectors | Continuity on all |
| 4 | S of `L`, `R` and `UC-01`, against each other | Continuity between them, no continuity to V or G |
| 5 | S position of `L PWR` and `R PWR` | Not connected to anything |
| 6 | Every cable you made yourself | Continuity only on 1–1, 2–2, 3–3 |
| 7 | Zero header pin 2 ↔ pin 6, pin 1 ↔ pin 6 | No short circuit (with the modules connected to the board) |
| 8 | Battery contact + ↔ switch input `VIN` | Continuity. Compare + and − with the markings on the battery. The MOSFET switch does not conduct without power, so you cannot measure through to power board `BAT+` this way |
| 9 | V at the plugs of the leg servos and servo 34 | Connected only through the 3 A fuses. Measure before soldering in the fuses; there **must be no continuity**. If there is, there is a path that bypasses the fuse |
| 10 | GND at the ankle and hip yaw servo plugs ↔ `BAT−` | Continuity |

### B. Power on (DC voltage mode)

Start with the servos and the Zero **all disconnected**. Set the adjustable supply to 7.4 V with a current limit of 0.5 A. The current limit values are starting values that we chose.

| # | Step | Normal |
|---|---|---|
| 1 | Feed power into the switch input with only the power board connected | With the switch off, almost no voltage at power board `BAT+`. With it on, 7.4 V across V–G on every connector, and the middle pin is +. Current almost 0 |
| 2 | Connect the UC-01 | 7.4 V at the screw terminal, polarity matches |
| 3 | Connect the UBEC, with its output not plugged into anything | Output **4.9 to 5.2 V** (our threshold), polarity checked |
| 4 | Power off, connect the UBEC output to Zero pins 4 and 6, current limit 1.5 A | About 3.3 V on pins 1 and 17 |
| 5 | Power off, connect 1 servo | Idle current rises by about 20 mA (datasheet item 5-7) |
| 6 | Add to the chain one servo at a time | Total idle current of 15 servos about 0.3 A. No hot parts |
| 7 | Change over to the battery | Nearly the same as the battery voltage even at the end servos (24, 14, 30) |
| 8 | Turn the switch off; turn it on again, then remove the battery | Turns off immediately in both cases |

Do not connect the Zero until step 3 has passed.

## 6. Shutdown order

Even when the Zero is off, **the servos take power directly from the battery and keep holding torque.**

1. Lay the robot down. If you turn torque off while it is standing, it falls over.
2. Turn torque off (gamepad PS button).
3. Run `sudo poweroff` and wait until it has shut down completely.
4. Turn off the power switch. If you are done for the day, remove the battery too.

Skipping steps can corrupt the microSD card. In danger, ignore the order and remove the battery first.

## 7. Common faults

| Symptom | Cause and check |
|---|---|
| No servo responds at all | Check in this order: the login console is using `/dev/ttyS2`, the level switch, R/T swapped, no servo power |
| Several new servos respond wrongly | The factory ID is 1 on all of them. Connect only one at a time |
| Everything reboots when walking or standing up | Voltage drop. USB-PD power banks fall back to 5 V on overcurrent, so do not use them. Use the battery and short, thick wires |
| Turns off completely when standing up and does not come back on | Check the fuses. If one has blown, do not replace it before you find the cause |
| The whole body suddenly goes limp | Suspect a bad IMU wire contact. Solder it or use a locking connector, and leave slack at the neck |
| Control slows down and response is sluggish | The board is overheating. The RK3566 drops as low as 408 MHz at about 85°C. Fit a heatsink and turn off services you do not use |
| The beak servo is hot | It may be pushing constantly against the closed position. There is a recorded case of 60 to 70°C |

The R/T, level switch and fuse items are a checking order that comes from this wiring. The rest are cases recorded in fanhao375 `踩坑记录.md`.
