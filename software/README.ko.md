[English](README.md) | **한국어**

# software

HD-1910 + Radxa Zero 3W 빌드에 필요한 원본 파일의 사본입니다. 설치 순서는 [docs/software-setup.md](../docs/software-setup.ko.md)에 있습니다.

## 구성

Pollen이 공개한 Rust 프로그램에 kryakva의 수정 23개와 우리의 힘 제한 수정 1개를 얹어 씁니다.

| 층 | 내용 | 언어 |
|---|---|---|
| 보드 | Radxa Zero 3W (RK3566, 2 GB) | |
| 운영체제 | Armbian, 커널 6.1.115 | |
| `robotd` | 1초에 50번 센서를 읽고 서보 15개에 명령 | Rust |
| `padd` | 게임패드 조작을 로봇 명령으로 바꿈 | Rust |
| `robotctl` | 상태 확인과 조작 명령 | Rust |
| 정책 3개 | 걷기, 일어서기, 넘어짐 보호. 입력 61개, 관절 출력 14개 | ONNX |
| 서보 콘솔 | 서보 번호, 영점, 각도 제한 (PC에서 실행) | Python |
| 학습 | MuJoCo 시뮬레이션 | Python |

부리는 정책이 아니라 `robotd`가 따로 움직입니다. Pollen 정품에 있는 휴대폰 앱 연결(`btd`), 영상 전송(`mediad`), 자동 업데이트(`updater`)는 이 설치 묶음에 없습니다.

## 가져온 파일

`kryakva/`의 파일은 [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) 커밋 `a355eb632341df482e93cb84758b2375af81cac8`에서 **수정 없이** 가져왔습니다(`SHA256SUMS`만 우리가 추가). 원본 LICENSE가 `software/`, `training/`, `hardware/`를 Apache-2.0으로 지정합니다. 저작권과 출처는 [LICENSE](kryakva/LICENSE)와 [NOTICE](kryakva/NOTICE)를 보세요. LICENSE에 나오는 CC BY-NC-SA 4.0은 원본의 `cad/`와 `print/`에 대한 것이고, 여기에는 그 폴더의 파일이 없습니다.

| 폴더 | 내용 | 원본 위치 |
|---|---|---|
| `kryakva/policies` | 걷기, 일어서기, 넘어짐 보호 정책과 실행 설정, 기준 기록 | `training/policies` |
| `kryakva/servo_console` | 서보 ID·영점 설정, 웹 콘솔 | `software/servo_console` |
| `kryakva/power_board` | 전원 분배 기판 거버와 도면 | `hardware/power_board` |
| `kryakva/robotd` | 제어 프로그램 설정 `robotd.toml` | `software/robotd` |

`kryakva/` 안의 README는 원본 그대로라서 여기 없는 파일로 가는 링크가 있습니다. **롤러용 정책은 여기에도 kryakva 저장소에도 없습니다.** [software-setup.md 10절](../docs/software-setup.ko.md#10-나중에-롤러-모드)을 보세요.

## 여기에 없는 것

보드에 올리는 실행 파일(`robotd`, `padd`, ONNX Runtime 등)과 `software/zero`는 용량이 크거나 GPL-2.0, BSD-3-Clause, MIT 부품이 섞여 있어 복사하지 않았습니다. `scripts/fetch_upstream.sh`로 받으세요.

## 점검

```bash
python3 scripts/check_policies.py                              # 저장소 루트에서
cd software/kryakva && sha256sum -c --quiet SHA256SUMS
```
