<div align="center">

[English](README.md) | **한국어**

# 🦆 마이크로덕 클론

**집에 있는 3D 프린터로 만드는 두 발 오리 로봇. 걷고, 넘어지면 스스로 일어나도록 설계했습니다.**

*A home-printable build of Pollen Robotics' Microduck, in Korean. The 3D files and media are non-commercial.*

![서보](https://img.shields.io/badge/서보-HD--1910_×15-f28c1e?style=for-the-badge)
![컴퓨터](https://img.shields.io/badge/컴퓨터-Radxa_Zero_3W-25406e?style=for-the-badge)
![프린터](https://img.shields.io/badge/프린터-Bambu_Lab_A1-3f8f4f?style=for-the-badge)
![3D 모델](https://img.shields.io/badge/3D_모델-CC_BY--NC--SA_4.0-6b4fa0?style=for-the-badge)

<img src="media/hero.png" alt="마이크로덕 클론 3D 모델" width="520">

[**🛒 부품 구매 목록**](docs/bom.ko.md) · [**돌려 보기**](#-돌려-보기) · [**조립 영상**](#-조립-영상) · [**걷는 모습**](#-걷고-넘어지고-일어서기) · [**사진**](#-사진) · [**만드는 순서**](#-만드는-순서) · [**출처**](#-출처)

</div>

> [!IMPORTANT]
> **아직 실물로 만들어 시험하지 않은 설계입니다.** 이 페이지의 사진과 영상은 모두 3D 모델이거나 컴퓨터 시뮬레이션입니다.
> 리튬 배터리와 큰 전류를 다룹니다. 전원을 켜기 전에 [배선 문서](docs/wiring.ko.md)를 따르고, 전기를 잘 아는 사람에게 확인받으세요.

## ✨ 한눈에 보기

| | |
|---|---|
| 📏 **크기** | 높이 약 27 cm |
| ⚙️ **관절** | 서보 15개 (다리 10, 목과 머리 4, 부리 1) |
| 🧠 **두뇌** | Radxa Zero 3W, 1초에 50번 도는 Rust 제어 프로그램과 학습된 걷기 정책 |
| 🔋 **전원** | NP-F550 배터리, 퓨즈와 전원 스위치 |
| 🎮 **조종** | PS5 DualSense 무선 컨트롤러 |
| 🖨️ **출력** | PLA+ 약 289 g, 7판, 약 14시간 45분 + TPU 밑창 약 16 g, 1시간 35분 |
| 💰 **부품값** | 걷기에 필요한 것만 약 92만 6천 원 ([부품 구매 목록 보기](docs/bom.ko.md), 배송비, 세금, 가격을 찾지 못한 몇 가지 제외) |

## 🔄 돌려 보기

<div align="center">
<img src="media/ko/turntable.gif" alt="로봇이 한 바퀴 돌고 껍데기가 투명해지며 안쪽 전자부품이 보이는 영상" width="640">
</div>

**마우스로 직접 돌려 보려면** [🧊 GitHub에서 3D로 열기](media/robot-assembled.stl) (한 가지 색) 또는 [3D 빌드 페이지](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT)를 여세요. 3D 빌드 페이지에서는 관절을 움직이고 단계별 조립과 배선을 볼 수 있습니다.

## 🔧 조립 영상

발에 밑창을 끼우는 것부터 배터리를 꽂는 것까지 35단계입니다.

<div align="center">
<img src="media/ko/assembly.gif" alt="부품이 순서대로 붙어 로봇이 완성되는 영상" width="640">
</div>

[▶️ 멈춰 가며 볼 수 있는 큰 영상 (MP4)](media/ko/assembly.mp4) · 나사와 전선은 영상에 없습니다. 나사 규격은 [출력 문서](print/README.ko.md)와 [구매 목록](docs/bom.ko.md), 전선은 [배선 문서](docs/wiring.ko.md)를 보세요.

## 🚶 걷고, 넘어지고, 일어서기

<div align="center">
<img src="media/ko/walk.gif" alt="시뮬레이션에서 로봇이 걷다가 밀려 넘어지고 스스로 일어나 다시 걷는 영상" width="640">
</div>

[▶️ 큰 영상 (MP4)](media/ko/walk.mp4)

다리 힘을 60 %로 낮춘 상태의 컴퓨터 시뮬레이션입니다. **걷기 70번과 일어서기 80번이 모두 성공**했습니다. 실물에서도 같다는 뜻은 아닙니다.

## 📸 사진

<table>
<tr>
<td align="center"><img src="media/front.jpg" alt="앞모습" width="270"><br><b>앞</b></td>
<td align="center"><img src="media/side.jpg" alt="옆모습" width="270"><br><b>옆</b></td>
<td align="center"><img src="media/back.jpg" alt="뒷모습" width="270"><br><b>뒤</b> · 배터리만 보이는 등</td>
</tr>
<tr>
<td align="center"><img src="media/xray.jpg" alt="껍데기를 투명하게 한 모습" width="270"><br><b>투명하게</b> · 안쪽 전자부품</td>
<td align="center"><img src="media/head.jpg" alt="머리 안쪽" width="270"><br><b>머리 안</b> · 컴퓨터, 스피커, 앰프</td>
<td align="center"><img src="media/boom.jpg" alt="부품을 펼친 모습" width="270"><br><b>펼쳐 보기</b></td>
</tr>
<tr>
<td align="center"><img src="media/feet.jpg" alt="발" width="270"><br><b>발</b> · PLA+ 발에 TPU 밑창</td>
<td align="center"><img src="media/sole.jpg" alt="밑창 바닥" width="270"><br><b>밑창</b> · Pollen과 같은 둥근 모양</td>
<td align="center"><img src="media/skate.jpg" alt="롤러스케이트를 단 모습" width="270"><br><b>롤러</b> · 나중에 바꿔 달기</td>
</tr>
</table>

## 🧰 만드는 순서

| 순서 | 할 일 | 문서 |
|:---:|---|---|
| 1️⃣ | 전체 흐름과 단계별 합격 기준 읽기 | [제작 단계](docs/roadmap.ko.md) |
| 2️⃣ | 부품 사기 | [구매 목록](docs/bom.ko.md) · [엑셀용](docs/bom.ko.csv) · [서보를 고른 이유](docs/servo-selection.ko.md) · [보드를 고른 이유](docs/compute-board.ko.md) |
| 3️⃣ | 출력하기 | [출력 세트](print/README.ko.md) · [A1 프로젝트](print/a1/microduck_A1_eSUN-PLAplus.3mf) · [TPU 밑창](print/a1/soles_A1_TPU90A.3mf) |
| 4️⃣ | 서보 번호와 중심값 넣고 조립하기 | [서보 설정](docs/software-setup.ko.md#1-서보-id와-영점-조립-전-pc에서) · [조립 영상](media/ko/assembly.mp4) |
| 5️⃣ | 배선하고 전원 점검하기 | [배선](docs/wiring.ko.md) |
| 6️⃣ | 프로그램 넣고 첫걸음 떼기 | [구성](software/README.ko.md) · [설정](docs/software-setup.ko.md) · [게임패드](docs/gamepad.ko.md) |
| 7️⃣ | 나중에: 롤러스케이트 | [롤러](print/roller-later/README.ko.md) |

> [!TIP]
> 처음에는 **1번과 2번 판만 출력**하세요. 약 34 g, 2시간이면 되고, 서보와 베어링이 맞는지 확인한 뒤 나머지를 뽑으면 됩니다. 실제로 쓰는 부품과 필요한 공구라 버리지 않습니다.

> [!WARNING]
> - 롤러를 단 채 걷기 정책을 켜지 마세요. 이 몸체용 롤러 정책은 공개된 것이 없습니다.
> - 벽 콘센트에 바로 꽂는 충전기는 뜯지 마세요. 뽑아도 감전될 수 있습니다.
> - 첫 보행은 로봇을 줄에 매단 채 하세요.

## 🙏 출처

이 저장소는 다른 사람들이 공개한 작업을 바탕으로 한 **판매용이 아닌 개인 포트폴리오와 연구용** 프로젝트입니다. Pollen Robotics나 kryakva의 공식 배포물이 아닙니다.

| 저장소 | 가져온 것 |
|---|---|
| [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) | 3D 모델 대부분, 전원 기판, 배선, 부품표, 서보 도구, 정책, 고친 제어 프로그램 |
| [pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl) | 발과 밑창의 바깥 모양, 시뮬레이션 자료 |
| [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck) | 제어 프로그램의 원본, 전선 고리의 아이디어 |

참고만 한 곳: [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica), [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy), [AiBoBoMaker/MicroDuck-BoBoRedesign](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign), [exploreli/new_microduck](https://github.com/exploreli/new_microduck), [LuwuDynamics/xgoduck_hardware](https://github.com/LuwuDynamics/xgoduck_hardware), [Rhoban/bam](https://github.com/Rhoban/bam).

**우리가 한 것:** A1과 PLA+용 출력 파일, Pollen 모양 발과 kryakva 발목의 결합, 퓨즈와 전원 스위치, 힘 제한, 전선 정리, 시뮬레이션 확인, 영어와 한국어 문서. 바꾼 점은 [print/LICENSE.md](print/LICENSE.ko.md)와 [software/kryakva/NOTICE](software/kryakva/NOTICE)에 있습니다.

## 📄 라이선스

- **`print/`와 `media/`** (3D 모델과 그것으로 만든 사진, 영상): [CC BY-NC-SA 4.0](print/LICENSE.ko.md). 출처를 밝히고, 돈벌이에 쓰지 않고, 고쳐서 공유할 때는 같은 조건을 붙이면 자유롭게 쓸 수 있습니다. **로봇, 부품, 파일을 파는 것은 안 됩니다.**
- **`software/kryakva/`**: [Apache-2.0](software/kryakva/LICENSE)
