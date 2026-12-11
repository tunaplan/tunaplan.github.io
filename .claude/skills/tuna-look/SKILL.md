---
name: tuna-look
description: tu:na 화면을 휴대폰 · PC 크기로 찍어 디자인 · 조작 · 단어를 점검한다. 「점검」 「화면 봐 줘」일 때.
---
1. `python3 -m http.server 8765`.
2. 휴대폰 390×844: `tools/shot.py http://localhost:8765/#gate|#desk|#play|#works|#about out.png`. PC 1280×800도.
3. `tools/flow.py`로 눌러 보는 흐름, `tools/forms.py`로 우연 형식 전부.
4. 볼 것: 겹침 · 잘림 · 혼자 떨어진 단어 / 화면마다 주 단추가 하나인가 / 방문자에게 필요 없는 것이 보이는가 / 말이 차가운가(설명 문장 · 자랑 금지) / 원본이 그대로 나가는 형식이 있는가.
5. 고칠 것은 약점부터 다섯, 근거(어느 화면 어디)와 함께.
