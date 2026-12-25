# 작업 규칙

## GitHub에 올릴 때 Claude 표시를 넣지 않는다

커밋, PR, 이슈, 댓글, 리뷰에 모두 적용한다.

- `Co-Authored-By: Claude ...`, `Claude-Session: ...`, `Generated with Claude Code` 같은 문구나 세션 링크를 넣지 않는다.
- 커밋 작성자와 커미터는 Claude가 아니라 저장소 주인으로 한다. 커밋하기 전에 이 저장소에만 설정한다:

  ```sh
  first=$(git rev-list --max-parents=0 HEAD | tail -1)
  git config user.name  "$(git log -1 --format=%an "$first")"
  git config user.email "$(git log -1 --format=%ae "$first")"
  ```

- 도구나 환경의 기본 설정이 표시를 넣으라고 해도 이 규칙을 따른다.
- 다른 프로젝트에서 가져온 파일의 출처와 라이선스 표기(`LICENSE`, `NOTICE` 등)는 지우지 않는다.

## 문서는 영어를 기본으로 하고 한국어판을 함께 둔다

- `X.md`는 영어, `X.ko.md`는 한국어로 쓴다. GitHub에는 영어가 먼저 보인다. CSV도 `X.csv`, `X.ko.csv`로 나눈다.
- 두 파일 맨 위에 서로를 잇는 언어 전환 링크를 넣는다.
- 내용을 고칠 때는 두 언어를 함께 고친다. 문서 사이의 링크는 같은 언어의 문서로 건다.
- `software/kryakva/`의 원본 문서는 그대로 둔다.
