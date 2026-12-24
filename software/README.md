# software

HD-1910 + Radxa Zero 3W 빌드에 필요한 원본 파일의 사본입니다. 설치 순서는 [docs/software-setup.md](../docs/software-setup.md)에 있습니다.

`kryakva/`의 파일은 [axsystemshq/kryakva](https://github.com/axsystemshq/kryakva) 커밋 `a355eb632341df482e93cb84758b2375af81cac8`에서 **수정 없이** 가져왔습니다(`SHA256SUMS`만 우리가 추가). 원본 LICENSE가 `software/`, `training/`, `hardware/`를 Apache-2.0으로 지정합니다. 저작권과 출처는 [LICENSE](kryakva/LICENSE)와 [NOTICE](kryakva/NOTICE)를 보세요. LICENSE에 나오는 CC BY-NC-SA 4.0은 원본의 `cad/`와 `print/`에 대한 것이고, 여기에는 그 폴더의 파일이 없습니다.

| 폴더 | 내용 | 원본 위치 |
|---|---|---|
| `kryakva/policies` | 걷기, 일어서기, 넘어짐 보호 정책과 실행 설정, 기준 기록 | `training/policies` |
| `kryakva/servo_console` | 서보 ID·영점 설정, 웹 콘솔 | `software/servo_console` |
| `kryakva/power_board` | 전원 분배 기판 거버와 도면 | `hardware/power_board` |
| `kryakva/robotd` | 제어 프로그램 설정 `robotd.toml` | `software/robotd` |

`kryakva/` 안의 README는 원본 그대로라서 여기 없는 파일로 가는 링크가 있습니다. **롤러용 정책은 여기에도 kryakva 저장소에도 없습니다.** [software-setup.md 10절](../docs/software-setup.md#10-나중에-롤러-모드)을 보세요.

## 여기에 없는 것

보드에 올리는 실행 파일(`robotd`, `padd`, ONNX Runtime 등)과 `software/zero`는 용량이 크거나 GPL-2.0, BSD-3-Clause, MIT 부품이 섞여 있어 복사하지 않았습니다. `scripts/fetch_upstream.sh`로 받으세요.

## 점검

```bash
python3 scripts/check_policies.py                              # 저장소 루트에서
cd software/kryakva && sha256sum -c --quiet SHA256SUMS
```
