**English** | [한국어](roadmap.ko.md)

# Build roadmap

Setup: **Bambu Lab A1 · eSUN PLA+ · Pollen-shaped feet + TPU 90A soles** (roller skates are the last, optional stage)

Move to the next stage only **after you meet the pass criteria** of the current one. Next to a number, *(source)* means the value comes from the records of kryakva, fanhao375 or Pollen, and *(our threshold)* means it is a starting value we set. None of them has been verified on hardware in this repository.

Related documents: [Printing](../print/README.md) · [Parts](bom.md) · [Wiring](wiring.md) · [Software](software-setup.md)

```
1 Test prints ─┐
               ├─→ 3 Servo IDs, zero ─→ 4 Bench test ─→ 5 Assembly, foot check ─→ 6 Stand on a tether ─→ 7 Walking
2 Order parts ─┘                                                                                            │
                                                                   8 Train your own (optional) ←────────────┤
                                                                   9 Roller skates (optional, last) ←───────┘
```

You can start stages 1 and 2 at the same time. For the servos and bearings, though, it is safer to **buy one first**, fit it into the printed parts, and then order the rest.

## 1. Test prints

Before you print everything, print only the parts with tricky dimensions on the A1 in PLA+: **plate 1 (white) and plate 2 (orange)** of the project. They hold the zero point jig, `hip` and `yaw2roll` for checking the bearing and servo horn fit, and `ankle_left` with the `foot_left` that hooks onto it. Follow [print/README.md](../print/README.md) for the slicer settings, the parts list and how the feet attach.

| Pass criterion | If it fails |
|---|---|
| A 16×22×4 bearing goes in by hand and does not wobble | Adjust the slicer's hole compensation (X-Y hole compensation) in 0.05 mm steps. Do not scale the model |
| The servo goes all the way in and the screw holes line up | Check for leftover support, and correct first-layer spread (Elephant foot compensation) |
| An M2 screw does not strip after being removed and tightened 3 times | Increase the wall count and print again |
| The foot goes all the way on and does not move when you push and twist it by hand | Follow the fit adjustment in [print/README.md](../print/README.md) |
| The foot does not get loose or crack white after being put on and taken off 20 times *(our threshold)* | Adjust the print orientation and wall count, and modify the attachment area |

## 2. Order parts

| Pass criterion | If it fails |
|---|---|
| The servo label says **HD-1910-C001** | Return it. Similar names such as HL-2915 have a different voltage and pin order |
| The Zero 3W has a pin header and you have checked the board version | If it is V1.12, prepare the [fallback boot procedure](software-setup.md#if-v112-does-not-boot) |
| The battery is an **NP-F550** (not an F970) | The F970 is too thick to fit *(source)* |
| The **fuses (5 A, 3 A) and the power switch** have arrived | Without them, do not connect the battery. For the ratings see [wiring.md](wiring.md#parts-to-add) |
| The TPU 90A filament is dry | Dry it before printing. If it strings a lot, dry it again |
| You have a multimeter and a current-limited power supply | Without them, do not start stage 4 |

## 3. Servo IDs and zero points

The method is in [software-setup.md section 1](software-setup.md#1-servo-ids-and-zero-points-before-assembly-on-a-pc). Do one servo at a time.

Before this stage, **print the 2 TPU soles and fit them to the feet**. You need them for the foot check in stage 5.

| Pass criterion | If it fails |
|---|---|
| `check` shows no register mismatch | Write down the mismatched items and ask the seller about the firmware version. Do not overwrite them on your own |
| The ID survives a power cycle, and the position is near 2048 | Repeat `center` → `save` |
| All 15 are labelled, with no duplicate ID | `check` them again one by one |
| The speed measurement is similar to the other servos | If a servo is slow on the first measurement, measure it once more. If it stays slow, replace it |

## 4. Bench test

Lay the parts out without the frame and connect them. **Find faults before assembly, while they are easy to find.**

1. Go through tables A and B in [wiring.md section 5](wiring.md#5-checks-before-first-power-on) in order.
2. Make the SD card and do the [device check](software-setup.md#4-device-check).
3. Connect all 15 servos and look at the servo console.

| Pass criterion | If it fails |
|---|---|
| Everything in checklists A and B is normal | Cut the power immediately, and remove parts starting with the last one you added |
| Turning off the switch or removing the battery turns everything off | Do not use the battery until you find the wire that bypasses the switch |
| IMU `6a`, ToF `29` and `/dev/ttyS2` are confirmed | Check the overlay, the jumpers and the bootloader type, in that order |
| Servos stay at 15/15 for 10 minutes without dropping out *(our threshold)* | Split the chain in half to find the bad cable |
| The IMU values change when you tilt it, with no dropout for 10 minutes *(our threshold)* | Solder the wires or change to a locking connector |
| Board temperature is below 75°C after 10 minutes *(our threshold)* | Add a heatsink, turn off services you do not use |

## 5. Assembly and foot check

Follow the order of the original 3D guide (`upstream/axsystemshq_kryakva/docs/assembly/index.html`): legs → body → neck → head → battery.

**What differs from the original guide:** The feet and soles were changed to the Pollen shape (they go together the same way as the original), and the roller step is put off until stage 9. For the parts inside the beak, see [print/README.md](../print/README.md). The fuses go in line in the wires, and the switch goes behind the neck ([wiring](wiring.md#parts-to-add)).

- Every time you fasten a horn, set the servo to 2048 and tighten with torque on.
- Screws **must not go deeper than 2.5 mm** into the servo horn threads. At 3 mm they touch the servo body *(source)*. Keep to the screw length given for each step.
- You cannot reach the horn screws of `yaw_roll_motion` and `neck_pitch` later, so do not change the order.

| Pass criterion | If it fails |
|---|---|
| With power off, every joint moves to the end of its range without catching | Check the catching part for support marks and check the screw heads |
| No wire gets pulled when you move the joints to their limits | Fix the cable routing |
| Total weight is not far from about 874 g *(source: weight of the kryakva walking model)* | Check the infill and the parts. If the weight differs, the policy may not suit it |
| In the console, the +10° direction matches the screen for every joint | Check the horn assembly angle and the ID. Do not start by changing the sign settings |
| With everything sent to 2048, the legs are straight and left-right symmetric | Check the horn assembly angle and zero point of the joint concerned |

### Foot check

Do this **with the feet mounted and the TPU soles on them**. Foot height includes the thickness of the foot and the sole, so this check comes before checking the standing posture. If you replace a sole or a foot, **do all of it again**.

| # | Check | Pass criterion | If it fails |
|---|---|---|---|
| 1 | **Attachment**: push both feet forward, back and sideways, twist them and pull them down | Fully seated and does not move at all | Check the attachment. Do not walk with the foot held on temporarily with tape |
| 2 | **Height**: with calipers, measure from the bottom of the foot to the foot reference surface at four corners, left and right. Do not compress the sole | Left-right difference of 0.5 mm or less *(our threshold)* | Check the sole thickness and for bunching in the fit, then attach it again |
| 3 | **Leg length**: lay the robot down, set everything to 2048, and put a flat board against both feet | The board touches both feet at the same time | Compare again with the feet removed. If they still differ, check the hip, knee and ankle zero points |
| 4 | **Full contact**: support the robot with both feet on a flat floor and try to slide paper under all four sides | The paper does not go in on any side | Check for lifted sole edges and check the ankle zero point. Also check whether the legs splay outward |
| 5 | **Slip**: method below | **Does not slip before 35°** | Wipe the soles with alcohol. Also check the floor material |

**Slip test method.** Put one foot on a board of the same material as the floor you will really walk on, and place about 400 g on it, low and evenly spread so that it does not tip over. Tilt the board slowly and measure the angle at which the foot starts to slip. Do this three times for each foot.

35° corresponds to a friction coefficient of about 0.7. Pollen's walking training setup varies foot friction between 0.7 and 1.3 during training *(source: `foot_friction` in `microduck_velocity_env_cfg.py` of `microduck_rl`)*. We did not find any part of the kryakva patches that changes this range for walking. If the foot still does not slip above 52° (about 1.3), it is outside the training range, so write it down. The feet may catch and the robot may fall.

This test only looks at static friction. Passing it does not guarantee that the robot will walk well.

## 6. First standing up on a tether

Hang the body on a string and keep it **slack**. It should be just long enough to catch the robot only when it falls. Use a flat floor that is not slippery. Keep your fingers away from the leg joints, and keep a hand on the PS button of the gamepad. Turn on motion recording first.

| Pass criterion | If it fails |
|---|---|
| Both feet are fully seated and do not move by hand | Do not start |
| Pressing PS cuts the torque immediately. **Test this first with the robot lying down, before it stands** | Stop here. If the stop does not work, do not go on |
| You can remove the battery even while the robot is on the tether | Move things around first, then go on |
| It stands up by itself at least 4 times out of 5 *(our threshold)* | Check for voltage drop, zero points and foot slip |
| It stands for 60 seconds *(our threshold)* | If it immediately rushes off in one direction, suspect **IMU tilt** first. There is a recorded case of falling because of an 8.5° error *(source)* |
| The 5 A fuse does not blow | Do not raise the rating. Check for a short circuit, a jammed joint and the gains |
| After it comes down, the feet have not shifted and the soles have not peeled | Reinforce the attachment and the glue, then repeat the foot check |
| Servo temperature is below 60°C *(our threshold; protection trips at 80°C)* | Let it rest and find the jammed joint |
| Voltage stays at 6.6 V or higher while standing up *(low-voltage shutdown value in the source)* | Check for a full charge, thick wires, and the power wires at both ends of the chain |

Do not try to solve problems by raising the gain (P). At P10, a total current of about 26 A and a voltage collapse are on record *(source)*.

## 7. Walking

> The released policy was **trained with kryakva's TPU soles. Our soles are the same material but slightly rounder in shape.** The first walk is itself the first test. Start with the tether on and slack, and do not remove it until walking works.

**Before every walk:**

- [ ] Both feet are fully seated and do not move by hand
- [ ] The sole edges have not lifted and there is no dust
- [ ] The feet do not slide easily on the floor you will walk on today
- [ ] The PS stop works
- [ ] The battery is not swollen and no wire is pinched

Push the stick a little at a time.

| Pass criterion | If it fails |
|---|---|
| Walks 2 m straight, 4 times out of 5 *(our threshold)* | Look for the cause in the order below |
| Turns left and right on the spot | Foot friction, hip yaw zero point |
| 5 minutes in a row with no reboot *(our threshold)* | For a reboot, suspect the power before the software |
| The board does not drop to 408 MHz while walking | Intake and exhaust holes in the head, heatsink |

If it falls, check in this order:

1. **Feet**: looseness, lifted soles, slipping. If it takes short, quick steps, suspect too little friction. fanhao375 saw in simulation that the steps become short when the feet are slippery
2. Whether the IMU attitude and the gyro agree with each other (check in the recording)
3. Battery voltage
4. Zero points and joint play
5. Only then the filter or policy values

Change only one thing at a time and write down the result. fanhao375 found out that the IMU was the cause only after tuning values for three days.

### Sole care

TPU soles wear down too. As they get thinner, the foot height and friction change.

| When | What to do |
|---|---|
| Every walk | Check the foot attachment, lifted soles and dust |
| Every 1 hour of walking *(our threshold)* | Measure the sole thickness at four corners. Compare it with the values you wrote down when the soles were new, and compare left and right. Take photos of the wear pattern |
| Replacing the soles | If the left-right difference exceeds 0.5 mm, if any spot has worn more than 0.5 mm from new, or if it peels or tears, replace **both sides together** *(our threshold)* |
| After replacing the soles | Do all of items 1 to 5 of the [foot check](#foot-check), then start again from the 60-second stand in stage 6 |

If you swap in spare feet, you can change the soles without taking the robot apart. How to put them on and take them off is in [print/README.md](../print/README.md). Do it **with the battery removed**.

## 8. Train your own (optional)

This is not required if the robot walks. In this setup, the first reason to do it is **when it cannot walk stably with these soles**. First try a different TPU or a different floor. If it still does not work, put the foot shape (foot and sole) and the friction into the model and train again.

The method is in kryakva `training/patches/README.md`: set `pollen-robotics/microduck_rl` to commit `cb70b79` and apply the HD-1910 patches. The original walking policy was trained with 4096 environments and 7992 iterations. An NVIDIA GPU is practically required.

| Pass criterion | If it fails |
|---|---|
| You have first reproduced the original walking training, and it does not fall in simulation | Check the environment variables and the commit. Do not change anything until the original is reproduced |
| The friction measured in the slip test is inside the training range | Widen the friction range used in training |
| The exported ONNX has 61 inputs and 14 outputs | Check the observation layout |
| The real robot passes again from stage 6 onward | Go back to running on the tether |

`scripts/check_policies.py` is for checking the 3 original policies. A new policy needs a new reference trace.

## 9. Roller skates (optional, last)

Start this **after stage 7 passes reliably**. The policy comes before the parts. Swapping the feet for rollers is designed to take a single screw *(source)*, but **no roller policy has been published for the HD-1910 and this body.** Pollen's roller policy is for the XL330, so we do not use it. The detailed findings and the switching settings are in [software-setup.md section 10](software-setup.md#10-later-roller-mode).

1. **Get the policies.** Ask the author of kryakva or train them yourself. Until you have them, you do not need to print the wheels.
2. Make the rollers and wheels. Print the tires in TPU like the original, or use O-rings. Follow [print/README.md](../print/README.md) and [bom.md](bom.md).
3. If you train your own, measure the diameter, weight and friction of the wheels you made, put them into the model, and then train.
4. Remove the feet, mount the rollers, and change the `robotd` mode and the policy files **together**.
5. Start again from stage 6, on the tether.

| Pass criterion | If it fails |
|---|---|
| You have all the roller policies for driving, braking, standing up and fall protection, and the robot does not fall in a simulation that includes our wheels | Stop here. Do not substitute the walking policy or the XL330 policy |
| All 4 wheels spin freely by hand and do not wobble sideways | Check the bearing press fit and the axle screw tightness |
| The tires do not turn on the wheel or come off when pushed by hand | Change how the tires are fixed |
| Stands for 60 seconds on the tether *(our threshold)* | Check the left-right wheel height difference, the IMU and the zero points |
| Stops within 1 m on a stop command at low speed, 10 times in a row *(our threshold)* | Do not raise the speed. Check the braking policy |
| After switching back to walking, it passes the straight walk of stage 7 | Check that the mode and policy files are back to the walking ones, and check the foot attachment |

A robot on wheels keeps rolling even with torque off. **PS only releases the servo torque. It is not a brake.** Test in a flat, enclosed space, away from stairs and slopes.

## License

The original 3D models are CC BY-NC-SA 4.0, so **selling them or any other commercial use is prohibited**. When you share a modified version, credit the source and apply the same license. The kryakva code and documents are Apache-2.0. The kissqy policies are under a personal, non-commercial license.
