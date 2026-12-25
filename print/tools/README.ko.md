[English](README.md) | **한국어**

# 재생성 스크립트

원본: https://github.com/axsystemshq/kryakva (커밋 `a355eb6`). 필요: `pip install numpy scipy trimesh manifold3d shapely networkx cadquery-ocp cairosvg`

1. `export_from_3mf.py microduck-p2s-0.4.3mf OUT/` : 원본 3MF에서 부품별 STL을 출력 방향 그대로 추출 (전체 35종 52개)
2. `verify.py microduck-p2s-0.4.3mf OUT/ assembly.step assembly_rollers.step` : 거울상/수량/형상을 STEP과 대조
3. `make_no_tpu_parts.py ASM/ OUT/ print/` : EVA 신발, 부리 받침, O링 휠, 시험편, 재단 도면 생성 (ASM = STEP에서 조립 좌표로 뽑은 메시, 파일 이름은 스크립트 머리말 참고)
4. `build_a1_3mf.py APPIMAGE_FOLDER print/ WORK/` : Bambu Studio 명령줄로 A1 프로젝트 생성과 슬라이스 확인

`make_pollen_feet.py MICRODUCK_RL/ KRYAKVA/ print/` : Pollen의 바깥면과 kryakva의 발목 결합부로 발과 TPU 밑창을 만듭니다. `mujoco`가 더 필요합니다. EVA 신발과 시험편은 `print/eva-shoe/`에 둡니다.
