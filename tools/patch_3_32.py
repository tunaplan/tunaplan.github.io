# 3.32 (12/12): 줄이기 — 단추는 보던 것을 이어 간다. 누른 사람을 다른 화면으로 보내지 않는다.
#  · 거울 종이(canvas.umir): 우연의 한 판 U를 그 자리에서 비춘다. 대문 종이 · 보관 카드가 같은 것을 쓴다.
#  · 대문: 맞히기 칸을 누르면 우연으로 가지 않고 위 종이가 맞히기가 된다. 칸은 종이에 없는 과정(문지르기 ↔ 맞히기)으로 바뀐다.
#    「다시」 「내 사진」은 종이에 있는 과정을 이어 간다.
#  · 보관 카드: 「펜 선」 「맞히기」를 누르면 카드 사진 자리가 그 결과가 된다(우연으로 가지 않음) + 「공유」.
import sys,pathlib
p=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '../tuna-src/index.html');s=p.read_text(encoding='utf-8')
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# 대문 종이 이름 = 지금 과정
once('aria-label="문지르기"></canvas><em><i></i>문지르기</em>','class="umir" aria-label="종이"></canvas><em><i></i><span id="gform">문지르기</span></em>')
once('class="gt${big?\' big\':\'\'}" data-g="${GATE.indexOf(g)}"','class="gt${big?\' big\':\'\'}" data-g="${GATE.indexOf(g)}"${GF.includes(g[2])?` data-gf="${g[2]}"`:\'\'}')
# 거울 · 대문 종이
once("function gRub(){const cv=document.getElementById('gcv');if(cv)cv.getContext('2d').drawImage($('#ucv'),0,0,1080,1080,0,0,1080,1080)}",
"""/* 3.32 거울 종이(canvas.umir): 대문 · 보관 카드에서 같은 U를 그 자리에서 비추고 손도 받는다 */
const GF=['문지르기','맞히기'];
function uMirs(){return [...document.querySelectorAll('canvas.umir')].filter(c=>c.offsetParent)}
function uSeen(){return !$('#playv').hidden||uMirs().length>0}
function gPair(){const b=document.querySelector('.gpair [data-gf]');if(!b||!U||!GF.includes(U.form))return;const o=GF.find(f=>f!==U.form);if(b.dataset.gf===o)return;const g=GATE.find(g=>g[2]===o);b.dataset.gf=o;b.dataset.g=GATE.indexOf(g);b.setAttribute('aria-label',o);b.querySelector('img').src=GP+g[1]+'.jpg';b.querySelector('em').textContent=o}
function gRub(){if(!U)return;for(const cv of uMirs())cv.getContext('2d').drawImage($('#ucv'),0,0,1080,1080,0,0,1080,1080);const em=document.getElementById('gform');if(em&&GF.includes(U.form))em.textContent=U.form;gPair()}""")
once("if(!(U&&U.form==='문지르기'&&U.rubM)){uAuto=1;await uThrow('문지르기')}gRub()}","if(!(U&&GF.includes(U.form)&&(U.rubM||U.hit))){uAuto=1;await uThrow('문지르기')}gRub();uHitLoop()}")
i=s.index("(()=>{let on=false,px=0,py=0,raf=0;const box=$('#gtiles')");j=s.index("$('#gtiles').onclick")
s=s[:i]+"""(()=>{let on=null,px=0,py=0,raf=0;const pos=(cv,e)=>{const r=cv.getBoundingClientRect();return [(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height]},X=a=>Math.max(40,Math.min(1040,a*1080));
 document.addEventListener('pointerdown',e=>{const cv=e.target.closest&&e.target.closest('canvas.umir');if(!cv||!U)return;const [a,b]=pos(cv,e);
  if(U.form==='문지르기'&&U.rubM){px=a*540;py=b*540}else if(U.form==='맞히기'&&U.hit&&!U.hit.done){U.hit.on=1;U.hit.sx=X(a);uHitLoop()}else return;
  on=cv;try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault()});
 document.addEventListener('pointermove',e=>{if(!on||!U)return;const [a,b]=pos(on,e);if(U.form==='맞히기'){if(U.hit)U.hit.sx=X(a);return}if(U.form!=='문지르기')return;const x=a*540,y=b*540;uRubStroke(px,py,x,y);px=x;py=y;if(!raf)raf=requestAnimationFrame(()=>{raf=0;uFrame(1);gRub()})});
 const end=async()=>{if(!on)return;on=null;if(!U)return;if(U.form==='맞히기'){if(U.hit)U.hit.on=0;return}if(U.form!=='문지르기')return;uFrame(1);gRub();const u=U,b=await new Promise(r=>$('#ucv').toBlob(r,'image/jpeg',.92));if(u===U)U.blob=b;if(!u.rubbed){u.rubbed=1;logE('rub',{where:'mir'})}};
 document.addEventListener('pointerup',end);document.addEventListener('pointercancel',end)})();
"""+s[j:]
# 대문 단추: 종이 위 과정을 이어 간다
once("if(e.target.closest('#gagain')){uThrow('문지르기').then(gRub);return}","if(e.target.closest('#gagain')){uThrow(U&&GF.includes(U.form)?U.form:'문지르기').then(gRub);return}")
once("if(g[2]==='@relay'){go('relay');return}\n","if(g[2]==='@relay'){go('relay');return}\n if(GF.includes(g[2])){uAuto=1;const cv=document.getElementById('gcv');if(cv&&cv.getBoundingClientRect().top<0)cv.scrollIntoView({behavior:'smooth',block:'start'});uThrow(g[2]).then(gRub);return}\n")
once("if(e.target.id==='gminef'){uMineWant='문지르기';","if(e.target.id==='gminef'){uMineWant=U&&GF.includes(U.form)?U.form:'문지르기';")
once("if(!$('#gatev').hidden)gRub()};","gRub()};")
# 맞히기는 보이는 종이 어디서든 돈다
once("if(!u||u.form!=='맞히기'||!u.hit||u.hit.done||u.hit.run||$('#playv').hidden)return;","if(!u||u.form!=='맞히기'||!u.hit||u.hit.done||u.hit.run||!uSeen())return;")
once("if(U!==u||$('#playv').hidden){h.run=0;h.on=0;return}uHitStep(Math.max(0,Math.min(.05,(n-pt)/1000)),1080);pt=n;uFrame(1);","if(U!==u||!uSeen()){h.run=0;h.on=0;return}uHitStep(Math.max(0,Math.min(.05,(n-pt)/1000)),1080);pt=n;uFrame(1);gRub();")
once("logE('hit',{n:k});$('#ucv').toBlob(b=>{if(U===u)u.blob=b},'image/jpeg',.92);return}","logE('hit',{n:k});gRub();$('#ucv').toBlob(b=>{if(U===u)u.blob=b},'image/jpeg',.92);return}")
# 보관 카드: 그 자리에서
once('<button class="bt" data-go="맞히기"><span class="t">맞히기</span></button></p>','<button class="bt" data-go="맞히기"><span class="t">맞히기</span></button><button class="bt pri" data-cs hidden><span class="t">공유</span></button></p>')
once("if(cg){const id=cardId;logE('cardgo',{f:cg.dataset.go});uAuto=1;go('play');uThrow(cg.dataset.go,id);return}",
"if(cg){const id=cardId;logE('cardgo',{f:cg.dataset.go});uAuto=1;const im=document.querySelector('#card .cimg');if(im&&!im.classList.contains('umir')){const c=document.createElement('canvas');c.className='cimg umir';c.width=c.height=1080;c.setAttribute('aria-label',cg.dataset.go);im.replaceWith(c)}await uThrow(cg.dataset.go,id);if(cardId===id){gRub();uHitLoop();const sh=document.querySelector('#card [data-cs]');if(sh)sh.hidden=false}return}if(e.target.closest('#card [data-cs]')){$('#ushare').click();return}")
once("#ucv.rub{touch-action:none;cursor:crosshair}","#ucv.rub{touch-action:none;cursor:crosshair}\ncanvas.umir{touch-action:none;cursor:crosshair;background:#F4F5F3;height:auto}")
p.write_text(s,encoding='utf-8');print('ok')
