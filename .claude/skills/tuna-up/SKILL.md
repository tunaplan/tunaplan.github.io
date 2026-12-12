---
name: tuna-up
description: tu:na 원본(비공개 저장소 tuna-src의 index.html)을 고친 뒤 공개 판을 다시 만들어 확인하고 올린다. 「올려 줘」 「공개 판 반영」일 때.
---
1. 두 저장소의 최신 커밋을 받는다: 이 저장소와 옆 폴더 `../tuna-src`(비공개 `tunaplan/tuna-src`). 원본은 `../tuna-src/index.html`(화면에 펼치지 말 것 — 37만 자). 이 저장소에 원본을 넣지 않는다(임시 파일로도).
2. 원본을 고쳤다면 `node`로 `<script>` 문법 검사 → tuna-src 커밋 · 올리기.
3. `python3 tools/build_public.py` (기본 입력 `../tuna-src/index.html`) → 루트 `index.html`.
4. `python3 -m http.server 8765` 띄우고 `python3 tools/flow.py archive/pub-ph-x09.jpg` — ERR 줄이 없어야 한다. 찍힌 그림(n_*.png)을 직접 본다.
5. 더숲 계정 · 이름 · 색 · 로고 데이터가 공개 판에 없는지 보고, 이 저장소 `git add -A && git commit && git -c push.negotiate=true push`.
6. 아티팩트(slug `9c1f77c7-e0d2-4424-bf35-06eb6c824248`)에 `../tuna-src/index.html`을 그대로 올린다(직접 고치지 않는다).
7. 참부장에게: 바뀐 점만 짧게 + 링크(길게 눌러 새 탭) + 원칙 한 줄. 작업 프로젝트의 앱 메모에 기록.
