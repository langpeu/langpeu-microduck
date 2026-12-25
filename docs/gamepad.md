**English** | [한국어](gamepad.ko.md)

# Choosing a gamepad

**This robot uses a standard DualSense (PS5).** You do not need it until the walking stage, so it can be the last thing you buy. Pairing and buttons are in [software-setup.md, section 7](software-setup.md#7-gamepad).

What follows comes from reading the program code and documents. It has not been tested on a real robot.

## Why the DualSense

kryakva's `padd` treats the controller as lost **when its motion sensor signal stops for 0.25 seconds** (`--silent-after-ms 250` in `padd.service`). A DualSense keeps sending this signal even when nobody touches it. With a controller that has no motion sensor, the robot has to wait until Bluetooth reports the lost connection, and until then **it may keep walking on the last command.** We could not confirm how many seconds that takes.

kryakva added this feature (change P25). Pollen's original `padd` does not have it.

| After the link drops | Controller whose motion sensor is detected | Any other controller |
|---|---|---|
| Loss noticed | After about 0.25 seconds | When Bluetooth reports it (time not confirmed) |
| Walking stops | Within 1 second of the signal stopping | About 0.5 seconds after it is noticed |
| Torque off (a standing robot falls) | About 2 seconds after the signal stops | About 2 seconds after it is noticed |

## By type

| Controller | Verdict |
|---|---|
| **DualSense** | **Recommended.** The author of kryakva drove this robot with it, and there is a pairing script |
| Unbranded Switch-style pad (Bluetooth name `Pro Controller`, 6-axis gyro) | Listed in kryakva's parts list. Pollen's documents say it streams its motion sensor all the time. Not confirmed whether our board's kernel detects it out of the box |
| Bluetooth Xbox Wireless Controller | On the supported list, with the same buttons. It has no motion sensor, so a lost link is noticed late. Early Xbox One and Xbox 360 controllers without Bluetooth do not work |
| 8BitDo with a Switch mode | May work. We found no test record |
| 8BitDo with only 2.4G and Bluetooth (for Android) | Not recommended. Its Bluetooth connection is not confirmed, and a motion sensor signal is unlikely |
| **2.4G USB dongle** | **Do not use.** The dongle stays plugged in when the controller drops out, so the loss may go unnoticed |

If you buy a used controller, check it for stick drift. With drift, the robot may walk while you are not touching the sticks.

This repository does not yet explain how to pair Xbox and Switch-style pads. Pollen's documents use `robotctl pad pair`, which goes through `configd`, and the install bundle we use does not include `configd`.

## Check before the first walk

Whatever controller you use, let the robot walk while it **hangs from a string**, then switch the controller off. Time how long it takes to stop and to turn the torque off. Also press the middle button (PS, Xbox or Home) and check that the robot stops. If nothing responds, pulling the battery is the last way to stop it.
