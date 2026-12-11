# tu:na 3.23 — 대문 · 내 사진으로 · 퍼가기 · 도면 입구 · 단추 위계 · 가벼워지기
# 쓰는 법: python3 patch_323.py /home/claude/app/index.html
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
n0 = len(s)

def R(a, b, count=1):
    global s
    assert a in s, ('없음: ' + a[:70])
    s = s.replace(a, b, count)

# ── 1. 가벼워지기: 로고 그림이 두 번 들어 있다(각 138KB). 한 번만 두고 머리 로고는 그걸 빌려 쓴다
uris = re.findall(r'data:image/png;base64,[A-Za-z0-9+/=]{100000,}', s)
if len(uris) == 2 and uris[0] == uris[1]:
    blank = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
    i = s.find(uris[0]); s = s[:i] + blank + s[i + len(uris[0]):]
    R("TREE.addEventListener('load',()=>{", "TREE.addEventListener('load',()=>{try{const m=document.querySelector('.mark img');if(m)m.src=TREE.src}catch(e){}")

# ── 2. 스타일
CSS = r'''<style id="v323">
/* 숨긴 것은 어디서나 숨긴다(PC에서 우연 화면이 다른 화면 아래에 비치던 것) */
[hidden]{display:none!important}
/* 단추 위계: 화면마다 주 단추 하나만 파랑 면. 나머지는 회색, 덜 중요한 것은 글자만 */
.bt.pri{background:var(--deep)!important;color:#fff!important}
.bt.txt{background:none!important;color:var(--sub)!important;padding:8px 4px!important}
label.bt{display:inline-flex;align-items:center;cursor:pointer}
main.wrap{padding-bottom:92px}
/* 대문 */
.gate{margin-top:22px}
.g1{font:400 25px/1.35 "Gowun Batang",serif;margin:0 0 16px;letter-spacing:-.01em;color:var(--ink)}
.gt{display:block;width:100%;padding:0!important;background:none;text-align:left;margin:0 0 16px;break-inside:avoid;min-height:0}
.gt img{display:block;width:100%;height:auto;background:var(--deep)}
.gt em{display:flex;align-items:center;gap:7px;font:500 11px/1 "IBM Plex Sans KR",sans-serif;font-style:normal;letter-spacing:.2em;color:var(--ink);padding:9px 1px 0}
.gt.big{margin:0 -20px 20px;width:calc(100% + 40px)}
.gt.big em{padding-left:21px;font-size:12px}
.gt.big em::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sig)}
.gcols{columns:2;column-gap:10px}
.gfree,.ufree{font:13.5px/1.7 "Gowun Batang",serif;color:var(--sub);margin:16px 0 0}
/* 우연: 내 사진으로 */
#uline{width:100%;border:0;border-bottom:1px solid var(--gray);border-radius:0;background:none;font:16px "Gowun Batang",serif!important;padding:10px 0;margin-top:12px;min-height:44px}
#uline::placeholder{color:var(--gray)}
/* 보관의 입구: 도면 */
.planb{display:block;width:calc(100% + 40px);margin:0 -20px 14px;padding:0!important;background:var(--deep);text-align:left;min-height:0}
.planb canvas{width:100%;height:auto;display:block}
.planb .plr{display:flex;justify-content:space-between;align-items:center;padding:2px 20px 13px;font:500 11px/1 "IBM Plex Sans KR",sans-serif;letter-spacing:.2em;color:#EAF1FB}
.planb .plr b{font-weight:500;display:flex;align-items:center;gap:7px}
.planb .plr b::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sig)}
.planb .plr span{color:#BFD9F2}
/* 파랑 면 안에 파랑을 또 두지 않는다(12/12 「촌스럽다」): 파랑 위에는 사진 · 흰 종이 · 흰 글자만 */
.shelf{background:var(--plane)!important}.shelf:empty{background:none!important}
.shelf>div{background:var(--white)!important}
.wgrid .ph{background:#F5F6F5!important}
.wgrid .ph .tx{color:var(--ink)!important}.wgrid .ph .tx small{color:var(--sub)!important}
.wgrid .next .ph{background:none!important;outline:1px dashed rgba(234,241,251,.5);outline-offset:-1px}
.wgrid .next:active .ph{background:rgba(255,255,255,.1)!important}
.dice b{background:none!important}
@media(min-width:768px){.planb canvas{height:150px}.gcols{columns:3}.gt.big{margin:0 0 20px;width:100%}.gt.big em{padding-left:1px}.planb{width:100%;margin:0 0 14px}}
</style>
</head>'''
R('</head>', CSS)

# ── 3. 화면: 대문 · 우연 · 보관 입구 · 꼬리
R(' <div id="deskv">', ''' <section id="gatev" class="gate" hidden>
  <p class="g1">여기서 이렇게 놀아요.</p>
  <div id="gtiles"></div>
  <p class="gfree">이렇게 나온 것은 표시 없이 마음대로 쓰세요.<br>원본 사진만 빼고.</p>
 </section>
 <div id="deskv">''')

R('<p class="acts"><button id="throw" class="bt"><span class="t">입력.</span></button><button id="usave" class="bt" hidden><span class="t">저장</span></button><button id="ushare" class="bt" hidden><span class="t">공유</span></button>',
  '<input id="uline" placeholder="한 줄 — 없어도 됩니다" maxlength="40" aria-label="사진에 붙일 한 줄" hidden>'
  '<p class="acts"><button id="ushare" class="bt pri" hidden><span class="t">퍼가기</span></button><button id="usave" class="bt" hidden><span class="t">저장</span></button>'
  '<label class="bt pri" id="uminel"><input type="file" id="umine" accept="image/*" hidden><span class="t">내 사진으로</span></label>'
  '<button id="throw" class="bt"><span class="t">입력.</span></button><button id="uback" class="bt txt" hidden><span class="t">참토 사진으로</span></button>')
R('<p class="pnote" id="pnote"></p>', '<p class="ufree" id="ufree" hidden>이렇게 나온 것은 표시 없이 마음대로 쓰세요.<br>원본 사진만 빼고.</p><p class="pnote" id="pnote"></p>')

R('<div class="wside" id="wside">', '<button id="wplanb" class="planb" type="button" aria-label="도면 열기"><canvas id="planmini" width="1200" height="300"></canvas><span class="plr"><b>도면</b><span id="plann"></span></span></button>\n  <div class="wside" id="wside">')
R('<button id="wplan">도면</button>', '')
R('© 2026 tu:na. 사진 · 그림 · 글의 권리는 만든 사람에게 있습니다.', '여기서 나온 결과는 표시 없이 마음대로 써도 됩니다. 원본 사진의 권리는 찍은 사람에게 있습니다. © 2026 tu:na')

# ── 4. 보관: 작은 그림으로 먼저 보여 주기(공개 판) + 도면 입구
R("const th=t=>t&&/^[\\w-]+$/.test(t)?`/_blob/${esc(t)}`:(t&&/^https:\\/\\//.test(t)?esc(t):'');",
  "const th=t=>t&&/^[\\w-]+$/.test(t)?`/_blob/${esc(t)}`:(t&&/^https:\\/\\//.test(t)?esc(t):'');\n"
  "/* 격자 · 도면에는 작은 그림(공개 판 archive/t/)을 쓴다. 없으면 원래 그림 */\n"
  "const tn=t=>window.TUNA_LOCAL&&/^pub-[\\w-]+$/.test(t||'')&&!/-v$/.test(t)?`/archive/t/${t}.jpg`:th(t);")
R("const u=th(wside==='raw'?x.raw:x.made),gh=GH.get(x.id);", "const id0=wside==='raw'?x.raw:x.made,u=tn(id0),u0=th(id0),gh=GH.get(x.id);")
R('<img src="${u}" alt="" loading="lazy">', '''<img src="${u}" alt="" loading="lazy" decoding="async"${u!==u0?` onerror="this.onerror=null;this.src='${u0}'"`:''}>''')
R("const t=c.it&&th(c.it.made||c.it.raw);return t?cyanThumb(t,deep)", "const t=c.it&&tn(c.it.made||c.it.raw);return t?cyanThumb(t,deep)")
R("wtoolsState();autoSort();backfill();", "wtoolsState();autoSort();backfill();planMini();")
R("function openPlan(){", r'''/* 보관 입구의 작은 도면: 방과 칸만 선으로. 사진은 열었을 때 */
function planMini(){const cv=document.getElementById('planmini');if(!cv)return;const W=cv.width,H=cv.height,x=cv.getContext('2d'),cs=getComputedStyle(document.documentElement),deep=cs.getPropertyValue('--deep').trim()||'#0B3A8C',sig=cs.getPropertyValue('--sig').trim()||'#F5C518';
 const items=allWorks().filter(w=>!gone.has(w.id)),L=planLayout(1000,1414,items);x.fillStyle=deep;x.fillRect(0,0,W,H);$('#plann').textContent=items.length?`${items.length}점 · ${L?L.rooms.length:0}칸`:'';if(!L||!L.rooms.length)return;
 const x0=Math.min(...L.rooms.map(r=>r.x)),x1=Math.max(...L.rooms.map(r=>r.x+r.w)),y0=Math.min(...L.rooms.map(r=>r.y)),y1=Math.max(...L.rooms.map(r=>r.y+r.h)),pd=30,kx=(W-2*pd)/(x1-x0),ky=(H-2*pd)/(y1-y0),X=v=>pd+(v-x0)*kx,Y=v=>pd+(v-y0)*ky;
 x.fillStyle='rgba(234,241,251,.2)';for(const c of L.cells){if(c.it)x.fillRect(X(c.x),Y(c.y),c.w*kx,c.h*ky);else{x.save();x.fillStyle=sig;x.beginPath();x.arc(X(c.x+c.w/2),Y(c.y+c.h/2),4.5,0,7);x.fill();x.restore()}}
 x.strokeStyle='rgba(234,241,251,.92)';for(const r of L.rooms){x.lineWidth=3;x.strokeRect(X(r.x),Y(r.y),r.w*kx,r.h*ky);x.lineWidth=1;x.strokeRect(X(r.x)+6,Y(r.y)+6,r.w*kx-12,r.h*ky-12)}}
function openPlan(){''')

# ── 5. 화면 전환: 대문은 공개 판 방문자의 처음 화면
R("const VIEWS=['desk','play','relay','write','works','about'];",
  "const VIEWS=['gate','desk','play','relay','write','works','about'];\n"
  "/* 방문자(공개 판, 주인 기기 아님)에게는 대문이 처음. 주인 · Claude 판은 작업이 처음 */\n"
  "const isVis=()=>!!window.TUNA_LOCAL&&!(window.tunaShared&&window.tunaShared.me);")
R("function go(v,how){if(!VIEWS.includes(v))v='desk';", "function go(v,how){if(!VIEWS.includes(v)||(v==='gate'&&!window.TUNA_LOCAL))v='desk';")
R("$('#deskv').hidden=v!=='desk';$('#relayv').hidden", "$('#gatev').hidden=v!=='gate';if(v==='gate')renderGate();$('#deskv').hidden=v!=='desk';$('#relayv').hidden")
R("if(v==='relay')setTimeout(fitRelay,0);pagerState()}", "if(v==='relay')setTimeout(fitRelay,0);if(v==='play'&&window.TUNA_LOCAL&&!U&&!uAuto){uAuto=1;const f=uWant;uWant='';uFirst(f,0)}pagerState()}")
R("$('#pgh').onclick=()=>go('desk');", "$('#pgh').onclick=()=>go(isVis()?'gate':'desk');")
R("go(VIEWS.includes(h)?h:'desk','init')},0);", "go(VIEWS.includes(h)?h:(isVis()?'gate':'desk'),'init')},0);")

# ── 6. 우연: 형식 지정 · 내 사진 · 한 줄 · 한 번뿐인 기록(날짜 · 시각)
R("let U=null,uJob=0;", r'''let U=null,uJob=0,uMine=null,uAuto=0,uWant='';
/* 글이 화면 안에 들어가는 형식 — 내 사진에 한 줄이 없으면 고르지 않는다 */
const TXTF=['대사','글','원고지','공식','표'];
/* 원본이 거의 그대로 보이는 형식 — 참토 사진(나눠 주는 재료)에는 쓰지 않는다. 내 사진에는 쓴다 */
const NEARF=['거울','대사','색 견본','글'];
const uForms=()=>{let F=FORMS;if(uMine&&!$('#uline').value.trim())F=F.filter(f=>!TXTF.includes(f));if(!uMine&&window.TUNA_LOCAL)F=F.filter(f=>!NEARF.includes(f));return F};
/* 처음 들어오면 한 번은 저절로: 보관이 아직 안 왔으면 조금 기다린다 */
function uFirst(form,k){if(U)return;if(!uPool().length){if(k<12)setTimeout(()=>uFirst(form,k+1),400);return}uThrow(form)}
/* 대문: 과정마다 결과 한 장. 누르면 그 과정이 바로 돈다. 과정이 늘면 여기에 한 줄 */
const GATE=[['우연','uyeon',''],['펜 선','pen','펜 선'],['청사진','cyan','청사진'],['도면','plan','@plan'],['잇기','relay','@relay'],['설계도','draft','설계도'],['망점','dot','망점'],['지층','strata','지층'],['반반','half','반반'],['조각보','patch','조각보'],['돋보기','lens','돋보기'],['엽서','card','엽서'],['그림자','shadow','그림자']];
function renderGate(){const box=$('#gtiles');if(box.dataset.d===key(new Date()))return;box.dataset.d=key(new Date());const d=new Date(),k=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5)%GATE.length,a=[...GATE.slice(k),...GATE.slice(0,k)];
 const tile=(g,big)=>`<button class="gt${big?' big':''}" data-g="${GATE.indexOf(g)}" aria-label="${esc(g[0])}"><img src="/gate/${g[1]}.jpg" alt="" width="720" height="${g[2]==='@plan'?1018:g[2]==='@relay'?962:720}" ${big?'':'loading="lazy" '}decoding="async"><em>${esc(g[0])}</em></button>`;
 box.innerHTML=tile(a[0],true)+`<div class="gcols">${a.slice(1).map(g=>tile(g,false)).join('')}</div>`}
$('#gtiles').onclick=e=>{const b=e.target.closest('[data-g]');if(!b)return;const g=GATE[+b.dataset.g];logE('gate',{g:g[0]});if(g[2]==='@plan'){go('works');setTimeout(openPlan,60);return}if(g[2]==='@relay'){go('relay');return}
 if($('#playv').hidden){if(U||uAuto){go('play');uThrow(g[2])}else{uWant=g[2];go('play')}}};
$('#umine').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;const im=await loadIm(URL.createObjectURL(f));if(!im){$('#pnote').textContent='사진을 열지 못했습니다.';return}
 uMine={id:'mine',title:'내 사진',subj:'',_im:im};$('#uline').hidden=false;$('#uback').hidden=false;logE('mine');uThrow()};
$('#uback').onclick=()=>{uMine=null;$('#uline').hidden=true;$('#uline').value='';$('#uback').hidden=true;uThrow()};
$('#uline').onchange=async()=>{if(!U||!U.mine)return;const v=$('#uline').value.trim();U.txt={line:v,sub:'',cap:''};uFrame(1);if(!U.vid)U.blob=await new Promise(r=>$('#ucv').toBlob(r,'image/jpeg',.92))};''')

# 공개 판에서 나눠 주는 재료: 참토가 찍은 풍경 · 물건 · 공간 · 음식만. 사람 · 책 표지 · 작업물(POP 등)은 재료로 쓰지 않는다
R("function uPool(){return allWorks()", "const uFree=x=>!(window.TUNA_LOCAL&&x.w&&(x.w.free===0||x.w.kind!=='사진'||['사람','책'].includes(x.w.cat)));\nfunction uPool(){if(uMine)return [uMine];return allWorks().filter(uFree)")
R("async function uThink(tone,form,items){", "async function uThink(tone,form,items){if(items[0]&&items[0]._im){const v=$('#uline').value.trim();return {line:v,sub:'',cap:''}}")
R("$('#throw').onclick=async()=>{const pool=uPool();if(!pool.length){$('#pnote').textContent='보관에 사진이 아직 없습니다.';return}",
  "async function uThrow(force,only){const pool=only?uPool().filter(x=>x.id===only):uPool();if(!pool.length){$('#pnote').textContent='보관에 사진이 아직 없습니다.';return}")
R("form=wpick(FORMS,LK.form);", "FS=uForms(),form=force&&FS.includes(force)?force:wpick(FS,LK.form);")
R("Promise.all(items.map(i=>loadIm(th(i.raw||i.made)||th(i.made))))", "Promise.all(items.map(i=>i._im?Promise.resolve(i._im):loadIm(th(i.raw||i.made)||th(i.made))))")
R("U={tone,form,items,ims:ims.filter(Boolean),txt,n:Math.floor(Math.random()*90)+1,blob:null,vid:VIDF.includes(form)};",
  "U={tone,form,items,ims:ims.filter(Boolean),txt,n:Math.floor(Math.random()*90)+1,blob:null,vid:VIDF.includes(form),mine:!!items[0]._im,at:new Date()};")
R("$('#usave').querySelector('.t').textContent=U.vid&&U.blob?'영상 저장':'저장';uAdd()};",
  "$('#usave').querySelector('.t').textContent=U.vid&&U.blob?'영상 저장':'저장';uAdd()}\n$('#throw').onclick=()=>uThrow();")
# 결과가 나오면 주 단추는 퍼가기, 「입력.」은 「다시.」
R("function uButtons(on){if(on)$('#playv').classList.add('has');",
  "function uButtons(on){if(on){$('#playv').classList.add('has');$('#throw').querySelector('.t').textContent='다시.';$('#uminel').classList.remove('pri')}$('#ufree').hidden=!on;")
# 아래 띠: 날짜 · 시각(한 번뿐) + 돌아올 주소. 내 사진이면 재료 이름을 적지 않는다
R(" const cap=textIn?title:line,meta=textIn?yy(key(new Date())):`${yy(key(new Date()))}  ·  ${title}`;",
  " const dt=U.at||new Date(),hm=`${String(dt.getHours()).padStart(2,'0')}:${String(dt.getMinutes()).padStart(2,'0')}`,site='  ·  tunaplan.github.io';\n"
  " const cap=U.mine?((textIn||!line)?`${tone} · ${form}`:line):(textIn?title:line),meta=(U.mine?`${yy(key(dt))} ${hm}`:textIn?`${yy(key(dt))} ${hm}`:`${yy(key(dt))} ${hm}  ·  ${title}`)+site;")
# 퍼가기 글: 내 사진이면 내 말만. tu:na를 억지로 붙이지 않는다
R("const cap=[U.txt.cap||U.txt.line.replace('\\n',' '),'tu:na',...(U.vid&&U.music?[`Music: ${MUS[U.music]} (Uppbeat)`]:[])].join('\\n');",
  "const cap=[U.txt.cap||U.txt.line.replace('\\n',' '),U.mine?'':'tu:na',...(U.vid&&U.music?[`Music: ${MUS[U.music]} (Uppbeat)`]:[])].filter(Boolean).join('\\n');")
R("msg('공유했습니다. 글은 복사해 두었습니다.')", "msg('보냈습니다. 글은 복사해 두었습니다.')")
# 작업 화면의 주 단추
R("$('#insta').onclick=async()=>{", "$('#insta').classList.add('pri');\n$('#insta').onclick=async()=>{")
# 점검 · 대문 그림 만들기용 고리
R("$('#throw').onclick=()=>uThrow();", "$('#throw').onclick=()=>uThrow();\nwindow.__tuna={uThrow,get U(){return U},uPool,openPlan,drawPlan};")


# ── 7. 약점 없애기
# (가) 방문자 화면 덜어내기: 사진첩 · 취향 메모 · 계정 설정 · 계정 고르기는 주인에게만
R("go(VIEWS.includes(h)?h:(isVis()?'gate':'desk'),'init')},0);", "document.body.classList.toggle('vis',isVis());go(VIEWS.includes(h)?h:(isVis()?'gate':'desk'),'init')},0);")
R('</style>\n</head>', 'body.vis .gridsec,body.vis .learn,body.vis #kit,body.vis .acct,body.vis #ukeep,body.vis #wprog,body.vis #wpick{display:none!important}\n</style>\n</head>')
# (나) 인스타에 못 올리는 영상(webm)이면 퍼갈 때는 마지막 장면 사진으로
R("const f=new File([U.blob],uName(),{type:U.blob.type});if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f],text:cap});msg(",
  "let sb=U.blob;if(/webm/.test(sb.type)){uFrame(1);sb=await new Promise(r=>$('#ucv').toBlob(r,'image/jpeg',.92))}const f=new File([sb],uName().replace(/\\.webm$/,'.jpg'),{type:sb.type});if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f],text:cap});msg(")
# (다) 증거: 대문에서 무엇을 골랐는지, 내 사진으로 몇 번 했는지 주인 기록에 보이게
R("${row('내려받고 나눈 것',list(got))}", "${row('대문에서 고른 것',list(tally(EV.filter(e=>e.t==='gate'),e=>e.g).slice(0,5)))}${row('내 사진으로',(n=>n?`<i>${n}</i>`:'')(EV.filter(e=>e.t==='mine').length))}${row('내려받고 나눈 것',list(got))}")

# (라) 단어: 한 문장은 어디서나 같게
R('<span>보는 것을 그려 주는 손</span>', '<span>보는 것을 그리는 손</span>')
open(p, 'w', encoding='utf-8').write(s)
print('ok', n0, '→', len(s))
