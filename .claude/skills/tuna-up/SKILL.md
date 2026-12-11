---
name: tuna-up
description: tu:na 원본(아티팩트 index.html)을 고친 뒤 공개 판을 다시 만들어 확인하고 올린다. 「올려 줘」 「공개 판 반영」일 때.
---
1. 원본을 받는다: 아티팩트 slug `9c1f77c7-e0d2-4424-bf35-06eb6c824248`의 index.html을 파일로(화면에 펼치지 말 것 — 37만 자).
2. 원본을 고쳤다면 `node`로 `<script>` 문법 검사.
3. `python3 tools/build_public.py <원본>` → 루트 `index.html`.
4. `python3 -m http.server 8765` 띄우고 `python3 tools/flow.py archive/pub-ph-x09.jpg` — ERR 줄이 없어야 한다. 찍힌 그림(n_*.png)을 직접 본다.
5. 원본을 아티팩트에 다시 올리고(같은 slug), 저장소는 `git add -A && git commit && git -c push.negotiate=true push`.
6. 참부장에게: 바뀐 점만 짧게 + 링크(길게 눌러 새 탭) + 원칙 한 줄. 작업 프로젝트의 앱 메모에 기록.
