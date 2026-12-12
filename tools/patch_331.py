# 3.31 (12/12): 대문 「내 사진」을 진짜 파일 단추로(누르면 바로 사진 고르기가 뜬다) · 단추는 처음부터 보임 · 대문 줄이기(종이 → 맞히기 · 잇기)
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
once('<p class="acts" id="gacts" hidden><button class="bt pri" id="gshare"><span class="t">공유</span></button><button class="bt" id="gmine"><span class="t">내 사진</span></button>',
     '<p class="acts" id="gacts"><label class="bt pri" id="gminel"><input type="file" id="gminef" accept="image/*" hidden><span class="t">내 사진</span></label><button class="bt" id="gshare"><span class="t">공유</span></button>')
once("if(e.target.closest('#gmine')){uMineWant='문지르기';$('#umine').click();return}","")
once("if(e.target.closest('#gagain')){$('#gacts').hidden=true;uThrow('문지르기').then(gRub);return}","if(e.target.closest('#gagain')){uThrow('문지르기').then(gRub);return}")
once("const ga=document.getElementById('gacts');if(ga)ga.hidden=true;await uThrow(fm);","await uThrow(fm);")
once("$('#uback').onclick=","$('#gtiles').addEventListener('change',e=>{if(e.target.id==='gminef'){uMineWant='문지르기';$('#umine').onchange(e)}});\n$('#uback').onclick=")
once("PAIR=GATE.filter(g=>g[2]==='@relay')","PAIR=GATE.filter(g=>g[2]==='@relay'||g[2]==='맞히기').reverse()")
once("<div class=\"gcols\">${a.map(g=>tile(g,false)).join('')}</div>","")
once(".gpair img{aspect-ratio:2/1;object-fit:cover;object-position:top}",".gpair{display:grid;grid-template-columns:1fr 1fr;gap:10px}.gpair img{aspect-ratio:1/1;object-fit:cover;object-position:top}")
p.write_text(s,encoding='utf-8');print('ok')
