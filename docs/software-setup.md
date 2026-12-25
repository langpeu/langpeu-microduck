**English** | [한국어](software-setup.ko.md)

# Software setup: from a blank SD card to walking

For: **Radxa Zero 3W + 15 HD-1910 servos**, with the software from [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) commit `a355eb63`

The commands come from kryakva's `software/zero_setup.md`. Anything taken from another file is noted where it appears. **We have not run this procedure on a real board.** What we did check is listed [at the bottom](#what-we-checked-and-what-we-could-not).

You do not need to train or build anything from scratch. The source repository includes the built control program and 3 trained policies (walking, standing up, fall protection).

> **Our sole shape differs slightly from the source.** These policies were trained with kryakva's TPU sole model. Our soles are also TPU, but rounder, like Pollen's. In simulation, walking and standing up both succeeded. We have not tested this on hardware.

## 0. Prepare the PC

```bash
git clone https://github.com/langpeu/langpeu-microduck
cd langpeu-microduck
scripts/fetch_upstream.sh          # downloads kryakva into upstream/
cd upstream/axsystemshq_kryakva    # run every scp below from this folder
```

On Windows, use Git Bash or WSL. If Git converts line endings to CRLF, files can break, so run `git config --global core.autocrlf false` before downloading (based on: fanhao375 `踩坑记录.md`).

## 1. Servo IDs and zero points (before assembly, on a PC)

Finish this **before assembly**. Once the robot is assembled, it is hard to connect the servos one at a time.

You need: a UC-01 (connected to the PC by USB-C), 7.4 V on the UC-01 screw terminal, and the printed zero-point jig (`cad/calibration_plate.step` in the source)

```bash
cd software/servo_console
pip install -r requirements.txt
```

Every servo leaves the factory with ID 1. Connect **only one at a time**, and turn the power off each time you swap. The ID table is in [wiring.md section 4](wiring.md#4-servo-ids-and-chains).

```
python new_servo.py check       # servo found, factory registers OK
python new_servo.py setid N     # N is the ID from the table
python new_servo.py center N    # shaft to the middle (2048), torque off
python new_servo.py save N      # save the zero
```

The default port is `COM3`. If yours is different, add `--port COM5` or `--port /dev/ttyUSB0`. Source: kryakva `hardware/servo_setup.md`.

- `check` turns the horn six times, 60° each. **Keep your hands and the jig clear** when you run it.
- Between `center` and `save`, align the horn to the jig.
- When `save` is done, write the ID and joint name on the servo.
- Turn the power off and on, then run `check` again to see that the ID and a position near 2048 are kept.

**For servo 30 (neck), save a backward angle limit of 30°** (the source uses 52°; 1° is about 11.4 steps; addresses 9 and 11). If the neck tilts back to 52°, it presses the power switch we added. In simulation, all 14 walking runs and all 32 standing-up runs succeeded with 30°. Move the joint to confirm which direction is backward, and read the saved value back. The limits for the other joints and the temperature limit are in step 1 of the [Build it tab of the model](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT).

## 2. Write the SD card

**Check your board version first.** Depending on the version, the image may not boot.

| Board | What to do |
|---|---|
| Older than V1.12 | "Basic procedure" below |
| **V1.12** (shipped since November 2024, Wi-Fi chip AIC8800) | Try the basic procedure first. If it does not boot, use the [V1.12 procedure](#if-v112-does-not-boot) |
| **V1.12J** (around September 2026, AIC8800DS2) | The V1.12 procedure, plus replacing the device tree |

Ask the seller for the version, then check the printing on the board when it arrives. The shipping dates and chips are as described in fanhao375's `踩坑记录.md` and `tools/radxa/镜像使用说明.md`. The two sources disagree. The author of kryakva wrote that 26.8.1 booted, but did not say which board version it was. fanhao375 wrote that both 26.2.1 and 26.8.1 hung on V1.12.

### Basic procedure

1. Download `Armbian_26.8.1_Radxa-zero3_trixie_vendor_6.1.115_minimal.img.xz` from `dl.armbian.com/radxa-zero3/Trixie_vendor_minimal`.
2. Check it against the `.sha` file next to it.
3. Use Armbian Imager to write it to a microSD card of 32 GB or more. In the profile, set up **Wi-Fi (5 GHz)** and the **user `duck`**. The commands below assume the user name is `duck`.
4. Insert the card, power on, find the address in your router's device list, and connect.

```bash
ssh duck@<Zero address>
```

The kernel version matters. The gamepad module and camera settings are for the `6.1.115` vendor kernel. Do not change the kernel with `apt upgrade`.

### If V1.12 does not boot

The symptom is that the board does not appear in the router's device list even several minutes after power-on. An LED that blinks twice at a time can also be normal operation, so do not judge by the LED alone.

**1) Check whether the board is faulty.** Write the official Radxa image to the same card and power on. If the official image does not work either, suspect the card, the power supply or the board. If only the official image works, continue below.

**2) Make a card with the Radxa bootloader.** fanhao375's `tools/radxa/build-armbian-card.sh` puts the Radxa bootloader into the Armbian image and also sets up Wi-Fi. This script is for **Armbian 26.2.1** `trixie_vendor_6.1.115_minimal`. The location of the old image is in `README.md` in the same folder. Run it on Linux or WSL.

```bash
scripts/fetch_upstream.sh --all        # from the repository root
cd upstream/fanhao375_microduck-replica/tools/radxa
# In card.conf, enter the Wi-Fi name and password, change the user password from the default (duck1234), then:
sudo bash build-armbian-card.sh <Armbian_26.2.1_...minimal.img.xz> card.conf
```

Read the script before you run it with `sudo`. Write the resulting `.img` to the microSD card. The first time, log in with `root` / `1234`. The `duck` user is created when you finish the prompts.

**3) For V1.12J, replace the device tree too.** The bootloader alone was reportedly not enough. Section 6 of `镜像使用说明.md` in the same folder has the commands to copy the bootloader and device tree from the official Radxa image (B1). They use `dd`, so **check the disk name twice**. The original text also says this is only a user report that its author did not verify directly.

**4) Put the overlays in a different file.** The Radxa bootloader **does not read** `/boot/armbianEnv.txt`. `setup_zero.sh` in section 3 edits only that file, so the sensor and camera ports stay off even if it finishes without errors. After you run `setup_zero.sh`, change the `fdtoverlays` line in `/boot/extlinux/extlinux.conf` to this, as a single line.

```
  fdtoverlays /boot/dtb/rockchip/overlay/rk3568-uart2-m0.dtbo /boot/dtb/rockchip/overlay/rk3568-i2c3-m0.dtbo /boot/dtb/rockchip/overlay/rk3568-radxa-zero3-rpi-camera-v2.dtbo /boot/overlay-user/duck-bench.dtbo
```

**We made this line ourselves and have not tested it.** It combines the items that `setup_zero.sh` turns on with the path format from fanhao375's script. Before rebooting, use `ls` to confirm that all four files exist, and make a copy of the original file. If you list a file that does not exist, the board may not boot. To undo the change, put the card in a PC and restore the copy.

**5) Wi-Fi.** If the board does not connect to a router in mixed WPA2/WPA3 mode, try switching the router to WPA2 only (`踩坑记录.md` "AIC8800 不支持 GCMP-256").

## 3. Ports and overlays

Copy from the PC.

```bash
scp -r software/zero duck@<Zero address>:/home/duck/zero
```

Run on the board.

```bash
chmod +x /home/duck/zero/*.sh /home/duck/zero/*/*.sh
cd /home/duck/zero
./setup_zero.sh
sudo reboot
```

If you made the card for V1.12, do step 4) above before rebooting.

⚠️ You must reconnect and run the command below **within 5 minutes after the reboot**. If you do not, the board goes back to the previous settings and reboots again. This is a safeguard in case Wi-Fi is lost.

```bash
sudo systemctl disable --now bench-rollback
```

## 4. Device check

Check these before starting `robotd`.

| Command | What you should see |
|---|---|
| `uname -r` | Starts with `6.1.115` |
| `ls /dev/ttyS2` | Servo bus port |
| `i2cdetect -y 3` | IMU `6a` |
| `i2cdetect -y 5` | ToF `29` |
| `aplay -l` | `duck-i2s3` |
| `ls /dev/video0` | Camera (its presence does not mean that video works) |
| `cat /sys/class/thermal/thermal_zone0/temp` | Below 85000 |

If several devices are missing at once, suspect the overlays before the wiring. If `/dev/ttyS2` exists but the servos do not respond, check whether another program is using the port.

```bash
fuser -v /dev/ttyS2      # must show nothing before robotd starts
```

## 5. Install the control program

Copy from the PC.

```bash
scp -r software/robotd duck@<Zero address>:/home/duck/duck-bench
```

Install on the board. This script only installs. It does not start the robot service.

```bash
chmod +x /home/duck/duck-bench/bin/* /home/duck/duck-bench/standalone/*.sh
sudo /home/duck/duck-bench/standalone/install.sh
```

The configuration file is `/home/duck/duck-bench/robotd.toml`. The joint directions, gains (P 5, D 0) and IMU orientation are set for this hardware. **If you wired and assembled the robot as in the source, do not change them.** In particular, raising the gains moves the policies away from the conditions they were trained in and makes the current surge.

**Before you start it**, switch to the [robotd with lower torque for the legs, neck and beak](../software/robotd-head-limit/README.md). The original uses maximum torque on every servo.

**Lay the robot down** and start it by hand. On start, the torque of all 15 servos goes off.

```bash
sudo systemctl start robotd
/home/duck/duck-bench/bin/robotctl --robot-socket /run/duck/robot.sock health --json
journalctl -u robotd -f
```

If the voltage drops while you test with a variable power supply, the low-voltage protection shuts the board down. The `[safety]` section of `robotd.toml` has a commented-out entry that turns this off, but **never turn it off when using a battery.**

## 6. Check joint directions and feet

The servo console cannot be used at the same time as `robotd`. Source: kryakva `software/servo_console/README.md`. Copy from the PC.

```bash
scp -r software/servo_console duck@<Zero address>:/home/duck/servo_console
```

Lay the robot down and run this on the board.

```bash
sudo apt-get install -y python3-starlette python3-uvicorn python3-websockets python3-serial
sudo systemctl stop padd robotd
cp -r /home/duck/servo_console /tmp/ && cd /tmp/servo_console
python3 server.py --port /dev/ttyS2
```

1. Open `http://<Zero address>:8080` in a browser. Check that it shows `online 15/15`.
2. **Press "Sliders = current positions" first**, then turn the torque on. In the other order, the servos jump to their previous targets.
3. For each joint, move the slider by +10° and check that the real joint and the screen move in the same direction.
4. **With the feet attached and their soles fitted**, keep the robot lying down, straighten the legs with "All to zero (2048)", and do the [foot check in roadmap.md](roadmap.md#foot-check). If you attach foam later, the foot height changes and you must repeat the check.
5. Quit with Ctrl+C and run `sudo systemctl start robotd`.

The source documentation does not mention any login for this console. Assume that anyone else on the same network can move the servos. Use it only on your home network, and quit it when you are done.

## 7. Gamepad

This section is for the DualSense. Before using a different controller, see [Choosing a gamepad](gamepad.md). This kernel has no driver for it, so you install a module.

```bash
cd /home/duck/zero
sudo cp -r hid-playstation-dkms /usr/src/hid-playstation-6.1.115-rk
sudo dkms install hid-playstation/6.1.115-rk
```

Set `UserspaceHID=false` in `/etc/bluetooth/input.conf` and **reboot the board**. If you restart only the bluetooth service, the adapter hangs.

1. Press the hole on the back with a pin for 5 seconds to reset the controller.
2. Hold Create + PS until the blue light blinks fast.
3. Run `bluetoothctl --timeout 30 scan on` and find the MAC of `DualSense Wireless Controller`.
4. `cd /home/duck/zero && sudo ./pair_ds.sh <MAC>`

| Button | Action |
|---|---|
| **PS** | **Stop: torque off on all servos** (the robot falls if it is standing) |
| Options | Stand up and step in place. If lying down, it does the protection motion first, then stands up |
| Left stick | Move forward, backward, left and right |
| Right stick left/right | Turn |
| Create for 4 seconds | Torque off and shut down the board |

If the gamepad connection is lost, the torque goes off after about 2 seconds. If PS does not respond, [pull out the battery](wiring.md#parts-to-add).

## 8. First standing and walking

Follow the criteria for steps 6 and 7 in [roadmap.md](roadmap.md). Start with the robot supported by a rope. **Every time you power on, first check that both feet are pushed all the way in and do not wobble by hand.**

```bash
sudo systemctl start robotd padd
```

1. Lay the robot on the floor and attach the rope loosely. Turn on the gamepad.
2. Press Options. You can stop at any time with PS.
3. Once it stands, slacken the rope. **Do not judge the walking while holding the body with your hands.** The walking policy fanhao375 used did not lift its feet when the body was held. Keep your hands 2-3 cm away and catch the robot only when it falls.
4. Push the left stick forward very slightly.

Once it works reliably several times, make it start automatically at boot.

```bash
sudo systemctl enable robotd padd
```

## 9. Optional items

| Item | Command | When |
|---|---|---|
| Motion log | `sudo /home/duck/zero/tick_journal/install.sh` | Best installed before the first standing. Needed to find out why the robot fell |
| Status web page (8082) | kryakva `software/duck_page/README.md` | After `robotd` is running |
| Camera color and exposure | `sudo /home/duck/zero/camera/setup_camera.sh` | After walking works |
| ToF calibration | Place the robot 600 mm in front of a bright, flat wall and run `cd /home/duck/zero && TOF_CAL="80 600" ./tof_check 5 20` | Once, after assembly is complete |

The board gets hot when the camera and ToF are on. Turn them on after walking is stable.

## 10. Later: roller mode

Attaching wheels is not enough to skate. **You need a roller policy in addition to the walking policy, and none that fits this hardware is currently public.** Once walking is stable, continue with [roadmap.md step 9](roadmap.md#9-roller-skates-optional-last).

### How to switch

`robotd` already has a roller mode. In the `[policy]` section of `robotd.toml`, change `mode = "walk"` to `mode = "roller"` and restart `robotd` (Pollen `deploy/robotd.toml` lines 182-200). There is also `robot.setMode`, which switches while running (Pollen `docs/robot/cheatsheet.md` lines 899-914). The `robotd` modified by kryakva automatically uses the `brake` motion when stopping on rollers, and after a fall it goes on to the protection motion and the roller standing-up policy (`software/robotd/src/patches/microduck/0014-…P19….patch`).

**Do not change only `mode` without a policy.** kryakva's `robotd.toml` names the policy files directly, so if you change only the mode, the walking policy may be selected while the robot is on wheels. You must change the policy files to the roller ones at the same time.

### Policies that exist now

| Policy | Target | Can this robot use it? |
|---|---|---|
| Pollen `roller.onnx`, `roller_crouch.onnx`, `roller_stand_up.onnx` | **XL330** | **No.** The servos, gains and body are different. The files are distributed as a separate policy bundle, not in the repository (`docs/design/policy-channel-design.md` lines 722-724, `scripts/seed-policies.sh`) |
| kryakva roller driving, braking, standing up | HD-1910, this body | These fit, but they are **not public.** Only names such as `rollers_hd1910_p5_v1_iter1998_home5.onnx` appear in the patch's test code, and the files are not in the repository |
| kissqy `roller/swizzle`, `crouch`, `spin`, `standup` | HD-1910, **a different body** | Not confirmed. The body, wheels and runtime program are different. The weights are distributed in kissqy's firmware bundle, and the repository has only information files. The license is personal, non-commercial. fanhao375, who put them in an image, wrote that they were not tested on hardware |

Sources: kissqy `microduck-hd1910/docs/MODEL-PROVENANCE.md` (commit `650d7025`), fanhao375 `software/image/overlay/usr/share/doc/microduck/模型说明.txt`

### Ways to get one

1. **Ask the author of kryakva.** The repository README has a Discord link. This is the fastest way, because policies trained on the same body already exist. However, if our wheels differ from the source (we do not use TPU), that is not a confirmed combination either.
2. **Train it yourself.** kryakva has the roller model and training settings. However, the training table in its README covers only walking, standing up and fall protection, so **the exact training commands for rollers are not public.** Below is what we found in the patches.

| Policy needed | Task name | Settings |
|---|---|---|
| Driving | `Mjlab-Velocity-Flat-MicroDuck-Rollers` | `MICRODUCK_ROLLER_RECIPE=aswizzle` |
| Braking | `Mjlab-Velocity-Flat-MicroDuck-Rollers` | `MICRODUCK_ROLLER_RECIPE=brake` |
| Roller standing up | `Mjlab-RollerStandUpHD-Flat-MicroDuck` | Full collision model |
| Fall protection | May not need new training | The roller test code in patch 0014 uses `fallsafe_hd1910_p5_v1_iter1999_home5.onnx`, which we already have, as is |

The task names are in Pollen `src/mjlab_microduck/tasks/__init__.py` and kryakva `training/patches/microduck_rl_hd1910.patch`, and the roller model is in kryakva `training/model/rollers/`. This model assumes tires 30 mm in diameter and a friction coefficient of 1.0. You must **measure the diameter, weight and friction of our wheels and put them in the model** before training. For the common environment variables and running `patch_mujoco_warp.py`, follow kryakva `training/patches/README.md`. Training does not start without this script.

## What we checked and what we could not

Checked on a PC:

- `scripts/fetch_upstream.sh` downloads the repositories at the specified commits
- `scripts/check_policies.py` passes: the 3 policies open in onnxruntime with 61 inputs and 14 outputs. The walking policy reproduces the outputs and target angles of the source's 500-tick recording
- The policies in our repository are the same files as the policies in the source `robotd` bundle
- Syntax of the Python files and the shell scripts for the board (we did not run them). The build scripts and patches in `software/robotd/src/` have CRLF line endings, and `build_microduck.sh` fails the syntax check because of this. These files are only used if you build it yourself
- kryakva's roller model opens in MuJoCo and has 14 driven joints and 4 free wheels

Not checked:

- Every step that needs a real board, servos or sensors
- Running the servo console and `new_servo.py` (only the syntax was checked)
- The contents of the built `robotd`, `robotctl` and `padd`. We did not rebuild them from source to compare
- The boot procedures for V1.12 and V1.12J, and the `fdtoverlays` line we made
- Whether these policies really stand and walk with the Pollen-shaped soles
- Roller training
