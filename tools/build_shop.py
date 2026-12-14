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
# 12/15 시험 주소: 노래 사용 범위를 확인하기 전이라 소리를 끈 채로 시작한다(켜는 단추는 그대로, 한 번 켜면 그 기기는 켠 채로)
s=s.replace(k,k+'\n<script>try{if(localStorage.getItem("tuna-snd")==null)localStorage.setItem("tuna-snd","0");if(localStorage.getItem("tuna-mus")==null)localStorage.setItem("tuna-mus","0")}catch(e){}</script>',1)
out=root/'shop'/'index.html';old=out.read_text(encoding='utf-8') if out.exists() else None
out.write_text(s,encoding='utf-8')
# v49: news.json은 공개하지 않는다(가린 이름이 src 칸에 드러남). 영상 파일은 공개 폴더에 두지 않는다
SKIP={'news.json'}
r=src.parent/'ref'
if r.is_dir():
    (root/'shop'/'ref').mkdir(exist_ok=True)
    for f in r.glob('*.json'):
        if f.name not in SKIP:shutil.copy(f,root/'shop'/'ref'/f.name)
for n in SKIP:
    q=root/'shop'/'ref'/n
    if q.exists():q.unlink()
mu=src.parent/'music'
if mu.is_dir():
    (root/'shop'/'music').mkdir(exist_ok=True)
    for f in mu.glob('*.mp3'):shutil.copy(f,root/'shop'/'music'/f.name)
# v49: 공개 전 점검(../tuna-src/tools/audit_public.sh --pub). 하나라도 걸리면 index.html을 되돌리고 멈춘다
import subprocess
au=src.parent.parent/'tools'/'audit_public.sh'
if au.exists():
    rc=subprocess.run(['sh',str(au),'--pub',str(root/'shop')]).returncode
    if rc:
        if old is not None:out.write_text(old,encoding='utf-8')
        sys.exit('공개 전 점검 실패 — shop/index.html 되돌림')
else:sys.exit('audit_public.sh 없음: '+str(au))
print('shop/index.html',len(s))
# 연습게임만: 책팀장(practice.html) · 나무사장(practice-tree.html) 바로 시작. 캐시를 피해 주소에 시각을 붙이고, 고른 역할은 localStorage로도 넘긴다
def prpage(nm,who):
    (root/'shop'/nm).write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>튜나문고 연습게임</title><script>try{localStorage.setItem("tuna-prwho","%s")}catch(e){}location.replace("index.html?%s&t="+Date.now()+"#practice")</script><a href="index.html?%s#practice">연습게임</a>\n'%(who,who,who),encoding='utf-8')
prpage('practice.html','tomato');prpage('practice-tree.html','tree')
