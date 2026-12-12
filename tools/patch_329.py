# 3.29 (12/12): 맞히기(갤러그 변형) — 사진이 연필 조각으로 떠 있고, 맞힌 조각만 제자리에 붙어 한 장이 된다 · 보관 카드에 이야기 · 곳 · 펜 선/맞히기 단추
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
once("'다가가기','문지르기'];\nconst VIDF","'다가가기','문지르기','맞히기'];\nconst VIDF")
once("['그림자','shadow','그림자'],","['그림자','shadow','그림자'],['맞히기','hit','맞히기'],")
once("if(['펜 선','반반','설계도','돋보기','다가가기','문지르기'].includes(form))","if(['펜 선','반반','설계도','돋보기','다가가기','문지르기','맞히기'].includes(form))")
once("cv.classList.toggle('rub',U.form==='문지르기');","cv.classList.toggle('rub',U.form==='문지르기'||(U.form==='맞히기'&&!!U.hit&&!U.hit.done));")
once(" else if(form==='문지르기'){uRubDraw(x,W,S,PAPER)}\n"," else if(form==='문지르기'){uRubDraw(x,W,S,PAPER)}\n else if(form==='맞히기'){uHitDraw(x,W,S,PAPER,deep,sig)}\n")
GAME=r'''/* 맞히기(3.29, 갤러그 변형): 사진이 연필 조각 16장으로 떠다닌다. 손을 대면 아래 촉이 따라오며 노란 점을 쏜다. 맞은 조각만 제자리에 붙는다. 점은 24개 — 못 맞힌 자리는 빈 종이로 남고, 그 상태가 저장 · 공유할 그림 */
function uHitInit(){const E=U.edges,deep=(getComputedStyle(document.documentElement).getPropertyValue('--deep').trim()||'#0B3A8C'),R=parseInt(deep.slice(1,3),16),G=parseInt(deep.slice(3,5),16),B=parseInt(deep.slice(5,7),16);
 const g=document.createElement('canvas');g.width=g.height=540;const gx=g.getContext('2d');uCover(gx,U.ims[0],0,0,540,540);const src=gx.getImageData(0,0,540,540).data,L=gx.createImageData(540,540),d=L.data;
 for(let i=0;i<540*540;i++){const lum=(src[i*4]*.3+src[i*4+1]*.59+src[i*4+2]*.11)/255,e=Math.min(1,E.m[i]/(E.s*1.4)),v=Math.min(1,(.5*e+.8*Math.pow(1-lum,1.6))*(.55+Math.random()*.6));d[i*4]=R;d[i*4+1]=G;d[i*4+2]=B;d[i*4+3]=v*255}
 gx.putImageData(L,0,0);const P=[];for(let r=0;r<4;r++)for(let c=0;c<4;c++)P.push({c,r,st:0,t:0,from:null});
 U.hit={L:g,P,shots:24,B:[],sx:540,on:0,clock:0,last:0,done:0,run:0,demo:1}}
function uHitPos(h,p){const n=h.P.filter(q=>q.st===0).length,k=1+(16-n)*.05,t=h.clock;return [540+(p.c-1.5)*150+Math.sin(t*1.05*k+p.r*.9)*175,150+p.r*128+Math.sin(t*.8+p.c*1.3)*14]}
function uHitStep(dt,S){const h=U.hit;if(!h||h.done)return;h.clock+=dt;const T=h.clock;
 /* 처음 한 발은 저절로 — 말 없이 「이렇게 한다」를 알린다(점을 쓰지 않는다) */
 if(h.demo&&T>.7){h.demo=0;const p=h.P[13],q=uHitPos(h,p);h.sx=q[0];h.B.push({x:q[0],y:S-110,free:1})}
 if(h.on&&h.shots>0&&T-h.last>.3){h.last=T;h.shots--;h.B.push({x:h.sx,y:S-110})}
 for(const b of h.B){b.y-=1500*dt;for(const p of h.P){if(p.st!==0)continue;const [fx,fy]=uHitPos(h,p);if(Math.abs(b.x-fx)<60&&Math.abs(b.y-fy)<60){p.st=1;p.t=T;p.from=[fx,fy];b.y=-99;break}}}
 h.B=h.B.filter(b=>b.y>-20);for(const p of h.P)if(p.st===1&&T-p.t>.38)p.st=2;
 const fly=h.P.some(p=>p.st===0),mid=h.P.some(p=>p.st===1);if(!mid&&(!fly||(h.shots<=0&&!h.B.length)))h.done=1}
function uHitDraw(x,W,S,PAPER,deep,sig){x.fillStyle=PAPER;x.fillRect(0,0,W,S);if(!U.hit)uHitInit();const h=U.hit,C=W/4,ez=t=>t<0?0:t>1?1:t*t*(3-2*t);
 const frag=(p,X,Y,w)=>x.drawImage(h.L,p.c*135,p.r*135,135,135,X,Y,w,w);
 for(const p of h.P)if(p.st===2)frag(p,p.c*C,p.r*C,C);
 for(const p of h.P)if(p.st===1){const q=ez((h.clock-p.t)/.38),w=112+(C-112)*q,cx=p.from[0]+(p.c*C+C/2-p.from[0])*q,cy=p.from[1]+(p.r*C+C/2-p.from[1])*q;frag(p,cx-w/2,cy-w/2,w)}
 if(h.done)return;
 for(const p of h.P)if(p.st===0){const [fx,fy]=uHitPos(h,p);x.save();x.shadowColor='rgba(11,58,140,.22)';x.shadowBlur=14;x.shadowOffsetY=4;x.fillStyle='#FFFFFF';x.fillRect(fx-56,fy-56,112,112);x.restore();frag(p,fx-56,fy-56,112)}
 x.fillStyle=sig;for(const b of h.B){x.beginPath();x.arc(b.x,b.y,8,0,7);x.fill()}
 for(let i=0;i<h.shots;i++){x.beginPath();x.arc(44+i*17,S-26,3.5,0,7);x.fill()}
 x.fillStyle=deep;x.beginPath();x.moveTo(h.sx,S-104);x.lineTo(h.sx+24,S-56);x.lineTo(h.sx-24,S-56);x.closePath();x.fill()}
function uHitLoop(){const u=U;if(!u||u.form!=='맞히기'||!u.hit||u.hit.done||u.hit.run||$('#playv').hidden)return;u.hit.run=1;let pt=performance.now();
 const f=n=>{const h=u.hit;if(U!==u||$('#playv').hidden){h.run=0;h.on=0;return}uHitStep(Math.max(0,Math.min(.05,(n-pt)/1000)),1080);pt=n;uFrame(1);
  if(h.done){h.run=0;const k=h.P.filter(p=>p.st===2).length;logE('hit',{n:k});$('#ucv').toBlob(b=>{if(U===u)u.blob=b},'image/jpeg',.92);return}requestAnimationFrame(f)};requestAnimationFrame(f)}
(()=>{const cv=$('#ucv'),ok=()=>U&&U.form==='맞히기'&&U.hit&&!U.hit.done,X=e=>{const r=cv.getBoundingClientRect();return Math.max(40,Math.min(1040,(e.clientX-r.left)/r.width*1080))};
 cv.addEventListener('pointerdown',e=>{if(!ok())return;U.hit.on=1;U.hit.sx=X(e);try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault();uHitLoop()});
 cv.addEventListener('pointermove',e=>{if(ok()&&U.hit.on)U.hit.sx=X(e)});const end=()=>{if(U&&U.hit)U.hit.on=0};cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end)})();
'''
once("function uFrame(p){const cv=$('#ucv');",GAME+"function uFrame(p){const cv=$('#ucv');")
# 던진 뒤 · 화면에 돌아왔을 때 · 아홉 칸에서 다시 골랐을 때 놀이가 돈다
once("uButtons(true);$('#usave').querySelector('.t').textContent=U.vid&&U.blob?'영상 저장':'저장';uAdd()}","uButtons(true);$('#usave').querySelector('.t').textContent=U.vid&&U.blob?'영상 저장':'저장';uAdd();uHitLoop()}")
once("if(v==='relay')setTimeout(fitRelay,0);","if(v==='relay')setTimeout(fitRelay,0);if(v==='play')setTimeout(uHitLoop,0);")
once("[U.tone,U.form,uMat(U.items)][k]);uRoll()})}","[U.tone,U.form,uMat(U.items)][k]);uRoll();uHitLoop()})}")
# 보관 카드: 이야기 · 곳 · 그 사진으로 바로 과정
once("${x.w&&x.w.note?`<dt>메모</dt><dd>${esc(x.w.note)}</dd>`:''}","${x.w&&x.w.place&&x.w.kind!=='프로그램'?`<dt>곳</dt><dd>${esc(x.w.place)}</dd>`:''}${x.w&&x.w.note?`<dt>메모</dt><dd>${esc(x.w.note)}</dd>`:''}")
once("</dl>\n <div class=\"lab\" style=\"margin-top:14px\">닿은 것</div>","</dl>${x.w&&x.w.story?`<p class=\"cstory\">${esc(x.w.story)}</p>`:''}${uPool().some(y=>y.id===x.id)&&!uMine?`<p class=\"acts cgo\"><button class=\"bt\" data-go=\"펜 선\"><span class=\"t\">펜 선</span></button><button class=\"bt\" data-go=\"맞히기\"><span class=\"t\">맞히기</span></button></p>`:''}\n <div class=\"lab\" style=\"margin-top:14px\">닿은 것</div>")
once("$('#card').onclick=async e=>{","$('#card').onclick=async e=>{const cg=e.target.closest('[data-go]');if(cg){const id=cardId;logE('cardgo',{f:cg.dataset.go});uAuto=1;go('play');uThrow(cg.dataset.go,id);return}")
once("#ucv.rub{touch-action:none;cursor:crosshair}","#ucv.rub{touch-action:none;cursor:crosshair}\n.cstory{font:15.5px/34px \"Gowun Batang\",serif;margin:0;white-space:pre-line}.cgo{margin:10px 0 22px}")
p.write_text(s,encoding='utf-8');print('ok')
