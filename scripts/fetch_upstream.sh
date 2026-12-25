#!/usr/bin/env bash
# Downloads the source repositories at the exact commits we used.
#
#   scripts/fetch_upstream.sh                 # only what the build needs (kryakva)
#   scripts/fetch_upstream.sh --all           # every reference repository (several GB)
#   scripts/fetch_upstream.sh --dest DIR      # where to put them (default: upstream/ in the repository root)
#   scripts/fetch_upstream.sh --list          # only list the repositories and commits
#
# Most of the original 3D models are CC BY-NC-SA 4.0 (non-commercial). Follow the LICENSE of each repository.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
DEST="$ROOT/upstream"
ALL=0

# kind | repository | commit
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
        --dest) DEST=${2:?--dest needs a folder}; shift ;;
        --list) printf '%s' "$REPOS" | grep . | tr '|' '\t'; exit 0 ;;
        *) sed -n '2,9p' "$0" >&2; exit 2 ;;
    esac
    shift
done

mkdir -p "$DEST"
# Keeps the downloads from being committed here by accident
[ -e "$DEST/.gitignore" ] || echo '*' > "$DEST/.gitignore"
export GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1
fail=0
while IFS='|' read -r kind repo sha; do
    [ -n "$repo" ] || continue
    [ "$kind" = core ] || [ "$ALL" = 1 ] || continue
    dir="$DEST/${repo//\//_}"
    if [ "$(git -C "$dir" rev-parse HEAD 2>/dev/null || true)" = "$sha" ] && [ -e "$dir/.git" ]; then
        echo "present   $repo @ ${sha:0:12}"
        continue
    fi
    if [ -e "$dir" ] && [ ! -e "$dir/.git" ]; then
        echo "skipped   $dir is not a git repository" >&2; fail=1; continue
    fi
    [ -e "$dir/.git" ] || { git init -q "$dir"; git -C "$dir" remote add origin "https://github.com/$repo"; }
    if git -C "$dir" fetch -q --depth 1 origin "$sha" && git -C "$dir" checkout -q --detach "$sha"; then
        echo "fetched   $repo @ ${sha:0:12}"
    else
        echo "failed    $repo @ ${sha:0:12} (there may be local changes, or the commit may be gone upstream)" >&2; fail=1
    fi
done <<< "$REPOS"
exit "$fail"
