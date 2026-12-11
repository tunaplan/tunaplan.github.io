---
name: tuna-photo
description: 참부장 사진 · 작업물을 공개 보관(archive/)에 넣는다. 「사진 넣어 줘」 「공개 보관에 반영」일 때.
---
1. 그림은 `archive/pub-<id>.jpg`(긴 변 1600px, 나무 로고 규칙은 작업 프로젝트 메모), 영상은 `pub-<id>-v.mp4`.
2. `archive/archive.json`에 `{title, kind, date, acct:"tu:na", thumb:"pub-<id>", cat, season}`. kind가 「사진」이고 소재가 사람 · 책이 아니면 우연의 재료가 된다.
3. 표지 · 상표 · 남의 작업이 보이면 `"free":0`(보관에는 보이고 재료로는 안 쓴다).
4. 같은 것은 두 번 넣지 않는다. 날짜는 실제 만든 날.
5. `python3 tools/thumbs.py` → 확인 → 올리기(/tuna-up 4~5).
