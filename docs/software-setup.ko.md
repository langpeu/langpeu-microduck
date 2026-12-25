[English](software-setup.md) | **한국어**

# 소프트웨어 설치: 빈 SD 카드에서 걷기까지

대상: **Radxa Zero 3W + HD-1910 15개**, [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) 커밋 `a355eb63`의 소프트웨어

명령은 kryakva의 `software/zero_setup.md`에서 옮겼고, 다른 파일에서 가져온 것은 그 자리에 적었습니다. **우리는 이 절차를 실제 보드에서 실행해 보지 않았습니다.** 여기서 확인한 것은 [맨 아래](#확인한-것과-확인하지-못한-것)에 있습니다.

처음부터 학습하거나 빌드할 필요는 없습니다. 빌드된 제어 프로그램과 학습된 정책 3개(걷기, 일어서기, 넘어짐 보호)가 원본에 들어 있습니다.

> **밑창 모양이 원본과 조금 다릅니다.** 이 정책들은 kryakva의 TPU 밑창 모델로 학습했습니다. 우리 밑창도 TPU지만 Pollen처럼 더 둥근 모양입니다. 시뮬레이션에서는 걷기와 일어서기가 모두 성공했고, 실물로는 시험하지 않았습니다.

## 0. PC 준비

```bash
git clone https://github.com/langpeu/langpeu-microduck
cd langpeu-microduck
scripts/fetch_upstream.sh          # kryakva를 upstream/ 에 받음
cd upstream/axsystemshq_kryakva    # 아래의 scp 는 모두 이 폴더에서 실행
```

Windows에서는 Git Bash나 WSL을 쓰세요. Git이 줄바꿈을 CRLF로 바꾸면 파일이 깨질 수 있으므로 받기 전에 `git config --global core.autocrlf false`를 설정합니다(근거: fanhao375 `踩坑记录.md`).

## 1. 서보 ID와 영점 (조립 전, PC에서)

**조립 전에** 끝냅니다. 조립한 뒤에는 서보를 하나씩 연결하기 어렵습니다.

준비물: UC-01(USB-C로 PC에 연결), UC-01 나사 단자에 7.4 V, 출력한 영점 지그(원본 `cad/calibration_plate.step`)

```bash
cd software/servo_console
pip install -r requirements.txt
```

공장 출하 서보는 모두 ID 1입니다. **한 번에 하나만** 연결하고, 갈아 끼울 때마다 전원을 끕니다. ID 표는 [wiring.md 4절](wiring.ko.md#4-서보-id와-체인)에 있습니다.

```
python new_servo.py check       # servo found, factory registers OK
python new_servo.py setid N     # N is the ID from the table
python new_servo.py center N    # shaft to the middle (2048), torque off
python new_servo.py save N      # save the zero
```

기본 포트는 `COM3`입니다. 다르면 `--port COM5`나 `--port /dev/ttyUSB0`을 붙입니다. 출처는 kryakva `hardware/servo_setup.md`입니다.

- `check`는 혼을 60°씩 여섯 번 돌립니다. **손과 지그를 치우고** 실행하세요.
- `center`와 `save` 사이에 혼을 지그에 맞춥니다.
- `save`가 끝나면 서보에 ID와 관절 이름을 적습니다.
- 전원을 껐다 켜고 `check`를 다시 실행해 ID와 위치 2048 근처가 유지되는지 봅니다.

**30번(목) 서보의 뒤쪽 각도 제한은 30°로 저장합니다**(원본은 52°, 1°는 약 11.4칸, 주소 9와 11). 52°까지 젖히면 목이 우리가 더한 전원 스위치를 누릅니다. 시뮬레이션에서는 30°로도 걷기 14번과 일어서기 32번이 모두 성공했습니다. 어느 쪽이 뒤인지 움직여서 확인하고, 저장한 값을 다시 읽어 보세요. 다른 관절의 제한과 온도 제한은 [모델의 Build it 탭](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT) 1단계에 있습니다.

## 2. SD 카드 굽기

**먼저 보드 버전을 확인하세요.** 버전에 따라 이미지가 부팅되지 않을 수 있습니다.

| 보드 | 할 일 |
|---|---|
| V1.12보다 이전 | 아래 "기본 절차" |
| **V1.12** (2024년 11월 이후 출하, Wi-Fi 칩 AIC8800) | 기본 절차를 먼저 시도하고, 부팅되지 않으면 [V1.12 절차](#v112에서-부팅되지-않으면) |
| **V1.12J** (2026년 9월 무렵, AIC8800DS2) | V1.12 절차에 더해 장치 트리도 교체 |

버전은 판매자에게 묻고, 받은 뒤 기판 인쇄를 봅니다. 출하 시기와 칩은 fanhao375 `踩坑记录.md`와 `tools/radxa/镜像使用说明.md`의 설명입니다. 두 원본의 기록이 엇갈립니다. kryakva의 작성자는 26.8.1로 부팅했다고 적었지만 자신의 보드 버전은 밝히지 않았고, fanhao375는 V1.12에서 26.2.1과 26.8.1이 모두 멈췄다고 적었습니다.

### 기본 절차

1. `Armbian_26.8.1_Radxa-zero3_trixie_vendor_6.1.115_minimal.img.xz`를 `dl.armbian.com/radxa-zero3/Trixie_vendor_minimal`에서 받습니다.
2. 옆에 있는 `.sha` 파일과 대조합니다.
3. Armbian Imager로 32 GB 이상 microSD에 굽습니다. 프로필에 **Wi-Fi(5 GHz)**와 **사용자 `duck`**을 설정합니다. 이후 명령은 사용자 이름이 `duck`이라고 가정합니다.
4. 카드를 꽂고 켠 뒤 공유기 목록에서 주소를 찾아 접속합니다.

```bash
ssh duck@<Zero 주소>
```

커널 버전이 중요합니다. 게임패드 모듈과 카메라 설정이 `6.1.115` 벤더 커널용입니다. `apt upgrade`로 커널을 바꾸지 마세요.

### V1.12에서 부팅되지 않으면

증상은 전원을 넣고 몇 분이 지나도 공유기 목록에 나타나지 않는 것입니다. LED가 두 번씩 깜박이는 것은 정상 동작일 수도 있어 LED만으로는 판단하지 않습니다.

**1) 보드 고장인지 확인.** 같은 카드에 Radxa 공식 이미지를 구워 켜 봅니다. 공식 이미지도 안 되면 카드와 전원, 보드를 의심합니다. 공식 이미지만 되면 아래로 갑니다.

**2) Radxa 부트로더를 넣은 카드 만들기.** fanhao375의 `tools/radxa/build-armbian-card.sh`가 Armbian 이미지에 Radxa 부트로더를 넣고 Wi-Fi 설정까지 합니다. 이 스크립트는 **Armbian 26.2.1** `trixie_vendor_6.1.115_minimal`용입니다. 옛 이미지 위치는 같은 폴더의 `README.md`에 있습니다. 리눅스나 WSL에서 실행합니다.

```bash
scripts/fetch_upstream.sh --all        # 저장소 루트에서
cd upstream/fanhao375_microduck-replica/tools/radxa
# card.conf 에 Wi-Fi 이름과 비밀번호를 적고, 사용자 비밀번호를 기본값(duck1234)에서 바꾼 뒤:
sudo bash build-armbian-card.sh <Armbian_26.2.1_...minimal.img.xz> card.conf
```

`sudo`로 실행하기 전에 스크립트를 읽어 보세요. 결과로 나온 `.img`를 microSD에 굽습니다. 처음에는 `root` / `1234`로 로그인하고, 안내를 마치면 `duck` 사용자가 만들어집니다.

**3) V1.12J는 장치 트리도 교체.** 부트로더만으로는 부족했다고 합니다. 같은 폴더의 `镜像使用说明.md` 6절에 Radxa 공식 이미지(B1)에서 부트로더와 장치 트리를 옮기는 명령이 있습니다. `dd`를 쓰므로 **디스크 이름을 두 번 확인**하세요. 원문도 사용자 제보일 뿐 직접 검증하지 않았다고 적고 있습니다.

**4) 오버레이를 다른 파일에 적기.** Radxa 부트로더는 `/boot/armbianEnv.txt`를 **읽지 않습니다.** 3절의 `setup_zero.sh`는 그 파일만 고치므로 오류 없이 끝나도 센서와 카메라 포트가 켜지지 않습니다. `setup_zero.sh`를 실행한 뒤, `/boot/extlinux/extlinux.conf`의 `fdtoverlays` 줄을 한 줄로 이렇게 바꿉니다.

```
  fdtoverlays /boot/dtb/rockchip/overlay/rk3568-uart2-m0.dtbo /boot/dtb/rockchip/overlay/rk3568-i2c3-m0.dtbo /boot/dtb/rockchip/overlay/rk3568-radxa-zero3-rpi-camera-v2.dtbo /boot/overlay-user/duck-bench.dtbo
```

이 줄은 `setup_zero.sh`가 켜는 항목과 fanhao375 스크립트의 경로 형식을 합쳐 **우리가 만든 것이고 시험하지 않았습니다.** 재부팅 전에 `ls`로 네 파일이 모두 있는지 확인하고, 원래 파일을 복사해 두세요. 없는 파일을 적으면 부팅이 안 될 수 있습니다. 되돌리려면 카드를 PC에 꽂아 복사본으로 바꿉니다.

**5) Wi-Fi.** WPA2/WPA3 혼합 공유기에 연결되지 않으면 WPA2 전용으로 바꿔 봅니다(`踩坑记录.md` "AIC8800 不支持 GCMP-256").

## 3. 포트와 오버레이

PC에서 복사합니다.

```bash
scp -r software/zero duck@<Zero 주소>:/home/duck/zero
```

보드에서 실행합니다.

```bash
chmod +x /home/duck/zero/*.sh /home/duck/zero/*/*.sh
cd /home/duck/zero
./setup_zero.sh
sudo reboot
```

V1.12용으로 만든 카드라면 재부팅 전에 위 4)를 먼저 합니다.

⚠️ **재부팅 후 5분 안에** 다시 접속해 아래 명령을 실행해야 합니다. 그러지 않으면 보드가 이전 설정으로 되돌리고 다시 부팅합니다. Wi-Fi가 끊겼을 때를 위한 안전장치입니다.

```bash
sudo systemctl disable --now bench-rollback
```

## 4. 장치 점검

`robotd`를 시작하기 전에 확인합니다.

| 명령 | 보여야 하는 것 |
|---|---|
| `uname -r` | `6.1.115`로 시작 |
| `ls /dev/ttyS2` | 서보 버스 포트 |
| `i2cdetect -y 3` | IMU `6a` |
| `i2cdetect -y 5` | ToF `29` |
| `aplay -l` | `duck-i2s3` |
| `ls /dev/video0` | 카메라 (있다고 영상이 나온다는 뜻은 아님) |
| `cat /sys/class/thermal/thermal_zone0/temp` | 85000 미만 |

여러 장치가 한꺼번에 안 보이면 배선보다 오버레이를 먼저 의심합니다. `/dev/ttyS2`가 있는데 서보가 응답하지 않으면 다른 프로그램이 포트를 쓰는지 봅니다.

```bash
fuser -v /dev/ttyS2      # robotd 시작 전에는 아무것도 나오지 않아야 함
```

## 5. 제어 프로그램 설치

PC에서 복사합니다.

```bash
scp -r software/robotd duck@<Zero 주소>:/home/duck/duck-bench
```

보드에서 설치합니다. 이 스크립트는 설치만 하고 로봇 서비스를 시작하지 않습니다.

```bash
chmod +x /home/duck/duck-bench/bin/* /home/duck/duck-bench/standalone/*.sh
sudo /home/duck/duck-bench/standalone/install.sh
```

설정 파일은 `/home/duck/duck-bench/robotd.toml`입니다. 관절 방향, 게인(P 5, D 0), IMU 방향이 이 하드웨어에 맞춰져 있습니다. **배선과 조립을 원본대로 했다면 바꾸지 마세요.** 특히 게인을 올리면 정책이 학습된 조건에서 벗어나고 전류가 급증합니다.

**시작하기 전에** [다리, 목, 부리의 힘을 낮춘 robotd](../software/robotd-head-limit/README.ko.md)로 바꿉니다. 원래 것은 모든 서보에 최대 힘을 씁니다.

로봇을 **눕혀 두고** 손으로 시작해 봅니다. 시작하면 서보 15개의 토크가 풀립니다.

```bash
sudo systemctl start robotd
/home/duck/duck-bench/bin/robotctl --robot-socket /run/duck/robot.sock health --json
journalctl -u robotd -f
```

가변 전원으로 시험할 때 전압이 내려가면 저전압 보호가 보드를 끕니다. `robotd.toml`의 `[safety]`에 이를 끄는 주석 처리된 항목이 있지만 **배터리를 쓸 때는 절대 끄지 마세요.**

## 6. 관절 방향과 발 확인

서보 콘솔은 `robotd`와 동시에 쓸 수 없습니다. 출처는 kryakva `software/servo_console/README.md`입니다. PC에서 복사합니다.

```bash
scp -r software/servo_console duck@<Zero 주소>:/home/duck/servo_console
```

로봇을 눕히고 보드에서 실행합니다.

```bash
sudo apt-get install -y python3-starlette python3-uvicorn python3-websockets python3-serial
sudo systemctl stop padd robotd
cp -r /home/duck/servo_console /tmp/ && cd /tmp/servo_console
python3 server.py --port /dev/ttyS2
```

1. 브라우저에서 `http://<Zero 주소>:8080`을 엽니다. `online 15/15`인지 봅니다.
2. **"Sliders = current positions"를 먼저 누른 뒤** 토크를 켭니다. 순서를 바꾸면 서보가 이전 목표로 튑니다.
3. 관절마다 슬라이더를 +10° 움직여 실물과 화면이 같은 방향인지 봅니다.
4. **밑창을 끼운 발을 단 상태에서** 로봇을 눕힌 채 "All to zero (2048)"로 다리를 펴고, [roadmap.md의 발 점검](roadmap.ko.md#발-점검)을 합니다. 폼을 나중에 붙이면 발 높이가 바뀌어 점검을 다시 해야 합니다.
5. Ctrl+C로 끄고 `sudo systemctl start robotd`를 실행합니다.

원본 문서에는 이 콘솔의 로그인 기능이 나오지 않습니다. 같은 네트워크의 다른 사람이 서보를 움직일 수 있다고 보고, 집 안 네트워크에서만 쓰고 끝나면 끄세요.

## 7. 게임패드

DualSense 기준입니다. 다른 컨트롤러를 쓰기 전에 [게임패드 고르기](gamepad.ko.md)를 보세요. 이 커널에는 드라이버가 없어 모듈을 설치합니다.

```bash
cd /home/duck/zero
sudo cp -r hid-playstation-dkms /usr/src/hid-playstation-6.1.115-rk
sudo dkms install hid-playstation/6.1.115-rk
```

`/etc/bluetooth/input.conf`에 `UserspaceHID=false`를 설정하고 **보드를 재부팅**합니다. bluetooth 서비스만 재시작하면 어댑터가 멈춥니다.

1. 뒷면 구멍을 핀으로 5초 눌러 초기화합니다.
2. Create + PS를 파란빛이 빠르게 깜박일 때까지 누릅니다.
3. `bluetoothctl --timeout 30 scan on`에서 `DualSense Wireless Controller`의 MAC을 찾습니다.
4. `cd /home/duck/zero && sudo ./pair_ds.sh <MAC>`

| 버튼 | 동작 |
|---|---|
| **PS** | **정지: 모든 서보의 토크를 풂** (서 있으면 넘어짐) |
| Options | 일어서서 제자리걸음. 누워 있으면 보호 동작 후 일어섬 |
| 왼쪽 스틱 | 전후, 좌우 이동 |
| 오른쪽 스틱 좌우 | 회전 |
| Create 4초 | 토크를 풀고 보드 종료 |

게임패드 연결이 끊기면 약 2초 뒤 토크가 풀립니다. PS가 듣지 않으면 [배터리를 뺍니다](wiring.ko.md#추가할-부품).

## 8. 첫 기립과 보행

[roadmap.md](roadmap.ko.md)의 6단계와 7단계 기준을 따르세요. 줄로 받친 상태에서 시작합니다. **켤 때마다 양쪽 발이 끝까지 끼워졌고 손으로 흔들리지 않는지** 먼저 봅니다.

```bash
sudo systemctl start robotd padd
```

1. 바닥에 눕히고 줄을 느슨하게 겁니다. 게임패드를 켭니다.
2. Options를 누릅니다. 언제든 PS로 멈춥니다.
3. 서면 줄을 늦춥니다. **몸통을 손으로 붙잡고 걷기를 판단하지 마세요.** fanhao375가 쓴 걷기 정책은 몸통을 잡으면 발을 떼지 않았습니다. 손은 2~3 cm 떨어뜨려 두고 넘어질 때만 받칩니다.
4. 왼쪽 스틱을 아주 조금 앞으로 밉니다.

여러 번 안정적으로 되면 부팅 때 자동 시작하게 합니다.

```bash
sudo systemctl enable robotd padd
```

## 9. 선택 항목

| 항목 | 명령 | 시기 |
|---|---|---|
| 동작 기록 | `sudo /home/duck/zero/tick_journal/install.sh` | 첫 기립 전에 설치 권장. 넘어진 원인을 찾을 때 필요 |
| 상태 웹페이지 (8082) | kryakva `software/duck_page/README.md` | `robotd`가 돈 뒤 |
| 카메라 색과 노출 | `sudo /home/duck/zero/camera/setup_camera.sh` | 걷기 이후 |
| ToF 보정 | 밝고 평평한 벽 앞 600 mm에 두고 `cd /home/duck/zero && TOF_CAL="80 600" ./tof_check 5 20` | 조립 완료 후 한 번 |

카메라와 ToF를 켜면 보드가 뜨거워집니다. 걷기가 안정된 뒤에 켜세요.

## 10. 나중에: 롤러 모드

바퀴를 다는 것만으로는 탈 수 없습니다. **걷기 정책과 별도로 롤러용 정책이 필요하고, 이 하드웨어에 맞는 것이 현재 공개되어 있지 않습니다.** 걷기가 안정된 뒤 [roadmap.md 9단계](roadmap.ko.md#9-롤러스케이트-선택-마지막)로 진행하세요.

### 전환 방법

`robotd`에 롤러 모드가 이미 있습니다. `robotd.toml`의 `[policy]`에서 `mode = "walk"`를 `mode = "roller"`로 바꾸고 `robotd`를 재시작합니다(Pollen `deploy/robotd.toml` 182~200행). 실행 중에 바꾸는 `robot.setMode`도 있습니다(Pollen `docs/robot/cheatsheet.md` 899~914행). kryakva가 고친 `robotd`는 롤러에서 멈출 때 `brake` 동작을 자동으로 쓰고, 넘어지면 보호 동작과 롤러용 일어서기로 이어집니다(`software/robotd/src/patches/microduck/0014-…P19….patch`).

**정책 없이 `mode`만 바꾸지 마세요.** kryakva의 `robotd.toml`은 정책 파일을 직접 지정하므로, 그대로 모드만 바꾸면 바퀴 위에서 걷기 정책이 선택될 수 있습니다. 롤러용 파일로 함께 바꿔야 합니다.

### 지금 있는 정책

| 정책 | 대상 | 이 로봇에 쓸 수 있나 |
|---|---|---|
| Pollen `roller.onnx`, `roller_crouch.onnx`, `roller_stand_up.onnx` | **XL330** | **아니요.** 서보, 게인, 몸체가 다릅니다. 파일은 저장소가 아니라 별도 정책 묶음으로 배포됩니다(`docs/design/policy-channel-design.md` 722~724행, `scripts/seed-policies.sh`) |
| kryakva 롤러 주행, 제동, 일어서기 | HD-1910, 이 몸체 | 맞는 것이지만 **공개되지 않았습니다.** 패치의 시험 코드에 `rollers_hd1910_p5_v1_iter1998_home5.onnx` 등 이름만 나오고 저장소에는 파일이 없습니다 |
| kissqy `roller/swizzle`, `crouch`, `spin`, `standup` | HD-1910, **다른 몸체** | 확인되지 않았습니다. 몸체, 바퀴, 실행 프로그램이 다릅니다. 가중치는 kissqy 펌웨어 묶음으로 배포되고 저장소에는 정보 파일만 있습니다. 개인 비상업 라이선스입니다. 이를 이미지에 넣은 fanhao375는 실물로 시험하지 않았다고 적었습니다 |

출처: kissqy `microduck-hd1910/docs/MODEL-PROVENANCE.md`(커밋 `650d7025`), fanhao375 `software/image/overlay/usr/share/doc/microduck/模型说明.txt`

### 구하는 길

1. **kryakva 작성자에게 묻기.** 저장소 README에 Discord 링크가 있습니다. 같은 몸체로 학습한 정책이 이미 있으므로 가장 빠릅니다. 단, 우리 바퀴가 원본과 다르면(TPU를 쓰지 않음) 그것도 확인된 조합은 아닙니다.
2. **직접 학습.** kryakva에 롤러 모델과 학습 설정이 있습니다. 다만 README의 학습 표에는 걷기, 일어서기, 넘어짐 보호만 있어 **롤러의 정확한 학습 명령은 공개되지 않았습니다.** 아래는 패치에서 찾은 재료입니다.

| 필요한 정책 | 작업 이름 | 설정 |
|---|---|---|
| 주행 | `Mjlab-Velocity-Flat-MicroDuck-Rollers` | `MICRODUCK_ROLLER_RECIPE=aswizzle` |
| 제동 | `Mjlab-Velocity-Flat-MicroDuck-Rollers` | `MICRODUCK_ROLLER_RECIPE=brake` |
| 롤러 일어서기 | `Mjlab-RollerStandUpHD-Flat-MicroDuck` | 전체 충돌 모델 |
| 넘어짐 보호 | 새로 학습하지 않아도 될 수 있음 | 0014 패치의 롤러 시험 코드는 우리가 가진 `fallsafe_hd1910_p5_v1_iter1999_home5.onnx`를 그대로 씁니다 |

작업 이름은 Pollen `src/mjlab_microduck/tasks/__init__.py`와 kryakva `training/patches/microduck_rl_hd1910.patch`, 롤러 모델은 kryakva `training/model/rollers/`에 있습니다. 이 모델은 지름 30 mm 타이어와 마찰계수 1.0을 가정합니다. **우리 바퀴의 지름, 무게, 마찰을 재서 모델에 반영한 뒤** 학습해야 합니다. 공통 환경 변수와 `patch_mujoco_warp.py` 실행은 kryakva `training/patches/README.md`를 따릅니다. 이 스크립트 없이는 학습이 시작되지 않습니다.

## 확인한 것과 확인하지 못한 것

PC 환경에서 확인한 것:

- `scripts/fetch_upstream.sh`로 저장소를 지정 커밋으로 받음
- `scripts/check_policies.py` 통과: 정책 3개가 onnxruntime에서 열리고 입력 61, 출력 14. 걷기 정책은 원본 기록 500틱의 출력과 목표각을 재현함
- 우리 저장소의 정책과 원본 `robotd` 묶음 안의 정책이 같은 파일임
- 파이썬 파일과 보드용 셸 스크립트의 구문 (실행은 하지 않음). `software/robotd/src/`의 빌드 스크립트와 패치는 CRLF 줄바꿈이고, `build_microduck.sh`는 이 때문에 구문 검사에 실패합니다. 직접 빌드할 때만 쓰는 파일입니다
- kryakva의 롤러 모델이 MuJoCo에서 열리고 구동 관절 14개와 자유 바퀴 4개를 가짐

확인하지 못한 것:

- 실제 보드, 서보, 센서가 필요한 모든 단계
- 서보 콘솔과 `new_servo.py`의 실행 (구문만 확인)
- 빌드된 `robotd`, `robotctl`, `padd`의 내용. 소스에서 다시 빌드해 비교하지 않았습니다
- V1.12와 V1.12J의 부팅 절차, 우리가 만든 `fdtoverlays` 줄
- Pollen 모양 밑창으로 이 정책들이 실제로 서고 걷는지
- 롤러 학습
