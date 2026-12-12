# 3.34 (12/12): 대문에 청사진 · 설계도 · 펜 선 · 망점 칸(종이에서 바로) · 「다시」→「우연」 · 맞히기 = 「맞히기 · 갤러리그」, 움직이기와 쏘기 분리, 쏘는 단추 · 점만 빨강, 연필 파랑 진하게 · 아래 단추를 맨 아래에 얇게, 바닥글 여백 절반 · 보관 「도면 보기」「청사진 보기」
import sys,pathlib,re
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
# 과정 · 대문
once("const FORMS=['문지르기','맞히기','펜 선','청사진','망점','지층'];","const FORMS=['문지르기','맞히기','펜 선','청사진','망점','설계도'];\nconst uLabel=f=>f==='맞히기'?'맞히기 · 갤러리그':f;")
once("const GATE=[['잇기','relay','@relay'],['맞히기','hit','맞히기'],['문지르기','rub','문지르기']];","const GATE=[['잇기','relay','@relay'],['맞히기','hit','맞히기'],['문지르기','rub','문지르기'],['청사진','cyan','청사진'],['설계도','draft','설계도'],['펜 선','pen','펜 선'],['망점','dot','망점']];")
once("aria-label=\"${esc(g[0])}\"><img src=\"${GP}${g[1]}.jpg\"","aria-label=\"${esc(uLabel(g[0]))}\"><img src=\"${GP}${g[1]}.jpg\"")
once("decoding=\"async\"><em>${esc(g[0])}</em></button>`;","decoding=\"async\"><em>${esc(uLabel(g[0]))}</em></button>`;")
once("<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div>${gPicks()}","<div class=\"gpair\">${PAIR.map(g=>tile(g,false)).join('')}</div><div class=\"gfour\">${GATE.filter(g=>['청사진','설계도','펜 선','망점'].includes(g[2])).map(g=>tile(g,false)).join('')}</div>${gPicks()}")
once("b.setAttribute('aria-label',o);b.querySelector('img').src=GP+g[1]+'.jpg';b.querySelector('em').textContent=o}","b.setAttribute('aria-label',uLabel(o));b.querySelector('img').src=GP+g[1]+'.jpg';b.querySelector('em').textContent=uLabel(o)}")
once("if(em)em.textContent=U.form;gPair()}","if(em)em.textContent=uLabel(U.form);gPair()}")
once(" if(GF.includes(g[2])){uAuto=1;"," if(g[2]&&g[2][0]!=='@'){uAuto=1;")
once('<button class="bt" id="gagain"><span class="t">다시</span></button>','<button class="bt" id="gagain"><span class="t">우연</span></button>')
once("$('#throw').querySelector('.t').textContent='다시';","$('#throw').querySelector('.t').textContent='우연';")
# 맞히기: 조작 분리 · 색
once("*(.55+Math.random()*.6));d[i*4]=R;","*(.85+Math.random()*.5));d[i*4]=R;",2)
once("h.sx=q[0];h.B.push({x:q[0],y:S-110,free:1})}","h.sx=q[0];h.B.push({x:q[0],y:S-225,free:1})}")
once("h.last=T;h.shots--;h.B.push({x:h.sx,y:S-110})}","h.last=T;h.shots--;h.B.push({x:h.sx,y:S-225})}")
a=s.index(" x.fillStyle=sig;for(const b of h.B){x.beginPath();x.arc(b.x,b.y,8,0,7);x.fill()}");b=s.index("function uHitLoop(){")
s=s[:a]+""" /* 3.34: 끌면 촉만 움직인다. 쏘기는 오른쪽 아래 빨간 단추(누르고 있으면 이어서 나감). 빨강은 쏘는 것에만 */
 const RED='#FF2A12';x.fillStyle=RED;for(const b of h.B){x.beginPath();x.arc(b.x,b.y,9,0,7);x.fill()}
 for(let i=0;i<h.shots;i++){x.beginPath();x.arc(44+i*17,S-44,4,0,7);x.fill()}
 x.beginPath();x.arc(975,S-80,h.on?54:62,0,7);x.fill();
 x.fillStyle=deep;x.beginPath();x.moveTo(h.sx,S-216);x.lineTo(h.sx+26,S-166);x.lineTo(h.sx-26,S-166);x.closePath();x.fill()}
"""+s[b:]
a=s.index("(()=>{const cv=$('#ucv'),ok=()=>U&&U.form==='맞히기'&&U.hit&&!U.hit.done,X=e=>");b=s.index("function uFrame(p){const cv=$('#ucv');")
s=s[:a]+"""(()=>{const P=new Map(),ok=()=>U&&U.form==='맞히기'&&U.hit&&!U.hit.done,xy=(cv,e)=>{const r=cv.getBoundingClientRect();return [(e.clientX-r.left)/r.width*1080,(e.clientY-r.top)/r.width*1080]},cl=v=>Math.max(40,Math.min(1040,v));
 document.addEventListener('pointerdown',e=>{const cv=e.target.closest&&e.target.closest('canvas.umir,#ucv');if(!cv||!ok())return;const h=U.hit,[X,Y]=xy(cv,e),f=Math.hypot(X-975,Y-1000)<125;
  if(f){h.on=1;h.last=-9}else h.sx=cl(X);P.set(e.pointerId,{cv,f});try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault();uHitLoop()});
 document.addEventListener('pointermove',e=>{const q=P.get(e.pointerId);if(q&&!q.f&&ok())U.hit.sx=cl(xy(q.cv,e)[0])});
 const end=e=>{const q=P.get(e.pointerId);if(!q)return;P.delete(e.pointerId);if(q.f&&U&&U.hit&&![...P.values()].some(v=>v.f))U.hit.on=0};
 document.addEventListener('pointerup',end);document.addEventListener('pointercancel',end)})();
"""+s[b:]
once("else if(U.form==='맞히기'&&U.hit&&!U.hit.done){U.hit.on=1;U.hit.sx=X(a);uHitLoop()}else return;","else return;")
once("if(U.form==='맞히기'){if(U.hit)U.hit.sx=X(a);return}if(U.form!=='문지르기')return;const x=a*540","if(U.form!=='문지르기')return;const x=a*540")
once("if(U.form==='맞히기'){if(U.hit)U.hit.on=0;return}if(U.form!=='문지르기')return;uFrame(1);gRub();const u=U","if(U.form!=='문지르기')return;uFrame(1);gRub();const u=U")
# 보관: 도면 보기 · 청사진 보기
once('<button id="wplanb" class="planb" type="button" aria-label="도면 열기"><canvas id="planmini" width="1200" height="300"></canvas><span class="plr"><b>도면</b><span id="plann"></span></span></button>',
     '<div id="wplanb" class="planb"><canvas id="planmini" width="1200" height="300"></canvas><p class="plr"><span class="plb"><button type="button" data-pl="0">도면 보기</button><button type="button" data-pl="1">청사진 보기</button></span><span id="plann"></span></p></div>')
once("const pics=await Promise.all(L.cells.map(c=>{const t=c.it&&tn(c.it.made||c.it.raw);","const pics=await Promise.all(L.cells.map(c=>{const t=planPics&&c.it&&tn(c.it.made||c.it.raw);")
once("function openPlan(){logE('plan');","let planPics=1;\nfunction openPlan(){logE('plan');")
# 모양
once("#ucv.rub{touch-action:none;cursor:crosshair}","""#ucv.rub{touch-action:none;cursor:crosshair}
/* 3.34 대문 과정 칸 · 보관 도면 단추 · 아래 단추는 맨 아래에 얇게 · 바닥글 여백 절반 */
.gfour{display:grid;grid-template-columns:1fr 1fr;gap:4px 10px;margin-top:6px}.gfour .gt{margin-bottom:12px}.gfour img{aspect-ratio:1/1;object-fit:cover}
.planb .plr{margin:0}.planb .plb{display:flex;gap:22px}.planb .plb button{font:500 12px/1 "IBM Plex Sans KR",sans-serif!important;letter-spacing:.16em;color:#fff!important;background:none!important;padding:10px 0!important;min-height:40px;display:flex;align-items:center;gap:7px}.planb .plb button:first-child::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sig)}
.pager{left:0!important;right:0!important;bottom:0!important;transform:none!important;border-radius:0!important;justify-content:center;gap:30px!important;padding:0 0 env(safe-area-inset-bottom,0px)!important;background:var(--plane)!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}.pager button{height:38px!important}
main.wrap{padding-bottom:28px!important}
.sitefoot{margin-top:34px!important;padding:16px 20px 54px!important;line-height:1.6!important}.sitefoot .fl{margin-bottom:6px!important}.sitefoot .fc{margin-top:8px!important}""")
p.write_text(s,encoding='utf-8');print('ok')
# (뒤에 손으로 더함) function closePlan 앞에: $('#wplanb').onclick=e=>{const b=e.target.closest('[data-pl]');planPics=b?+b.dataset.pl:1;openPlan()};
