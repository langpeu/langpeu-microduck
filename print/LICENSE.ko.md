[English](LICENSE.md) | **한국어**

# 라이선스와 출처

이 폴더의 3D 모델, 3MF, 재단 도면과 [`media/`](../media)의 사진, 영상, 3D 파일은 **CC BY-NC-SA 4.0** (저작자표시-비영리-동일조건변경허락)입니다.
전문: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

**상업적 이용 금지.** 부품이나 완성품, 키트를 파는 것도 포함될 수 있습니다. 다시 공유할 때는 아래 출처와 변경 사실을 밝히고 같은 라이선스를 써야 합니다.

## 출처
- **kryakva** - Copyright 2026 Alex, https://github.com/axsystemshq/kryakva (커밋 `a355eb6`)
  `print/microduck-p2s-0.4.3mf`와 `cad/`의 모델. CC BY-NC-SA 4.0
- kryakva는 **Pollen Robotics Microduck**의 복제입니다. https://github.com/pollen-robotics/microduck , https://github.com/pollen-robotics/microduck_rl (3D 모델 CC BY-NC-SA 4.0)
  kryakva 저자는 출력 부품을 직접 새로 그렸으며 Pollen의 모델 파일은 들어 있지 않다고 밝힙니다. **발과 밑창은 예외로, 우리가 Pollen의 모델 파일로 만들었습니다.**

이 세트는 Pollen Robotics나 kryakva 저자의 공식 배포물이 아니며, 두 곳의 보증이나 승인을 받지 않았습니다.

## 변경한 것 (2026-12-24)
- 3MF에서 부품별 STL을 추출 (형상 변경 없음)
- `servo_zero_jig`: 원본 `cad/calibration_plate.step`을 STL로 변환 (형상 변경 없음)
- `foot_left`, `foot_right`, `sole_left`, `sole_right`: Pollen Robotics microduck_rl(커밋 `5cb94ac`)의 `foot`, `sole` 바깥면에 kryakva의 발목 결합부와 안쪽 살을 합침 (`tools/make_pollen_feet.py`)
- `cable_guide`: Pollen Robotics Microduck의 케이블 가이드에서 생각을 빌려 새로 그림
- `eva-shoe/`의 `shoe_left`, `shoe_right`: `foot`과 `sole`을 합치고 바닥을 2 mm 줄여 EVA 폼 자리로 만듦
- `jaw_spacer`: `jaw_soft`를 4.8 mm 높이로 자름
- `test_shoe_joint`: 신발 일부를 잘라 낸 시험편
- `wheel_oring`: `rim`에 O링 홈이 있는 테를 추가
- TPU 부품(`jaw_soft`, `soft_mouth_top`, `tire`) 제거, `zero clamp` 재질을 ASA에서 PLA+/PETG로 변경
- Bambu Lab A1 + eSUN PLA+용 프로젝트를 새로 구성

`tools/`의 스크립트는 이 저장소에서 새로 작성했습니다.
