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
