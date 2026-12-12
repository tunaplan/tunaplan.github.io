# tu:na 3.27 — 대문 맨 위가 바로 문지르는 종이(그림이 아니라 살아 있는 화면) · 그 아래 잇기 · 우연에서 형식 고르기
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert a in s, '없음: ' + a[:60]; s = s.replace(a, b, 1)

# 1) 대문: 맨 위 = 문지르는 종이, 바로 아래 = 잇기, 나머지는 날마다 도는 순서
R("PAIR=GATE.filter(g=>g[2]==='@relay'||g[2]==='문지르기'),REST=GATE.filter(g=>!PAIR.includes(g)),", "PAIR=GATE.filter(g=>g[2]==='@relay'),REST=GATE.filter(g=>g[2]!=='@relay'&&g[2]!=='문지르기'),")
R("box.innerHTML=tile(a[0],true)+`<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div><div class=\"gcols\">${a.slice(1).map(g=>tile(g,false)).join('')}</div>`}",
  "box.innerHTML=`<div class=\"grub\"><canvas id=\"gcv\" width=\"1080\" height=\"1080\" aria-label=\"문지르기\"></canvas><em><i></i>문지르기</em><p class=\"acts\" id=\"gacts\" hidden><button class=\"bt pri\" id=\"gshare\"><span class=\"t\">공유</span></button><button class=\"bt\" id=\"gmine\"><span class=\"t\">내 사진</span></button><button class=\"bt\" id=\"gagain\"><span class=\"t\">다시.</span></button></p></div><div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div><div class=\"gcols\">${a.map(g=>tile(g,false)).join('')}</div>`;gRubStart(0)}\n"
  "/* 대문의 종이는 우연의 문지르기 한 판을 그대로 비춘다(같은 U). 여기서 문지른 것이 우연 화면에도 그대로 있다 */\n"
  "function gRub(){const cv=document.getElementById('gcv');if(cv)cv.getContext('2d').drawImage($('#ucv'),0,0,1080,1080,0,0,1080,1080)}\n"
  "async function gRubStart(k){if(!uPool().length){if(k<15)setTimeout(()=>gRubStart(k+1),400);return}if(!(U&&U.form==='문지르기'&&U.rubM)){uAuto=1;await uThrow('문지르기')}gRub()}\n"
  "(()=>{let on=false,px=0,py=0,raf=0;const box=$('#gtiles'),pos=e=>{const r=document.getElementById('gcv').getBoundingClientRect();return [(e.clientX-r.left)/r.width*540,(e.clientY-r.top)/r.height*540]};\n"
  " box.addEventListener('pointerdown',e=>{const cv=e.target.closest('#gcv');if(!cv||!U||U.form!=='문지르기'||!U.rubM)return;on=true;[px,py]=pos(e);try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault()});\n"
  " box.addEventListener('pointermove',e=>{if(!on)return;const [x,y]=pos(e);uRubStroke(px,py,x,y);px=x;py=y;if(!raf)raf=requestAnimationFrame(()=>{raf=0;uFrame(1);gRub()})});\n"
  " const end=async()=>{if(!on)return;on=false;uFrame(1);gRub();$('#gacts').hidden=false;const u=U,b=await new Promise(r=>$('#ucv').toBlob(r,'image/jpeg',.92));if(u===U)U.blob=b;if(!u.rubbed){u.rubbed=1;logE('rub',{where:'gate'})}};\n"
  " box.addEventListener('pointerup',end);box.addEventListener('pointercancel',end)})();")
R("if(box.dataset.d===key(new Date()))return;", "if(box.dataset.d===key(new Date())){gRubStart(0);return}")
R("$('#gtiles').onclick=e=>{const b=e.target.closest('[data-g]');if(!b)return;",
  "$('#gtiles').onclick=e=>{if(e.target.closest('#gshare')){$('#ushare').click();return}if(e.target.closest('#gmine')){go('play');$('#umine').click();return}if(e.target.closest('#gagain')){$('#gacts').hidden=true;uThrow('문지르기').then(gRub);return}const b=e.target.closest('[data-g]');if(!b)return;")
R(".gpair{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}.gpair img{aspect-ratio:1/1;object-fit:cover;object-position:top}",
  ".gpair img{aspect-ratio:2/1;object-fit:cover;object-position:top}\n"
  ".grub{margin:0 0 20px}.grub canvas{display:block;width:100%;height:auto;background:#F4F5F3;touch-action:none;cursor:crosshair}\n"
  ".grub em{display:flex;align-items:center;gap:7px;font:500 12px/1 \"IBM Plex Sans KR\",sans-serif;font-style:normal;letter-spacing:.2em;color:var(--ink);padding:10px 1px 0}.grub em i{width:6px;height:6px;border-radius:50%;background:var(--sig)}\n"
  ".uforms{display:flex;flex-wrap:wrap;gap:2px 16px;padding:12px 2px 2px}.uforms button{font:500 13px \"IBM Plex Sans KR\",sans-serif;color:var(--sub);padding:4px 0;min-height:34px}")

# 2) 우연: 가운데 칸(형식)을 누르면 형식을 직접 고른다 — 문지르기도 여기서
R('<b data-a="form">형식</b><b data-a="mat">재료</b></div>', '<b data-a="form">형식</b><b data-a="mat">재료</b></div>\n  <div class="uforms" id="uforms" hidden></div>')
R("$('#throw').onclick=()=>uThrow();", "$('#throw').onclick=()=>uThrow();\n$('#dice').onclick=e=>{if(!e.target.closest('[data-a=form]'))return;const f=$('#uforms');f.hidden=!f.hidden;if(!f.hidden)f.innerHTML=uForms().map(x=>`<button data-f=\"${esc(x)}\">${esc(x)}</button>`).join('')};\n$('#uforms').onclick=e=>{const b=e.target.closest('[data-f]');if(!b)return;$('#uforms').hidden=true;uThrow(b.dataset.f)};")
open(p, 'w', encoding='utf-8').write(s); print('ok')
