**English** | [한국어](README.ko.md)

# Rollers (later option, not tested on hardware)

A wheel module that fits directly in place of the foot. It is not on the main print plates.
Project: [`../a1/roller-later_A1_eSUN-PLAplus.3mf`](../a1/roller-later_A1_eSUN-PLAplus.3mf) (slicing checked, about 39 g, about 1 h 45 min)

| File | Quantity | Description |
|---|---|---|
| `roller_x2_PLAplus.stl` | 2 | Source shape, unchanged. Left and right are the same |
| `bushing_x4_PLAplus.stl` | 4 | Source shape, unchanged |
| `wheel_oring_x4_PLAplus.stl` | 4 | **Modified:** O-ring groove added to the source rim. Replaces the TPU tire |

## What to buy
| Part | Quantity |
|---|---|
| Rubber O-ring **JIS P22.4** (inner diameter 22.1 × thickness 3.5 mm, NBR) | 4 + spares |
| MR126ZZ bearing (6 × 12 × 4) | 8 |
| M2.5 × 14 screw | 4 |
| M2×4×Ø3 insert | 2 |

## Dimensions
- The groove floor diameter is 23.14 mm, so the O-ring stretches about 4.7 % when fitted.
- The calculated outer diameter is 30.0 mm, the same as the source tire. The axle height is also unchanged.
- The overlap between the roller and the ankle is 0. When we moved the ankle through 9 angles from −73° to 66°, the narrowest gap was 2.6 mm.
- The robot stands 23.5 mm higher than with the feet. The distance between the front and rear wheels is 65 mm, and between the left and right wheels in the standing pose it is 78 mm.
- You can see how it attaches in the Fit skates tab of the [3D model](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT).

## Assembly
1. Set an M2×4×Ø3 insert into the toe hole of the roller body with a soldering iron.
2. Push one bearing into each wheel from each side, and stretch an O-ring into the outer groove.
3. Put a bushing in the middle of the bearings.
4. Place the wheel between the two walls of the roller body, insert an M2.5×14 screw from the side with the recess for the head, and tighten it. Even when tightened until the walls touch the bushing, the wheel must still turn easily by hand. Each roller takes 2 wheels, one in front and one behind.

The order follows kryakva's assembly manual. Fitting the O-rings is the only part we changed.

## Swapping
Turn the power off, remove the toe screw and take off the foot. Then hook the heel of the roller onto the wedge, raise the front, and fasten it with the same screw.

## Cautions
- The source tire has a flat face 7.4 mm wide, but an O-ring touches the ground along a thin rounded line. The rolling resistance and sideways grip are different, so we do not know whether the source roller policy will work as is.
- A separate roller policy is needed, and none is public for this body ([details](../../docs/software-setup.md#10-later-roller-mode)). Do not run it with the walking policy.
- The stop button only turns the servo torque off. It is not a brake, so the robot can keep rolling. Use it away from stairs and slopes.
