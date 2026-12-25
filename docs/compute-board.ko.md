[English](compute-board.md) | **한국어**

# 메인보드 선택

확인일은 2026-12-23이다. 가격은 모두 검색 결과에 나온 값이고 결제 화면은 확인하지 못했다.

## 결론

**Radxa ZERO 3W, RAM 2GB, eMMC 없음, 40핀 헤더가 납땜된 것**을 산다.

- Pollen의 공식 설치 문서가 지정한 보드이고, HD-1910으로 실제로 걷는 복제품 두 곳(kryakva, microduck-replica)도 이 보드를 쓴다.
- 판매처의 "2GB with GPIO" 옵션을 고른다. 부품번호 표기는 판매처마다 달라 정확한 문자열을 확인하지 못했으니 위 네 조건으로 고른다.
- 1GB도 된다. 원본이 1GB이고, microduck-replica의 실측에서 카메라 없이 175MB를 썼다. 2GB가 품절이면 1GB를 사도 된다.
- "Radxa Zero 4W"라는 제품은 검색에서 나오지 않았다. ZERO 3W를 말한 것으로 보고 정리했다.

## 비교

| | Raspberry Pi Zero 2 W | **Radxa ZERO 3W** | Orange Pi Zero 3W | Radxa Cubie A7Z |
|---|---|---|---|---|
| 칩 | Cortex-A53 4코어 | RK3566, A55 4코어 | Allwinner A733, A76 2 + A55 6 | Allwinner A733 |
| RAM | 512MB | 1~8GB | 1~16GB | 1~16GB |
| NPU | 없음 | 있음 | 3 TOPS | 3 TOPS |
| Pollen 공식 설치 | 안 됨 | **됨** | 안 됨 | 안 됨 |
| 쓸 수 있는 이미지 | AI-FanGe판 (Python, XL330 + OpenRB-150) | Armbian + Pollen/kryakva, microduck-replica 이미지 | BoBoMaker 이미지, microduck-replica R2 시험판 | A7Z RC1 시험판 |
| 걷기 확인 수준 | 저자의 실물 과정 공개 | 여러 곳에서 실물 확인 | BoBoMaker는 이 보드용으로 배포. R2는 실물 확인 안 됨 | 저자 확인. microduck-replica의 최종 검증 전 |
| 카메라 | CSI | CSI. IMX219 확인 | CSI. R2에서는 미확인 | IMX219 시험판 |
| 서보 통신 | USB로 OpenRB-150 | 40핀 UART2 (/dev/ttyS2) | UART0, 별도 적용 | /dev/ttyS2 |
| 검색 가격 | 27,500원, 품절 | $45.79~74.98, 대부분 품절 | $25부터 | $46.99~63.35 |

RAM 512MB와 칩 정보처럼 Raspberry Pi Zero 2 W 행의 일부는 널리 알려진 사양을 적은 것이다.

보드 크기와 핀 배열이 비슷해도 이미지는 서로 바꿔 쓸 수 없다. 특히 "Zero 3W"라는 이름은 Radxa와 Orange Pi가 함께 쓰므로 제조사를 꼭 확인한다.

## Pollen robotd가 요구하는 것

- 64비트 ARM 리눅스. 공식 문서는 Radxa Zero 3용 **Armbian 26.2.1 Minimal**을 지정한다. kryakva는 26.8.1(커널 6.1.115 vendor)을 쓴다.
- 1Mbps 반이중 서보 버스를 연결할 UART.
- ONNX Runtime. 걷기 모델은 CPU로 돌아가므로 NPU는 걷는 데 필요 없다.
- 원본은 Dynamixel XL330 전용이다. HD-1910을 쓰려면 Feetech 패치가 들어간 kryakva 또는 microduck-replica 버전을 써야 한다.

Raspberry Pi Zero 2 W는 Pollen 소프트웨어를 쓰지 않을 때만 후보가 된다. 그 경로는 XL330과 OpenRB-150을 쓰고, 최신 코드가 예전 걷기 모델을 거부해 모델을 다시 학습해야 할 수 있다.

## 살 때와 켤 때의 함정

1. **ZERO 3E는 Wi-Fi가 없다.** 3W인지 확인한다.
2. **V1.12 보드의 부팅 문제.** 2024년 11월 이후의 V1.12는 순정 Armbian 26.2.1과 26.8.1에서 멈춘 사례가 있다. Radxa의 부트로더로 바꿔 해결했고, V1.12J는 장치 트리까지 바꿔야 했다. kryakva 저자는 순정 26.8.1로 성공했으므로 보드마다 다르다. microduck-replica의 `tools/radxa/`에 카드 제작 스크립트가 있다.
3. **공유기 설정.** V1.12의 Wi-Fi 칩은 WPA3 혼합 모드에 접속하지 못한 사례가 있다. WPA2로 바꾸면 된다.
4. **eMMC 포함형은 살 필요가 없다.** 32GB microSD로 충분하다. 실측 사용량은 3.3GB였다.
5. **헤더 없는 제품**을 사면 40핀을 직접 납땜해야 한다.
6. **전원.** 보드에는 UBEC나 HAT이 만든 5V만 넣는다. 5V 핀과 USB-C 전원을 동시에 연결하지 않는다.

## 품절일 때

1. ZERO 3W 1GB(헤더 포함). ALLNET 검색 결과에 $48.99로 나왔고 품절 표시는 없었다.
2. ZERO 3W 2GB에 16GB eMMC가 달린 것. 더 비싸지만 쓸 수 있다.
3. Orange Pi Zero 3W와 BoBoMaker 이미지. 이때는 HAT과 IMU도 BoBoMaker 구성으로 사야 하며 이 저장소의 배선과 다르다.

## 출처

- Pollen 설치 문서: [install-dev.md](https://github.com/pollen-robotics/microduck/blob/main/docs/robot/install-dev.md)
- kryakva: [zero_setup.md](https://github.com/axsystemshq/kryakva/blob/main/software/zero_setup.md)
- microduck-replica: [보드별 이미지](https://github.com/fanhao375/microduck-replica), 踩坑记录.md(V1.12 문제), docs/电控采购清单.md(메모리 실측)
- [BoBoMaker](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign), [new_microduck](https://github.com/exploreli/new_microduck)
- 가격: [ALLNET](https://shop.allnetchina.cn/products/copy-of-radxa-zero-3w), [Amazon 가격 추적](https://camelcamelcamel.com/product/B0CZD16K7Q), [디바이스마트 Zero 2 W](https://www.devicemart.co.kr/goods/view?no=14253319), [Cubie A7Z](https://ameridroid.com/products/radxa-cubie-a7z), [Orange Pi Zero 3W](https://www.androidpimp.com/embedded/orange-pi-zero-3w-review/)
