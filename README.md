# langpeu-microduck

Pollen Robotics의 Microduck을 참고해 집에서 만드는 약 25 cm 두 발 오리 로봇입니다.
판매용이 아닌 **개인 포트폴리오와 연구용** 프로젝트입니다.

구성: Feetech HD-1910-C001 서보 15개, Radxa Zero 3W, NP-F550 배터리, DualSense 게임패드, Bambu Lab A1 + eSUN PLA+, Pollen과 같은 모양의 발과 TPU 밑창.

| 순서 | 문서 |
|---|---|
| 1 | [제작 단계와 합격 기준](docs/roadmap.md) |
| 2 | [출력 세트 (kryakva 기반)](print/README.md), [3D 모델과 조립 순서](https://claude.ai/artifact/Forkqp4T4eXre1vq9BRNTT) |
| 3 | [구매 목록](docs/bom.md), [보드 선택](docs/compute-board.md), [서보 검증](docs/servo-selection.md) |
| 4 | [배선과 첫 전원 점검](docs/wiring.md) |
| 5 | [소프트웨어 구성](software/README.md), [설정](docs/software-setup.md), [게임패드 고르기](docs/gamepad.md) |
| 나중 | [롤러](print/roller-later/README.md) |

## 출처

이 저장소는 다른 사람들이 공개한 작업을 바탕으로 합니다. 공식 배포물이 아닙니다.

| 저장소 | 가져온 것 |
|---|---|
| [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) | 3D 모델 대부분, 전원 기판, 배선, 부품표, 서보 도구, 정책, 고친 제어 프로그램 |
| [pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl) | 발과 밑창의 바깥 모양, 시뮬레이션 자료 |
| [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck) | 제어 프로그램의 원본, 전선 고리의 아이디어 |

참고만 한 곳: [fanhao375/microduck-replica](https://github.com/fanhao375/microduck-replica), [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy), [AiBoBoMaker/MicroDuck-BoBoRedesign](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign), [exploreli/new_microduck](https://github.com/exploreli/new_microduck), [LuwuDynamics/xgoduck_hardware](https://github.com/LuwuDynamics/xgoduck_hardware), [Rhoban/bam](https://github.com/Rhoban/bam).

우리가 한 것: A1과 PLA+용 출력 파일, Pollen 모양 발과 kryakva 발목의 결합, 퓨즈와 전원 스위치, 힘 제한, 전선 정리, 한국어 문서. 바꾼 점은 [print/LICENSE.md](print/LICENSE.md)와 [software/kryakva/NOTICE](software/kryakva/NOTICE)를 보세요.

## 상태와 라이선스

어떤 것도 아직 이 저장소에서 실물로 시험하지 않았습니다. `print/`의 모델은 CC BY-NC-SA 4.0(비상업용), `software/kryakva/`는 Apache-2.0입니다.
