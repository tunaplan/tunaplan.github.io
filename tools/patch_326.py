# tu:na 3.26 — 대문에서 잇기와 문지르기는 늘 붙어 있다(큰 그림 바로 아래 한 줄, 나란히)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert a in s, '없음: ' + a[:60]; s = s.replace(a, b, 1)
R("k=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5)%GATE.length,a=[...GATE.slice(k),...GATE.slice(0,k)];",
  "PAIR=GATE.filter(g=>g[2]==='@relay'||g[2]==='문지르기'),REST=GATE.filter(g=>!PAIR.includes(g)),k=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5)%REST.length,a=[...REST.slice(k),...REST.slice(0,k)];")
R("box.innerHTML=tile(a[0],true)+`<div class=\"gcols\">", "box.innerHTML=tile(a[0],true)+`<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div><div class=\"gcols\">")
R(".gcols{columns:2;column-gap:10px}", ".gcols{columns:2;column-gap:10px}\n.gpair{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}.gpair img{aspect-ratio:1/1;object-fit:cover;object-position:top}")
open(p, 'w', encoding='utf-8').write(s); print('ok')
