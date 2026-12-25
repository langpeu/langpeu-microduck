**English** | [한국어](bom-notes.ko.md)

# Buying notes

> These are our notes from before we picked the products. **When you buy, follow the [shopping list](bom.md).** Prices and shops below are out of date.
>
> The `ali.click` links come from the kryakva parts list, so they may be that project's affiliate links.

Prices were checked on 2026-12-23 (gamepad on 12-25), using exchange rates of 1,338.9 KRW per US dollar and 199.56 KRW per yuan.

**How to read the prices.** We could not open the sales pages directly, so we did not confirm a single real checkout page. The "Basis" column means the following.

- **search summary**: a price shown in search results. It may differ from the current price or stock.
- **repository record**: a mainland China purchase price written down by a clone project. Shipping to Korea is not included.
- **substitute price**: the price of a similar product.
- **unknown**: we found no price, so it is left out of the totals.

## Totals

| Build | HD-1910 | XL330 | Unknown items left out of the total |
|---|---:|---:|---|
| Walking only | 802,711 KRW | 804,828 KRW | HD: C4, C5, P2, P4 to P6, F2, F4, F6 / XL: C10, P2, P4 to P6, F2, F4, F6 |
| With camera, distance sensor and sound | 867,541 KRW | 850,309 KRW | Same as above |

Shipping, customs duty, VAT, spare parts, tools and roller parts are not included. We already own the printer (Bambu Lab A1) and eSUN PLA+, so they cost nothing here.

The HD-1910 15-piece bundle is $337.89, which is over $150, so tax applies to the full amount. With only 10% VAT the servos come to about 498,000 KRW. With 8% customs duty as well, about 537,000 KRW. The actual rate is set at customs clearance.

## Buying conditions for the two servos

In Korea the two servos cost almost the same. The XL330 is 26,400 KRW (VAT included) at the ROBOTIS Korean store, so 15 cost 396,000 KRW. The HD-1910 is about 452,000 KRW before tax. The claim in overseas material that "the XL330 is two or three times more expensive" does not hold in Korea.

| | HD-1910-C001 | XL330-M288-T |
|---|---|---|
| Rated voltage | 4 to 8.4V. NP-F550 (8.4V max) is within range | 3.7 to 6.0V. Connecting it straight to the battery like the source exceeds the rating |
| Stall torque | 12kg·cm (6V), 15kg·cm (7.4V) | 0.60N·m, about 6.1kg·cm (6V) |
| Delivery | Overseas shipping | 40 days to prepare at the Korean store (holidays excluded) |
| Electronics to buy with it | UC-01, UBEC, I2C IMU, distribution PCB. A lot of soldering | HAT, imu_to_dxl. Little soldering |

**We recommend the HD-1910.** The reason is not price. The battery voltage is within its rating, it has the torque, and a clone that walks with the same setup is public. Printed parts for the two servos are not interchangeable, so you must decide before printing.

## Items

### HD-1910 route only

| No. | Item | Exact model | Qty (spare) | Unit price (KRW) | Subtotal (KRW) | Where to buy | Basis | Notes |
|---|---|---|---|---:|---:|---|---|---|
| A1 | Bus servo | Feetech HD-1910-C001 (=HD1910M, TTL, AMP2.0-3P) | 15 (+1) | 30,160 | 452,401 | AliExpress 15-piece bundle item 3256813306677349 ($337.89) | search summary | Check that the part number has C001. Listings at $6.88 to 13.80 each are left out because some do not match the specs |
| C1 | Servo bus board | Fashion Star UC-01 (TTL/USB) | 1 | 10,979 | 10,979 | fashionstar.com.hk | search summary | RUC-01 ($22.40) is a different board. The kryakva link address contains ruc-01, but its schematic and documents say UC-01. The connectors must be removed and resoldered |
| C2 | 5V supply | UBEC 5V/3A, minimum input 6V or lower (e.g. Hobbywing 3A 2-6S, 5.5-26V) | 1 | 12,037 | 12,037 | Hobbywing direct, Racedawg RC | search summary | With a 7V minimum input, the board may shut off as the battery drains. Set the output jumper to 5V. Not checked whether 43x17x7mm fits in the head |
| C3 | IMU | LSM6DSV16X I2C module (same board as in the kryakva photo) | 1 | 32,857 | 32,857 | SparkFun SEN-21325 price used as the reference. Price of the specified module is unknown | substitute price | The SparkFun board defaults to address 0x6B and has different hole positions, so it may not fit as is. kryakva uses AD0=GND (0x6A). [AliExpress link given by kryakva](https://ali.click/7mflq15). A board whose name ends in V16X, 18x15mm, with 2 holes. The robot cannot walk without it |
| C4 | Power distribution PCB | kryakva power_board (50.0x10.8mm, 2 layers, 1.6mm, 1oz) | 1 (+4) | unknown | unknown | Order power_board_gerber.zip from JLCPCB or similar | unknown | Keep the 1.6mm thickness |
| C5 | PCB header | CJT A2007WV-3P (AMP 2.0mm 3-pin vertical) | 10 | unknown | unknown | Search "A2007WV-3P" on Taobao or AliExpress | unknown | Not the same standard as JST PH, JST EH or 5264 |
| C6 | Extra servo cables | AMP2.0-3P 1:1 wiring: 4cm 1, 6cm 3, 10cm 2, 20cm 2, 25cm 1 | 9 (+3) | 399 | 3,592 | BoBo list unit price of the 20cm cable applied to all | substitute price | The BoBo link is a "双头反向" (reversed) product. A continuity test for 1-1, 2-2, 3-3 is a must |

### XL330 route only

| No. | Item | Exact model | Qty (spare) | Unit price (KRW) | Subtotal (KRW) | Where to buy | Basis | Notes |
|---|---|---|---|---:|---:|---|---|---|
| A2 | Bus servo | ROBOTIS XL330-M288-T (902-0163-000) | 15 (+1) | 26,400 | 396,000 | robotis.com Korean store (VAT included, 40 days to prepare, holidays excluded) | search summary | M077-T has a different gear ratio. Not compatible with the printed parts for the HD-1910 |
| C7 | HAT | ELEC RPI Robot HAT (for Radxa ZERO 3W, fully assembled) | 1 | 60,103 | 60,103 | AliExpress | search summary | The $16.85 "HATD1" may be a different board |
| C8 | Bus IMU | imu_to_dxl (LSM6DSV16X, Dynamixel protocol, ID 200) | 1 | 30,380 | 30,380 | AliExpress | search summary | Ask the seller to confirm it has Dynamixel firmware, not Feetech firmware |
| C9 | Servo ID setter | ROBOTIS OpenRB-150 (902-0183-000) | 1 | 27,500 | 27,500 | robotis.com Korean store (VAT included, 1 day to prepare) | search summary | Not needed if you have a U2D2 |
| C10 | Bus splitter | JST EH 3-pin splitter (2 legs, 1 head, 1 IMU) | 1 | unknown | unknown | undecided | unknown | The HAT has 2 TTL ports. Not checked whether the BoBo HUB (69 yuan) is compatible with XL330 connectors |

### Common to both routes

| No. | Item | Exact model | Qty (spare) | Unit price (KRW) | Subtotal (KRW) | Where to buy | Basis | Notes |
|---|---|---|---|---:|---:|---|---|---|
| B1 | Main board | Radxa ZERO 3W / RAM 2GB / no eMMC / 40-pin header soldered | 1 | 92,371 | 92,371 | ALLNET China (out of stock when searched). Taobao record 299 to 309 yuan | search summary | Do not confuse with ZERO 3E (no Wi-Fi), the older Radxa Zero, or versions with eMMC |
| B2 | Heatsink | Radxa Heatsink 5519A (AE015A) | 1 | 3,989 | 3,989 | fanhao375 Taobao record (price of the heatsink alone), model specified by kryakva | repository record | Other shapes may collide with the clamp. [AliExpress link given by kryakva](https://ali.click/r7clq14) |
| B3 | microSD | 32GB or more, A1/A2, genuine SanDisk or Samsung | 1 (+1) | 7,982 | 7,982 | Going price in the BoBo list. Buying in Korea is recommended | repository record | Do not use cheap no-name cards |
| P1 | Battery + charger | 2 NP-F550 + dual charger (K&F KF28.0046) | 1 | 44,235 | 44,235 | kentfaith.kr | search summary | NP-F750/F970 are too thick to fit. Check for a built-in protection circuit and a marking of 5A or more continuous discharge (not confirmed for this product). kryakva specifies the ZITAY NP-F550C |
| P2 | Battery contacts | NP-F charger **that charges from USB 5V** (taken apart for its 2 contacts and 2 self-tapping screws) | 1 | unknown | unknown | Camera parts shops, AliExpress | unknown | ⚠️ Do not open a charger that plugs directly into a wall outlet. About 300V remains even after unplugging, with a risk of electric shock. Never plug an opened charger back into power; throw it away. Off-the-shelf plates (about 8mm thick) do not fit in the body |
| P3 | Wire | Silicone wire 16AWG red/black 50cm each, 18AWG red/black 50cm each, 28AWG in several colors, Dupont terminals | 1 | 2,993 | 2,993 | fanhao375 list (10+5 yuan) | repository record | 28AWG only for the IMU and small sensors. Do not use it for power or for the bus board GND |
| P4 | 5A fuse | Axial, slow-blow, 32V DC or more, breaking capacity 50A or more, with wire leads | 2 (+2) | unknown | unknown | DigiKey, Mouser, Eleparts | unknown | 1 main fuse, 1 for the head. Solder in line with the wire. The Littelfuse 473 series is similar, but we could not confirm the part number or breaking capacity |
| P5 | 3A fuse | Same type as P4, 3A | 5 (+3) | unknown | unknown | Same places as P4 | unknown | 4 for the leg power wires, 1 for the head servos. Solder in line with the wire |
| P6 | Wire tidying | Black braided sleeve 6mm 40cm and 3mm 50cm, 20 black cable ties 2.5x100mm, heat-shrink tubing in several colors | 1 | unknown | unknown | Devicemart, AliExpress | unknown | For tidying the neck bundle and leg wires |
| P8 | Power switch | Pololu 2815 Big MOSFET Slide Switch HP (4.5 to 32V DC, about 16A) | 1 | 11,367 | 11,367 | pololu.com and distributors | search summary | Small rocker switches are left out because many have only an AC rating. The MP and SP versions have lower current ratings, so check for HP. Off is not a full disconnect, so also remove the battery for storage |
| M1 | Bearing 16x22x4 | MR2216-2RS (=ET2216, DDA-2216) | 11 (+2) | 581 | 6,388 | BoBo Taobao record. One AliExpress example is 10 for $29.40 | repository record | Check the 4mm width |
| M2 | Bearing 10x15x3 | 6700 open type | 3 (+1) | 194 | 581 | BoBo Taobao record | repository record | Shielded ones may be 4mm wide, so check for 3mm |
| M3 | Bolts | M2 socket head x4 32, x6 87, x8 7, x12 4 / M2.5x6 4 / countersunk M2x6 2, M2.5x6 2 / self-tapping M2.3x4 4, x6 2 | 1 | 5,348 | 5,348 | fanhao375 list price of a 600-piece set | repository record | Check that the set has at least 87 M2x6 and includes M2.3 self-tapping screws. Quantities are for HD |
| M4 | Insert nuts | M2x4 OD 3.0 11 pcs (body 9 + feet 2), M2x3 OD 3.2 9 pcs | 1 | 4,390 | 4,390 | fanhao375 list price of a 400-piece set | repository record | Check the outer diameter. Quantities are for HD. Rollers need 2 more M2x4 |
| M5 | Foot fastener | M2x6 countersunk bolt (1 per foot. Same as the 2 countersunk M2x6 in M3) | 0 (+4) | 0 | 0 | Included in M3. Only spares added | included in M3 | The screw that holds the foot at the toe. Based on print/README.md. Keep spares, because it is loosened and tightened often |
| F1 | EVA foam | 2mm, 30x50cm, hardness 38 (Shore C) or higher | 2 | 1,100 | 2,200 | Auction A564543663 (shipping 3,000 KRW extra) | search summary | Ask if the listing does not state the hardness. Pick something firmer than soft craft sponge |
| F2 | Removable double-sided tape | 3M 9425 (strong side toward the foam) | 1 | unknown | unknown | Korean tape shops, online marketplaces. 19mm or 25mm wide | unknown | For the beak foam and spacer and the battery corner foam. We found no data on the EVA and PLA+ combination. Test on scraps first. 9425HT is a different product |
| F3 | PLA+ white or ivory | eSUN PLA+ about 190g (supports included) | 1 | 0 | 0 | already owned | already owned | Body, legs, head top. About 290g if you print everything in one color |
| F4 | PLA+ orange | eSUN PLA+ about 105g (supports included) | 1 | unknown | unknown | eSUN sellers | unknown | Ankles, feet, head bottom, beak, eye rim. Not needed if you do not care about color |
| F6 | TPU 90A | 1.75mm, about 16g (supports included) | 1 | unknown | unknown | Bambu Lab, eSUN and others | unknown | 2 soles. Avoid 85A because it has no A1 profile. Feed directly from the external spool |
| F5 | Double-sided foam tape | About 1mm thick | 1 | 0 | 0 | Stationery shop | price left out | For fixing the switch and UBEC |
| G1 | Gamepad | **Sony DualSense (PS5) standard version** | 1 | 109,000 | 109,000 | [PlayShop](https://playshop.co.kr/product/ps5-%EB%93%80%EC%96%BC%EC%84%BC%EC%8A%A4-%EB%AC%B4%EC%84%A0-%EC%BB%A8%ED%8A%B8%EB%A1%A4%EB%9F%AC-%ED%99%94%EC%9D%B4%ED%8A%B8/19/) and other Korean sellers | search summary | Usually in the 80,000 to 110,000 KRW range. You can buy it just before the walking stage. We did not check the DualSense Edge. For why we chose it, see [gamepad.md](gamepad.md) |

### Optional (not needed to walk)

| No. | Item | Exact model | Qty (spare) | Unit price (KRW) | Subtotal (KRW) | Where to buy | Basis | Notes |
|---|---|---|---|---:|---:|---|---|---|
| O1 | Camera | Radxa Camera 8M 219 (IMX219) | 1 | 21,409 | 21,409 | Search price from an overseas seller (recheck the seller) | search summary | Generic IMX219 cameras have 15 pins, so you may need a 22-pin adapter cable. [AliExpress link given by kryakva](https://ali.click/xiclq13) |
| O2 | ToF distance sensor | VL53L8CX module | 1 | 23,458 | 23,458 | AliExpress | search summary | Beware of listings that mix it with the VL53L7CX as options. Supply 3.3V only. [AliExpress link given by kryakva](https://ali.click/yqdlq1u) |
| O3 | Amp (HD only) | MAX98357A I2S module | 1 | 10,780 | 10,780 | Devicemart DFR0954 (VAT included) | search summary | The DFR0954 may have different hole positions |
| O4 | Microphone (HD only) | ICS-43434 round module 14mm | 1 | 8,569 | 8,569 | AliExpress | search summary | The round module, not the bare chip |
| O5 | Speaker | 3525 cased type 4 ohm 3W | 1 | 615 | 615 | BoBo list | repository record | Check for 35x25mm |

### Later: rollers (not in the totals)

| No. | Item | Exact model | Qty (spare) | Unit price (KRW) | Subtotal (KRW) | Where to buy | Basis | Notes |
|---|---|---|---|---:|---:|---|---|---|
| L1 | Roller bearing | MR126ZZ 6x12x4 | 8 (+1) | unknown | unknown | AliExpress, Korean bearing shops | unknown | 2 for each of the 4 wheels. The fanhao375 version differs: 4 of 6x12x3 |
| L2 | Wheel axle bolt | M2.5x14 socket head | 4 (+2) | unknown | unknown | Korean bolt shops | unknown | Based on kryakva parts.md |
| L3 | Toe insert | M2x4 OD 3.0 | 2 | unknown | unknown | Use from the M4 set | unknown | Based on kryakva parts.md |
| L4 | Tire | Rubber O-ring JIS P22.4 (3.5mm thick, NBR) | 4 (+2) | unknown | unknown | Korean O-ring shops | unknown | Fits in the groove of the PLA+ wheel. Calculated outer diameter is 30.0mm, same as the source tire. Not checked on hardware |

## Sole foam (only if you use the EVA shoes)

The default sole is TPU. EVA foam is also used inside the beak and on the battery corners.

- The foam is about 40 x 54mm per foot. One 30 x 50cm sheet gives about 60 pieces, enough for 30 sets of both feet. Two sheets are plenty, including the pads inside the beak and some for practice.
- For tape we recommend the removable 3M 9425. With the strong side on the EVA and the removable side on the shoe, less residue stays on the shoe when you change the foam. 3M's data lists plastics and foam among its uses, but we found no test data for the EVA and PLA+ combination.
- If it slips while walking, switch to 3M 300LSE (9495LE). It is made for plastics that are hard to bond, so it is stronger but harder to remove. The shoe comes off, so you can also just print a new shoe.
- Avoid solvent-based contact cement. There are user reports that MEK badly dissolves PLA, and you cannot remove it either.
- Clean off residue with isopropyl alcohol, testing on a hidden spot first. Do not use acetone.

## Print material

- **PLA+**: the solid volume of the parts without rollers is about 218cm³, or about 270g even when filled completely. Set aside 350g to cover supports and failed prints. For the weight of the new shoe parts we used the volume of the source sole instead.
- **One exception for PETG**: `zero clamp` (about 2g), which presses on the main board, is a part the source specifies in ASA because of heat. Inside the closed head, PLA+ may soften from the heat of the board, so if you have PETG, print it in PETG from the start. If not, fit it in PLA+ and check it often.
- A 0.4mm nozzle and a textured PEI plate are fine. Both match the settings in the source print files.

## Tools

| Tool | Use |
|---|---|
| Temperature-controlled soldering iron, solder 0.8mm or thinner, flux | Replacing the UC-01 connectors, PCB, wires |
| M2 iron tip for inserts | Heat-set nuts. Pressing with a normal tip makes them tilt |
| Solder sucker or solder wick | Removing the original UC-01 connectors |
| Multimeter | Checking polarity, continuity and 5V. Without one, it is better not to start |
| 7.4V power supply with current limiting | Setting servo IDs and the first power-on |
| Hex drivers 1.5mm, 2.0mm | M2, M2.5 bolts |
| Flush cutters, wire stripper, tweezers, heat-shrink tubing | Wiring |
| microSD reader, USB-C data cable | Writing the image, connecting the UC-01 |
| Medium-strength threadlocker | Only for metal-to-metal screws. Keep it off the PLA |

## Battery cautions

- The NP-F550 is a 2-cell lithium-ion battery (8.4V when full). A large current flows if the contacts touch each other, so keep the battery out while wiring.
- Feed 7.4V only to the servos and the UBEC input. If you put it on the main board's 5V pin or USB-C, the board will be destroyed.
- Do not feed another 5V through USB-C while the board is powered by the UBEC.
- The first time, leave the servos disconnected, measure that the UBEC output is 5V, then connect the board.
- To charge, take the battery out and use its dedicated charger while someone is present. Discard any battery that is swollen or hot.
- The kryakva design we referred to has no fuses or power switch. That is why we added P4, P5 and P8. The reasons for the ratings and the connection order are in [wiring.md section 1](wiring.md), and this has not been tested on hardware yet.
- It is better to buy the battery in Korea. Explanations of the KC certification exemption for batteries bought directly from overseas conflict, and air shipping is sometimes refused.

## Order of purchase

1. Main board. It goes out of stock most often, so secure one first.
2. One servo and the UC-01. Check communication and dimensions, then buy the rest. If you need the bundle price, buy 15 from the start.
3. Bearings, bolts and inserts. You need them first to set the print tolerances.
4. The remaining electronics and PCBs.
5. Buy the camera, distance sensor and sound parts after the robot walks.

Orders of $150 or less are exempt from customs duty and VAT. Sources conflict on whether several orders arriving on the same day are taxed together, so check with the Korea Customs Service.

## Sources

Quantities and wiring: [kryakva](https://github.com/axsystemshq/kryakva), [microduck-replica](https://github.com/fanhao375/microduck-replica), [MicroDuck-BoBoRedesign](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign). HD-1910 specs come from the Feetech specification (2026-09-07) included in kryakva.

Prices: [ROBOTIS XL330](https://www.robotis.com/shop/item.php?it_id=902-0163-000), [ROBOTIS OpenRB-150](https://www.robotis.com/shop/item.php?it_id=902-0183-000), [HD-1910 15-piece bundle](https://www.aliexpress.us/item/3256813306677349.html), [ALLNET ZERO 3W](https://shop.allnetchina.cn/products/copy-of-radxa-zero-3w), [UC-01](https://fashionstar.com.hk/store/product/robot-accessories-ttl-usb-converter-uc-01/), [Hobbywing UBEC](https://www.hobbywingdirect.com/collections/vendors/products/ubec-3a-2-6s-lipo-input), [SparkFun LSM6DSV16X](https://www.sparkfun.com/sparkfun-6dof-imu-breakout-lsm6dsv16x-qwiic.html), [K&F NP-F550](https://www.kentfaith.kr/KF28.0046_kf-concept-2%ED%8C%A9-np-f550-%EB%B0%B0%ED%84%B0%EB%A6%AC-%EB%B0%8F-%EC%B6%A9%EC%A0%84%EA%B8%B0-%EC%84%B8%ED%8A%B8%EB%8A%94-sony-np-f550-f570-f750-f), [Danawa charger](https://prod.danawa.com/info/?pcode=20755955), [Devicemart amp](https://www.devicemart.co.kr/goods/view?no=14624344), [EVA foam](https://itempage3.auction.co.kr/DetailView.aspx?ItemNo=A564543663), [exchange rates](https://view.asiae.co.kr/article/2026122315334885756).

Adhesives: [3M 9425](https://www.3m.com/3M/en_US/p/dc/v000176289/), [3M 9495LE](https://www.3m.com/3M/en_US/p/dc/v000176395/), [PLA gluing discussion](https://forum.bambulab.com/t/there-aint-no-glue-for-pla/77339).
