# 3.28 (12/12): 사진을 종이 · 카드에 올린 형식과 글만 있는 형식 빼기 · 우연에서 형식 고르기 빼기 · 대문을 두 판 모두 처음 화면 · 주사위 점 자리 · 사진 한 장으로 영상 만들지 않기
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# 1 형식
once("const FORMS=['청사진','설계도','망점','펜 선','반반','스톱모션','공식','원고지','글','대사','격자','엽서','지층','하루 시계','표','색 견본','표본','돋보기','조각보','그림자','점','두 장','거울','다가가기','문지르기'];",
     "/* 3.28: 사진을 종이 · 카드에 그대로 올린 것(엽서 · 표 · 표본 · 하루 시계 · 색 견본 · 글 · 대사)과 글만 있는 것(공식 · 원고지)은 뺐다. 그리는 법은 uFrame에 남아 있다 */\nconst FORMS=['청사진','설계도','망점','펜 선','반반','스톱모션','격자','지층','돋보기','조각보','그림자','점','두 장','거울','다가가기','문지르기'];")
once("['돋보기','lens','돋보기'],['엽서','card','엽서'],","['돋보기','lens','돋보기'],")
once("const VIDF=['설계도','펜 선','반반','스톱모션','원고지','점','다가가기'];","const VIDF=['설계도','펜 선','반반','스톱모션','점','다가가기'];")
# 2 우연에서 형식 고르기 빼기
once("""$('#dice').onclick=e=>{if(!e.target.closest('[data-a=form]'))return;const f=$('#uforms');f.hidden=!f.hidden;if(!f.hidden)f.innerHTML=uForms().map(x=>`<button data-f="${esc(x)}">${esc(x)}</button>`).join('')};
$('#uforms').onclick=e=>{const b=e.target.closest('[data-f]');if(!b)return;$('#uforms').hidden=true;uThrow(b.dataset.f)};
""","")
once('  <div class="uforms" id="uforms" hidden></div>\n','')
# 3 주사위 재료 칸: 잘린 단어 · 혼자 남는 + 없이
once("function uButtons(on){","const uMat=items=>{const t=String(items[0].title||'무제');if(t.length<=11)return t;const c=t.slice(0,11),k=c.lastIndexOf(' ');return k>3?c.slice(0,k):c.slice(0,10)};\nfunction uButtons(on){")
once("const fin=[tone,form,items.map(i=>i.title||'무제').join(' + ').slice(0,14)]","const fin=[tone,form,uMat(items)]")
once("d.textContent=[U.tone,U.form,U.items.map(i=>i.title||'무제').join(' + ').slice(0,14)][k]","d.textContent=[U.tone,U.form,uMat(U.items)][k]")
once(".dice b.on::after{content:\"\";position:absolute;width:5px;height:5px;border-radius:50%;background:var(--sig);margin-top:44px}",
     ".dice b.on::after{content:\"\";position:absolute;left:calc(50% - 2.5px);bottom:11px;width:5px;height:5px;border-radius:50%;background:var(--sig)}")
once(".dice b{font-size:18px!important;text-align:center;padding:0 6px;line-height:1.3}",".dice b{font-size:18px!important;text-align:center;padding:10px 6px 24px;line-height:1.3;word-break:keep-all;text-wrap:balance}")
# 4 대문: 두 판 모두 처음 화면
once("if(!VIEWS.includes(v)||(v==='gate'&&!window.TUNA_LOCAL))v='desk';","if(!VIEWS.includes(v))v='gate';")
once("$('#pgh').onclick=()=>go(window.TUNA_LOCAL?'gate':'desk');","$('#pgh').onclick=()=>go('gate');")
once("go(VIEWS.includes(h)?h:(window.TUNA_LOCAL?'gate':'desk'),'init')","go(VIEWS.includes(h)?h:'gate','init')")
once("if(v==='play'&&window.TUNA_LOCAL&&!U&&!uAuto)","if(v==='play'&&(window.TUNA_LOCAL||uWant)&&!U&&!uAuto)")
once('<img src="/gate/${g[1]}.jpg"','<img src="${GP}${g[1]}.jpg"')
once("function renderGate(){","/* 대문 그림: 공개 판은 제자리, Claude 판은 공개 저장소 것을 받아 온다 */\nconst GP=window.TUNA_LOCAL?'/gate/':'https://cdn.jsdelivr.net/gh/tunaplan/tunaplan.github.io@main/gate/';\nfunction renderGate(){")
# 5 사진 한 장은 영상으로 만들지 않는다(움직임 없는 영상). 9:16은 그림으로 저장
once("async function record(my){video=null;const btn=$('#sv');btn.disabled=true;btn.firstChild.textContent='만드는 중';$('#vtag').textContent='릴스 9:16';",
     "async function record(my){video=null;const btn=$('#sv');if(!isVid){paint(1);btn.disabled=false;btn.firstChild.textContent='저장';$('#vtag').textContent='스토리 9:16';$('#bar').style.width='0';return}\n btn.disabled=true;btn.firstChild.textContent='만드는 중';$('#vtag').textContent='릴스 9:16';")
once("$('#sv').onclick=()=>video&&save(video.blob,fname('릴스.'+video.ext));","$('#sv').onclick=()=>{if(video)return save(video.blob,fname('릴스.'+video.ext));if(!isVid){paint(1);cs.toBlob(b=>save(b,fname('스토리.png')),'image/png')}};")
p.write_text(s,encoding='utf-8');print('ok',len(s))
