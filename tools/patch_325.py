# tu:na 3.25 — 문지르기(에른스트의 프로타주): 손이 지나간 곳만 드러난다
# 쓰는 법: python3 tools/patch_325.py <원본 index.html>
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def R(a, b):
    global s
    assert a in s, '없음: ' + a[:60]; s = s.replace(a, b, 1)

# 1) 형식 목록 · 대문에 한 줄씩
R("'거울','다가가기'];", "'거울','다가가기','문지르기'];")
R("['그림자','shadow','그림자']]", "['그림자','shadow','그림자'],['문지르기','rub','문지르기']]")
# 2) 가장자리(결) 계산이 필요한 형식에 더함
R("if(['펜 선','반반','설계도','돋보기','다가가기'].includes(form))U.edges=uEdges(U.ims[0]);", "if(['펜 선','반반','설계도','돋보기','다가가기','문지르기'].includes(form))U.edges=uEdges(U.ims[0]);")
# 3) 그리는 법
R("function uFrame(p){", r'''/* 문지르기: 종이 밑에 사진이 깔려 있다. 손이 지나간 곳만 그 결이 파란 연필처럼 묻어난다.
   rubL = 드러날 것(가장자리 + 어두운 곳, 연필 입자), rubM = 손이 지나간 자리(겹칠수록 진해짐) */
function uRubInit(){const E=U.edges,deep=(getComputedStyle(document.documentElement).getPropertyValue('--deep').trim()||'#0B3A8C'),R=parseInt(deep.slice(1,3),16),G=parseInt(deep.slice(3,5),16),B=parseInt(deep.slice(5,7),16);
 const g=document.createElement('canvas');g.width=g.height=540;const gx=g.getContext('2d');uCover(gx,U.ims[0],0,0,540,540);const src=gx.getImageData(0,0,540,540).data,L=gx.createImageData(540,540),d=L.data;
 for(let i=0;i<540*540;i++){const lum=(src[i*4]*.3+src[i*4+1]*.59+src[i*4+2]*.11)/255,e=Math.min(1,E.m[i]/(E.s*1.4)),v=Math.min(1,(.5*e+.8*Math.pow(1-lum,1.6))*(.55+Math.random()*.6));d[i*4]=R;d[i*4+1]=G;d[i*4+2]=B;d[i*4+3]=v*255}
 gx.putImageData(L,0,0);U.rubL=g;U.rubM=document.createElement('canvas');U.rubM.width=U.rubM.height=540;U.rubT=document.createElement('canvas');U.rubT.width=U.rubT.height=540;
 /* 누가 먼저 조금 문질러 둔 자리 — 말 없이 「여기를 문지른다」를 알린다 */
 const [fx,fy]=uFocus(E);let x=Math.min(500,fx*540+110),y=Math.max(30,fy*540-70);for(let k=0;k<22;k++){const nx=Math.max(20,Math.min(520,x+(k%2?220:-220)+(Math.random()-.5)*30)),ny=y+8+(Math.random()-.5)*5;uRubStroke(x,y,nx,ny);x=nx;y=ny}}
function uRubStroke(x0,y0,x1,y1){const c=U.rubM.getContext('2d');c.lineCap='round';c.strokeStyle='rgba(0,0,0,.22)';const n=Math.max(1,Math.round(Math.hypot(x1-x0,y1-y0)/7));
 for(let i=0;i<n;i++){const t=i/n,px=x0+(x1-x0)*t,py=y0+(y1-y0)*t,a=-.9+(Math.random()-.5)*.5,l=12+Math.random()*16;c.lineWidth=5+Math.random()*7;c.beginPath();c.moveTo(px-Math.cos(a)*l,py-Math.sin(a)*l);c.lineTo(px+Math.cos(a)*l,py+Math.sin(a)*l);c.stroke()}}
function uRubDraw(x,W,S,PAPER){x.fillStyle=PAPER;x.fillRect(0,0,W,S);if(!U.rubM)uRubInit();const t=U.rubT.getContext('2d');t.globalCompositeOperation='source-over';t.clearRect(0,0,540,540);t.drawImage(U.rubM,0,0);t.globalCompositeOperation='source-in';t.drawImage(U.rubL,0,0);x.drawImage(U.rubT,0,0,W,S)}
function uFrame(p){''')
R(" else if(form==='거울'){", " else if(form==='문지르기'){uRubDraw(x,W,S,PAPER)}\n else if(form==='거울'){")
R("function uFrame(p){const cv=$('#ucv'),", "function uFrame(p){const cv=$('#ucv');cv.classList.toggle('rub',U.form==='문지르기');const ")
# 4) 손가락 · 마우스
R("$('#throw').onclick=()=>uThrow();", r'''$('#throw').onclick=()=>uThrow();
/* 문지르기: 결과 그림 위를 손으로 문지른다. 손을 떼면 그 상태가 저장 · 공유할 그림이 된다 */
(()=>{const cv=$('#ucv');let on=false,px=0,py=0,raf=0;const pos=e=>{const r=cv.getBoundingClientRect();return [(e.clientX-r.left)/r.width*540,(e.clientY-r.top)/r.height*675]};
 cv.addEventListener('pointerdown',e=>{if(!U||U.form!=='문지르기'||!U.rubM)return;on=true;[px,py]=pos(e);try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault()});
 cv.addEventListener('pointermove',e=>{if(!on)return;const [x,y]=pos(e);uRubStroke(px,py,x,y);px=x;py=y;if(!raf)raf=requestAnimationFrame(()=>{raf=0;uFrame(1)})});
 const end=async()=>{if(!on)return;on=false;uFrame(1);const u=U,b=await new Promise(r=>cv.toBlob(r,'image/jpeg',.92));if(u===U)U.blob=b;if(!u.rubbed){u.rubbed=1;logE('rub')}};
 cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end)})();''')
# 5) 문지르는 동안 화면이 같이 밀리지 않게
R("/* 대문 */", "#ucv.rub{touch-action:none;cursor:crosshair}\n/* 대문 */")
open(p, 'w', encoding='utf-8').write(s); print('ok')
