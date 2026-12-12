# 3.33 (12/12): 줄이기 — 과정 6개 · 메뉴(공개: 대문 · 보관 · 정보 / Claude: 대문 · 작업 · 원고 · 보관 · 정보) · 대문 「다시」가 우연(여섯 과정 중 하나) · 우연 화면의 아홉 칸 · 한 줄 · 소리 빼기 · 사진 한 장 영상 없음
import sys,pathlib,re
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
once("const FORMS=['청사진','설계도','망점','펜 선','반반','스톱모션','격자','지층','돋보기','조각보','그림자','점','두 장','거울','다가가기','문지르기','맞히기'];","const FORMS=['문지르기','맞히기','펜 선','청사진','망점','지층'];")
once("const VIDF=['설계도','펜 선','반반','스톱모션','점','다가가기'];","/* 3.33: 사진 한 장으로 영상을 만들지 않는다 — 우연의 결과는 모두 그림 */\nconst VIDF=[];")
m=re.search(r"const GATE=\[\[.*?\]\];",s);assert m
s=s.replace(m.group(0),"const GATE=[['잇기','relay','@relay'],['맞히기','hit','맞히기'],['문지르기','rub','문지르기']];")
once("if(e.target.closest('#gagain')){uThrow(U&&GF.includes(U.form)?U.form:'문지르기').then(gRub);return}","if(e.target.closest('#gagain')){uThrow().then(gRub);return}")
once('<nav id="nav" class="nav"><button data-v="desk" aria-current="page">작업</button>','<nav id="nav" class="nav"><button data-v="gate" aria-current="false">대문</button><button data-v="desk" aria-current="false">작업</button>')
once("#ucv.rub{touch-action:none;cursor:crosshair}","#ucv.rub{touch-action:none;cursor:crosshair}\n/* 3.33 줄이기: 우연 · 잇기는 대문에서 들어간다. 공개 판 메뉴는 대문 · 보관 · 정보 */\n#nav [data-v=play],#nav [data-v=relay],body.pub #nav [data-v=desk],body.pub #nav [data-v=write]{display:none!important}\n#uroll,#uline,#usnd{display:none!important}")
p.write_text(s,encoding='utf-8');print('ok')
