**English** | [한국어](README.ko.md)

# EVA shoe (optional, not tested on hardware)

A shoe used instead of the TPU sole. It has the same ankle joint, so it swaps with the [standard foot](../README.md#feet-and-soles) using one screw. `eva-shoe_A1_eSUN-PLAplus.3mf` contains 2 pairs of shoes and a joint test piece (about 61 g, 2 h 20 min). The bottom shape is kryakva's, so it differs from Pollen's by up to 2 mm.

The **shoe is the foot and sole combined into one part**. It uses the ankle joint the source already had, so we did not create a separate joint. The rollers later fit in the same place.

- **How it is fixed:** The groove in the heel hooks onto the ankle wedge, and the front is fixed from above with one M2×6 countersunk screw. The groove and round seat are meant to take side-to-side and twisting loads, and the wedge and screw are meant to take pull-off loads. There are no thin snap hooks, and the screw head is on the instep side, so it does not touch the foam.
- **Preparation:** Set one M2×4×Ø3 heat-set insert into the toe hole of each shoe, flush with the surface. For 4 shoes including spares, you need 4.
- **Taking it off:** Turn the power off → remove the toe screw → lower the front by 5-10° → pull the heel off the wedge. Leave the ankle and servo alone.
- **Putting it on:** Hook the heel → raise the front into place → tighten the screw. This is PLA+, so once the head touches, tighten only slightly more.

## Attaching and replacing the 2 mm EVA foam
1. Print [`foam-template/eva_2mm_template_A4.pdf`](../foam-template/eva_2mm_template_A4.pdf) at **100 % scale** and check the 100 mm bar with a ruler.
2. Cut the foam into L, R (including spares), B1 and B2.
3. The bonding surface has layer steps of about 0.2 mm. Sand it lightly, wipe it with alcohol, attach the foam with **thin double-sided tape**, and press along the rounded edges. The tape can be peeled off, so replacement is easy.
4. To replace the foam, take the shoe off, peel off the foam, clean off the remaining adhesive and attach new foam. If you attach foam to the spare shoes in advance, you can swap with one screw.

## Dimensions
| Item | Value |
|---|---|
| Bottom thickness of the source TPU sole (measured) | 2.00 mm |
| Space for the foam between the shoe bottom and the original ground plane (calculated at 5 points) | 2.00 mm |
| Change in height from ankle to ground | 0.0 mm (not counting foam compression and tape thickness) |
| Overlap with the ankle, along the fitting path 0-10° | Same as the source foot |
| Weight (shoe only, without supports) | About 11.7 g. The source is 13.5 g for the foot plus about 7.5 g for the sole |

Each foot becomes about 9 g lighter. The foam's friction and compression also differ from TPU, so **you must check on real hardware whether the source walking policy still walks well.** If the robot slips or is unstable, try a different foam material, or raise the shoe's infill to bring the weight closer to the original.
