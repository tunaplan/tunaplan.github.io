#!/usr/bin/env python3
"""튜나문고 공개 판: ../tuna-src/game/shop.html → shop/index.html (+ game/ref/*.json → shop/ref/)
다리(shop/shop-sb.js)를 넣고, 공개 전 점검(전 직장 이름 · 더숲)을 통과해야 쓴다."""
import pathlib,re,shutil,sys
root=pathlib.Path(__file__).resolve().parent.parent
src=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'tuna-src'/'game'/'shop.html'
s=src.read_text(encoding='utf-8')
bad=re.findall(r'노원|연신내|불광|대지서적|더숲|아카데미하우스',s)
assert not bad,'공개 전 점검 실패: '+', '.join(sorted(set(bad)))
k='<meta charset="utf-8">';assert k in s
s=s.replace(k,k+'\n<meta name="robots" content="noindex"><script src="/shop/shop-sb.js"></script>',1)
(root/'shop'/'index.html').write_text(s,encoding='utf-8')
r=src.parent/'ref'
if r.is_dir():
    (root/'shop'/'ref').mkdir(exist_ok=True)
    for f in r.glob('*.json'):shutil.copy(f,root/'shop'/'ref'/f.name)
mu=src.parent/'music'
if mu.is_dir():
    (root/'shop'/'music').mkdir(exist_ok=True)
    for f in mu.glob('*.mp3'):shutil.copy(f,root/'shop'/'music'/f.name)
print('shop/index.html',len(s))
# 연습게임만: 책팀장(practice.html) · 나무사장(practice-tree.html) 바로 시작
(root/'shop'/'practice-tree.html').write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=index.html?tree#practice"><title>튜나문고 연습게임</title><a href="index.html?tree#practice">연습게임</a>\n',encoding='utf-8')
