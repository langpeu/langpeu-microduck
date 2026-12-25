**English** | [한국어](servo-selection.ko.md)

# Choosing a servo: is the XL330 enough?

**Conclusion: we recommend 15 × HD-1910-C001.** The XL330-M288-T can also walk on flat ground, but its momentary peak torque reaches the stall limit, so there is almost no margin. At this size there is no reason to go up to a bigger servo such as the STS3215 or XL430.

| | XL330-M288-T | **HD-1910-C001** | STS3215 | XL430-W250-T |
|---|---|---|---|---|
| Weight | 18 g | **21 g** | 55 g | 57.2 g |
| Rated input voltage | 3.7 to 6.0 V | **4 to 8.4 V** | 7.4 V class | 6.5 to 12 V |
| Direct connection to NP-F550 (2S, max 8.4 V) | Over the rating | **Within the rating** | Possible | Possible, but not enough torque |
| Stall torque (7.4 V) | 0.74 N·m (extrapolated) | **1.47 N·m** | 1.91 N·m | 0.82 N·m (extrapolated) |
| Rated torque (7.4 V) | Not published by the manufacturer | **0.363 N·m** | 0.49 N·m | Not published |
| Robot weight | 821 g | **874 g** | 1,384 g | 1,417 g |
| Deep squat, relative to stall | 18 % | **10 %** | 12 % | 28 % |
| Walking momentary peak, relative to stall | **97 %** | **46 %** | Not calculated | Not calculated |

## Where the numbers come from

- **Our own calculation**: all joint torques below. They are MuJoCo simulation values, not measurements on hardware.
- **Manufacturer data**: the ROBOTIS e-manual for the XL330 and XL430, and the Feetech specification sheet for the HD-1910 (2026-09-07, stall ±10 %).
- **Extrapolated**: the 7.4 V stall torque of the XL330 and XL430. The manufacturer does not guarantee these values. They are scaled in proportion to voltage.
- **Seller listings**: the torque and weight of the STS3215. Sellers give different rated torques, 5 and 6.5 kg·cm, so we used the lower value.

## 1. Standing and squatting

The knee takes the largest torque. Units are N·m, for one leg. A knee angle of 0 degrees means the leg is fully straight.

| Robot | Default pose (58 degrees) | Knee at 88 degrees | Maximum within joint range | +100 g maximum | +200 g maximum |
|---|---|---|---|---|---|
| XL330 | 0.077 | 0.105 | 0.130 | 0.148 | 0.166 |
| **HD-1910** | 0.087 | 0.117 | 0.146 | 0.164 | 0.183 |
| STS3215 weight | 0.136 | 0.183 | 0.226 | 0.244 | 0.263 |
| XL430 weight | 0.139 | 0.188 | 0.231 | 0.249 | 0.268 |

The first two columns are with the center of mass over the middle of the foot. The maximum values also include cases where it is moved to points at 35 to 65 % of the foot length. The HD-1910 maximum is 40 % of rated torque, and 50 % with +200 g.

**A heavy servo spends its strength on its own weight.** The STS3215 has 30 % more stall torque, but the robot becomes 58 % heavier. So its squat load ratio (12 %) is no better than that of the HD-1910 (10 %). This comparison includes weight only. In reality the servo is also bulkier, so the robot would have to grow too, which makes it even worse.

## 2. Standing on one leg

The limit is the structure, not torque. The ankle has no side-to-side axis and the hip side-to-side angle is ±22 degrees, so even at full lean the center of mass gets only 2 to 4 mm inside the edge of the foot. The minimum torque needed in that limit pose is 0.056 N·m for the HD-1910 and 0.060 N·m for the XL330. These are values for the pose with the least torque, so the real values are higher. **Buying a stronger servo does not make it easier to stand still on one leg.**

## 3. Walking

**We compared the HD-1910 walk with reference data.** We used the policy published by kryakva and its 500-tick reference trace.

| Item compared | Result |
|---|---|
| Policy output | Error 0 |
| Target angle filter | Error 5×10⁻⁸ rad |
| Joint motion and tracking error (forward) | 1 to 15 % difference |
| Joint motion and tracking error (turning) | Mostly within 7 %, only the ankle 15 to 20 % |
| Walking frequency | 1.84 → 1.97 Hz (forward) |

The reference trace itself also appears to be a simulation recording. **There is no trace to compare the XL330 walk with, so it is less reliable.** We used exploreli's policy and training settings as they are.

We ran standing still, forward at 0.3 and 0.4 m/s, and turning at 0.5 rad/s, 5 times per condition, and the robot never fell. The table shows the worst value among the leg joints.

| Servo, voltage | Load | RMS | Top 1 % | Momentary peak | Top 1 %, relative to stall | Peak, relative to stall | RMS, relative to rated |
|---|---|---|---|---|---|---|---|
| XL330, 5.0 V | 0 | 0.145 | 0.474 | 0.596 | 91 % | 115 % | - |
| XL330, 6.0 V | 0 | 0.156 | 0.516 | 0.643 | 86 % | 107 % | - |
| XL330, 7.4 V (over the rating) | 0 | 0.168 | 0.548 | 0.718 | 74 % | 97 % | - |
| XL330, 7.4 V (over the rating) | +200 g | 0.201 | 0.652 | 0.771 | 88 % | 104 % | - |
| HD-1910, 6.0 V | 0 | 0.152 | 0.420 | 0.603 | 36 % | 51 % | 52 % |
| **HD-1910, 7.4 V** | 0 | 0.152 | 0.496 | 0.682 | **34 %** | **46 %** | **42 %** |
| **HD-1910, 7.4 V** | +100 g | 0.162 | 0.489 | 0.706 | 33 % | 48 % | 45 % |
| **HD-1910, 7.4 V** | +200 g | 0.172 | 0.505 | 0.714 | 34 % | 49 % | 47 % |

- Values above 100 % appear because the simulated motor model has a higher stall torque than the specification sheet (0.69 versus 0.52 N·m at 5 V), and because gear friction is added when the floor pushes back on a joint. Read those cases as having no margin.
- The XL330 did not fall at 5 V either, but it got slower. With a 0.4 m/s command it reached 0.32 m/s at 7.4 V and 0.24 m/s at 5 V.
- The HD-1910 maximum comes from the hip side-to-side joint, and the XL330 maximum from the ankle. The policies and control stiffness differ, so you cannot put the torque difference down to the servos alone.
- Be careful with new XL330s. Pollen's training code notes that the metal-gear version with V4 firmware limits supply current to 1 A in position control. Calculated with those model values, motor torque stops at about 0.6 N·m even at 7.4 V.

## 4. 2 mm EVA foam soles

> The default sole has changed to TPU. The calculation below is for using the [EVA shoe](../print/eva-shoe/README.md).

We ran the HD-1910 walking policy at 7.4 V, 8 times per condition. In training, the sole friction coefficient was randomized over **0.7 to 1.3**. We did not find any separate randomization of sole thickness error.

**It walks if the friction coefficient is 0.4 or higher.** It never fell, even at 0.2, but turning breaks down at 0.3 and below.

| Friction coefficient | Forward (command 0.3 m/s) | Turning (command 0.5 rad/s) | Sideways drift while going forward | Ankle RMS (0.4 m/s) |
|---|---|---|---|---|
| 0.2 | 0.137 | 0.06 | -0.05 rad/s | 0.230 |
| 0.3 | 0.169 | 0.29 | -0.05 | 0.198 |
| 0.4 | 0.184 | 0.47 | **-0.25** | 0.155 |
| 0.5 | 0.185 | 0.48 | -0.18 | 0.152 |
| 0.6 | 0.186 | 0.48 | -0.15 | 0.152 |
| 0.7 to 1.3 (training range) | 0.188 to 0.190 | 0.46 to 0.48 | -0.13 to -0.09 | 0.151 |
| 1.6 | 0.189 | 0.45 | -0.11 | 0.150 |

- **The friction coefficient of EVA is an assumption.** We did not find reliable measurements for each floor material. The only value our search turned up is 0.63, from a [forum post](https://biomch-l.isbweb.org/forum/biomch-l-forums/biomch-l-1988-2010/11786-summary-of-foam-coefficient-of-friction) that gives no test conditions, and there is a [study](https://www.researchgate.net/publication/332404433_Friction_control_of_a_resin_foamrubber_laminated_block_material) saying it depends on the foam's void ratio. For TPU, there is a [measurement study](https://www.researchgate.net/publication/360794510_The_Effect_of_Footwear_Outsole_Material_on_Slip_Resistance_on_Dry_and_Contaminated_Surfaces_with_Geometrically_Controlled_Outsoles) reporting more than 1.0. We checked all three only through search summaries and could not read the originals.
- If 0.63 is right, it is slightly below the training range (0.7). The robot will walk but may drift a little more. Dust lowers it further.
- **How to measure at home**: glue EVA to a finished foot, place it on the actual floor material, and tilt the floor material. If the angle where it starts to slip is **35 degrees or more, the coefficient is 0.7 or more**. At 22 degrees it is 0.4. If it slips before 22 degrees, change to a thin rubber sheet.

**A height error of ±2 mm was not a problem.**

| Sole thickness error | Forward (command 0.3 m/s) | Turning (command 0.5 rad/s) | Change |
|---|---|---|---|
| Both feet ±1, ±2 mm | 0.190 | 0.46 to 0.47 | None |
| Left foot only ±1 mm | 0.187 to 0.192 | 0.46 to 0.48 | Hip side-to-side load while standing rises from 0.050 to at most 0.072 N·m |
| Left foot only ±2 mm | 0.183 to 0.191 | 0.46 to 0.48 | The same load rises to at most 0.077 N·m |

If the left and right thicknesses differ, one hip works harder while standing, so cut the soles for both feet from the same sheet. This analysis assumes a rigid sole. It does not include the EVA compressing and shearing sideways, getting thinner over time, or the glue coming off.

## 5. Selection criteria

1. Is the top 1 % torque while walking 60 % of stall torque or less?
2. Is the RMS 60 % of rated torque or less? For servos with no published rating, is it 20 % of stall or less?
3. Is the battery voltage within the servo's rating?

| | No. 1 | No. 2 | No. 3 |
|---|---|---|---|
| XL330, 7.4 V | Fail (74 %) | Fail (23 %) | Fail |
| **HD-1910, 7.4 V** | Pass (34 %) | Pass (42 %) | Pass |
| **HD-1910, +200 g** | Pass (34 %) | Pass (47 %) | Pass |

The 60 % and 20 % limits are rules of thumb we chose to allow for heating and simulation error. They are not manufacturer limits.

- **If you are buying new**: HD-1910-C001. You do not need to change it even with up to 200 g of added load.
- **If you already have XL330s**: they will walk as they are. Avoid extra load, and accept that a direct 7.4 V connection is over the rating.
- **If the load is over 200 g**: it is outside the range of this analysis, so you must calculate again.
- **If you want to carry 1 kg or more, or scale up to around 40 cm tall**: the STS3215 class is the right one, but that means designing a different robot.

The servos, printed parts and walking policy are one set. You cannot use parts or policies made for the XL330 on the HD-1910 as they are.

## 6. What this analysis does not include

- **Falling and standing up.** The impact of a fall can be larger than walking loads and can be the main cause of gear damage.
- Servo temperature, battery voltage drop, slopes and steps, and the load on the beak servo.
- Flex of the printed parts and assembly play. The 0.5 degree gear backlash of the HD-1910 is included.
- Walking with the STS3215 and XL430. There is no matching policy, so we compared static poses only.

To reproduce the results, see [analysis/README.md](../analysis/README.md). The full numbers are in `analysis/results/`.
