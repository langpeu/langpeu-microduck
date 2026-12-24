#!/usr/bin/env bash
# 참고한 원본 저장소를 "우리가 읽은 바로 그 커밋"으로 내려받습니다.
#
#   scripts/fetch_upstream.sh                 # 조립에 필요한 저장소만 (kryakva)
#   scripts/fetch_upstream.sh --all           # 참고 저장소 전부 (수 GB)
#   scripts/fetch_upstream.sh --dest DIR      # 받을 위치 (기본: 저장소 루트의 upstream/)
#   scripts/fetch_upstream.sh --list          # 저장소와 커밋 목록만 출력
#
# 원본의 3D 모델은 대부분 CC BY-NC-SA 4.0(비상업)입니다. 각 저장소의 LICENSE를 따르세요.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
DEST="$ROOT/upstream"
ALL=0

# 필수여부 | 저장소 | 커밋
REPOS='
core|axsystemshq/kryakva|a355eb632341df482e93cb84758b2375af81cac8
ref|fanhao375/microduck-replica|48d4c2904daaf864bab2c57306fb47818f19b6c1
ref|pollen-robotics/microduck|40f02ee9a4d21d5dd97a4194ff83a688341cf137
ref|pollen-robotics/microduck_rl|5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
ref|AiBoBoMaker/MicroDuck-BoBoRedesign|284f62bfe65bd06dafa8dfb84a4e9bede125aeca
ref|LuwuDynamics/xgoduck_hardware|064a2f71b8b2331d1d9ef809a59ee524575a1692
ref|exploreli/new_microduck|dc04012afeec4eec95ed7fb43241e52ace0b782a
ref|kissqy/Microduck-kissqy|650d70252e02e4eda168ea2192f15e03dd34ce24
'

while [ $# -gt 0 ]; do
    case "$1" in
        --all)  ALL=1 ;;
        --dest) DEST=${2:?--dest 뒤에 폴더가 필요합니다}; shift ;;
        --list) printf '%s' "$REPOS" | grep . | tr '|' '\t'; exit 0 ;;
        *) sed -n '2,9p' "$0" >&2; exit 2 ;;
    esac
    shift
done

mkdir -p "$DEST"
# 받은 원본이 실수로 이 저장소에 커밋되지 않게 합니다
[ -e "$DEST/.gitignore" ] || echo '*' > "$DEST/.gitignore"
export GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1
fail=0
while IFS='|' read -r kind repo sha; do
    [ -n "$repo" ] || continue
    [ "$kind" = core ] || [ "$ALL" = 1 ] || continue
    dir="$DEST/${repo//\//_}"
    if [ "$(git -C "$dir" rev-parse HEAD 2>/dev/null || true)" = "$sha" ] && [ -e "$dir/.git" ]; then
        echo "이미 있음  $repo @ ${sha:0:12}"
        continue
    fi
    if [ -e "$dir" ] && [ ! -e "$dir/.git" ]; then
        echo "건너뜀     $dir 가 git 저장소가 아닙니다" >&2; fail=1; continue
    fi
    [ -e "$dir/.git" ] || { git init -q "$dir"; git -C "$dir" remote add origin "https://github.com/$repo"; }
    if git -C "$dir" fetch -q --depth 1 origin "$sha" && git -C "$dir" checkout -q --detach "$sha"; then
        echo "받음       $repo @ ${sha:0:12}"
    else
        echo "실패       $repo @ ${sha:0:12} (로컬 수정이 있거나 원본에서 커밋이 사라졌을 수 있음)" >&2; fail=1
    fi
done <<< "$REPOS"
exit "$fail"
