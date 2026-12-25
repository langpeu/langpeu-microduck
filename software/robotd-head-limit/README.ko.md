[English](README.md) | **한국어**

# 다리, 목, 부리의 힘을 낮춘 robotd (실물 미검증)

kryakva의 robotd는 힘을 켤 때마다 서보 15개 모두에 토크 제한 1000(최대)을 씁니다. 그래서 콘솔에서 낮춰 둔 값이 지워집니다. 여기 있는 robotd는 **다리, 목, 부리에 따로 정한 값을 씁니다.**

| 서보 | 설정 이름 | 값 | 멈춤 토크 대비 |
|---|---|---|---|
| 다리 10~14, 20~24 | `torque_limit` | 600 | 약 60 % (원래는 100 %) |
| 목과 머리 30~33 | `head_torque_limit` | 500 | 약 50 % |
| 부리 34 | `mouth_torque_limit` | 300 | 약 30 % |

걷기 계산에서 목이 쓴 최대 토크는 0.27 N·m이고, 50 %면 약 0.73 N·m입니다. 일어서기와 넘어질 때는 계산하지 않았습니다. 이 값은 손가락이 끼었을 때의 힘을 줄이려는 것이고, **다치지 않는다는 뜻은 아닙니다.**

**다리를 60 %로 둔 이유:** 무릎이 끝까지 접히면 정강이와 허벅지 사이에 손가락이 낄 수 있습니다. 끼는 힘이 계산상 약 73 N에서 44 N으로 줄지만, 여전히 아픈 힘입니다. 시뮬레이션에서는 걷기 14번과 일어서기 32번이 모두 성공했고, 배터리가 거의 닳은 6.6 V에서도 같았습니다. 넘어짐 보호 동작(`fallsafe`)은 시뮬레이션하지 않았습니다. 실물이 일어서지 못하면 `robotd.toml`의 `torque_limit`을 100씩 올려 보세요.

## 설치

[software-setup.md 5절](../../docs/software-setup.ko.md)대로 kryakva 것을 설치한 뒤, `robotd`를 시작하기 전에 세 파일을 함께 바꿉니다.

```bash
# PC에서, 이 저장소의 맨 위 폴더에서
scp software/robotd-head-limit/bin/robotd software/robotd-head-limit/bin/robotctl duck@<Zero 주소>:/home/duck/duck-bench/bin/
scp software/robotd-head-limit/robotd.toml duck@<Zero 주소>:/home/duck/duck-bench/
```

- **세 파일은 꼭 함께 바꿉니다.** 설정만 바꾸면 원래 robotd는 새 이름을 무시하고 **부리와 목에 최대 힘을 그대로 씁니다.** 멈추지 않고 경고만 남깁니다.
- 시작한 뒤 `journalctl -u robotd | grep "no such keys"`를 봅니다. `head_torque_limit`이나 `mouth_torque_limit`이 나오면 옛 robotd가 돌고 있거나 이름을 잘못 쓴 것이니 바로 멈춥니다.
- 로봇을 매달거나 눕힌 채 시작합니다. 힘을 켰다가 robotd를 멈춘 뒤, 전원을 끄지 말고 서보 콘솔에서 주소 48을 읽습니다. 다리는 600, 30~33은 500, 34는 300이어야 합니다.
- 부리가 닫힐 때 서보가 계속 밀면 `mouth_torque_limit`을 더 낮춥니다.

## 내용과 확인한 것

- `0024-torque-limit-per-group.patch`: 우리가 고친 부분. Pollen microduck `95a7e91`에 kryakva 패치 0001~0023을 적용한 뒤에 얹습니다.
- `bin/`: 그 소스로 만든 aarch64 실행 파일 (glibc 2.31 이상). `robotd.toml`: kryakva 것에 두 줄을 더한 것.
- 가짜 서보로 하는 시험에서 서보마다 다른 값이 쓰이는 것을 확인했고, 고친 부분의 기존 시험도 모두 통과했습니다. **실제 서보와 보드에서는 돌려 보지 않았습니다.**

출처: [Pollen Robotics microduck](https://github.com/pollen-robotics/microduck), [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva). 둘 다 Apache License 2.0이며([LICENSE](LICENSE)), 우리가 수정했습니다.
