**English** | [한국어](compute-board.ko.md)

# Choosing the main board

Checked on 2026-12-23. All prices are values shown in search results. We did not confirm any checkout page.

## Conclusion

Buy the **Radxa ZERO 3W, RAM 2GB, no eMMC, with the 40-pin header soldered on**.

- It is the board named in Pollen's official install document, and two clones that actually walk with the HD-1910 (kryakva, microduck-replica) also use it.
- Pick the seller's "2GB with GPIO" option. Part numbers are written differently by each seller and we could not confirm the exact string, so choose by the four conditions above.
- 1GB also works. The source has 1GB, and microduck-replica measured 175MB in use without a camera. If 2GB is out of stock, you can buy 1GB.
- Our search found no product called "Radxa Zero 4W". We assumed it meant the ZERO 3W and wrote this on that basis.

## Comparison

| | Raspberry Pi Zero 2 W | **Radxa ZERO 3W** | Orange Pi Zero 3W | Radxa Cubie A7Z |
|---|---|---|---|---|
| Chip | Cortex-A53, 4 cores | RK3566, A55, 4 cores | Allwinner A733, A76 2 + A55 6 | Allwinner A733 |
| RAM | 512MB | 1 to 8GB | 1 to 16GB | 1 to 16GB |
| NPU | No | Yes | 3 TOPS | 3 TOPS |
| Pollen official install | No | **Yes** | No | No |
| Available images | AI-FanGe version (Python, XL330 + OpenRB-150) | Armbian + Pollen/kryakva, microduck-replica image | BoBoMaker image, microduck-replica R2 test build | A7Z RC1 test build |
| How far walking is confirmed | Author published the process on real hardware | Confirmed on real hardware in several places | BoBoMaker releases for this board. R2 not confirmed on real hardware | Confirmed by the author. Before final verification by microduck-replica |
| Camera | CSI | CSI. IMX219 confirmed | CSI. Not confirmed on R2 | IMX219 test build |
| Servo communication | OpenRB-150 over USB | 40-pin UART2 (/dev/ttyS2) | UART0, applied separately | /dev/ttyS2 |
| Search price | 27,500 KRW, out of stock | $45.79 to 74.98, mostly out of stock | From $25 | $46.99 to 63.35 |

Some entries in the Raspberry Pi Zero 2 W row, such as 512MB RAM and the chip details, are widely known specs.

Even when board size and pin layout are similar, images are not interchangeable. In particular, both Radxa and Orange Pi use the name "Zero 3W", so always check the manufacturer.

## What Pollen robotd requires

- 64-bit ARM Linux. The official document specifies **Armbian 26.2.1 Minimal** for the Radxa Zero 3. kryakva uses 26.8.1 (kernel 6.1.115 vendor).
- A UART to connect the 1Mbps half-duplex servo bus.
- ONNX Runtime. The walking model runs on the CPU, so the NPU is not needed to walk.
- The source supports only the Dynamixel XL330. To use the HD-1910, you must use the kryakva or microduck-replica version, which includes the Feetech patch.

The Raspberry Pi Zero 2 W is a candidate only if you do not use Pollen's software. That route uses the XL330 and OpenRB-150, and you may have to retrain the model because the latest code rejects the older walking model.

## Pitfalls when buying and booting

1. **The ZERO 3E has no Wi-Fi.** Check that it is the 3W.
2. **Boot problem on V1.12 boards.** There are cases where V1.12, from November 2024 onward, hangs on stock Armbian 26.2.1 and 26.8.1. Switching to Radxa's bootloader fixed it, and V1.12J also needed a different device tree. The kryakva author succeeded with stock 26.8.1, so it varies from board to board. `tools/radxa/` in microduck-replica has a script for making the card.
3. **Router settings.** There are cases where the Wi-Fi chip on V1.12 could not connect in WPA3 mixed mode. Changing to WPA2 fixes it.
4. **There is no need to buy a version with eMMC.** A 32GB microSD is enough. Measured use was 3.3GB.
5. If you buy a **version without the header**, you have to solder the 40 pins yourself.
6. **Power.** Feed the board only the 5V made by the UBEC or HAT. Do not connect the 5V pin and USB-C power at the same time.

## If it is out of stock

1. ZERO 3W 1GB (with header). It appeared in the ALLNET search results at $48.99 with no out-of-stock mark.
2. ZERO 3W 2GB with 16GB eMMC. It costs more but works.
3. Orange Pi Zero 3W with the BoBoMaker image. In this case you must also buy the HAT and IMU for the BoBoMaker build, and the wiring differs from this repository.

## Sources

- Pollen install document: [install-dev.md](https://github.com/pollen-robotics/microduck/blob/main/docs/robot/install-dev.md)
- kryakva: [zero_setup.md](https://github.com/axsystemshq/kryakva/blob/main/software/zero_setup.md)
- microduck-replica: [images by board](https://github.com/fanhao375/microduck-replica), `踩坑记录.md` (V1.12 problem), `docs/电控采购清单.md` (memory measurement)
- [BoBoMaker](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign), [new_microduck](https://github.com/exploreli/new_microduck)
- Prices: [ALLNET](https://shop.allnetchina.cn/products/copy-of-radxa-zero-3w), [Amazon price tracker](https://camelcamelcamel.com/product/B0CZD16K7Q), [Devicemart Zero 2 W](https://www.devicemart.co.kr/goods/view?no=14253319), [Cubie A7Z](https://ameridroid.com/products/radxa-cubie-a7z), [Orange Pi Zero 3W](https://www.androidpimp.com/embedded/orange-pi-zero-3w-review/)
