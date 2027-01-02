/* tu:na — Claude 밖에서 쓰는 판. 기록은 이 기기(브라우저)에만 남는다. AI 기능은 없다. */
(function(){
  const LS='tuna:'; const subs=new Set(); var PUB;
  const read=c=>{let o={};try{o=JSON.parse(localStorage.getItem(LS+c)||'{}')}catch(e){}return c==='works'&&typeof PUB!=='undefined'?Object.assign({},PUB,o):o};
  const write=(c,o)=>{try{localStorage.setItem(LS+c,JSON.stringify(o))}catch(e){console.warn('저장 공간이 가득 찼습니다')}subs.forEach(f=>{try{f(c)}catch(e){}})};
  const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,8);
  const snap=(id,d)=>({id,exists:!!d,data:()=>d?JSON.parse(JSON.stringify(d)):undefined});
  function query(c,field,dir,n){
    const run=()=>{let a=Object.entries(read(c)).map(([id,d])=>({id,d}));if(field)a.sort((x,y)=>{const p=x.d[field],q=y.d[field];return (p>q?1:p<q?-1:0)*(dir==='desc'?-1:1)});if(n)a=a.slice(0,n);return {docs:a.map(x=>snap(x.id,x.d)),size:a.length,empty:!a.length}};
    return {orderBy:(f,d)=>query(c,f,d,n),limit:k=>query(c,field,dir,k),get:async()=>run(),
      onSnapshot(cb){const f=k=>{if(k===c)cb(run())};subs.add(f);setTimeout(()=>cb(run()),0);return()=>subs.delete(f)}};
  }
  const db={
    collection:c=>Object.assign(query(c),{add:async o=>{const id=uid(),all=read(c);all[id]=o;write(c,all);return {id}},doc:id=>db.doc(c+'/'+id)}),
    doc(path){const i=path.lastIndexOf('/'),c=path.slice(0,i),id=path.slice(i+1);return {id,
      get:async()=>snap(id,read(c)[id]),
      set:async(o,opt)=>{const all=read(c);all[id]=opt&&opt.merge?{...(all[id]||{}),...o}:o;write(c,all)},
      update:async o=>{const all=read(c);all[id]={...(all[id]||{}),...o};write(c,all)},
      delete:async()=>{const all=read(c);delete all[id];write(c,all)},
      onSnapshot(cb){const f=k=>{if(k===c)cb(snap(id,read(c)[id]))};subs.add(f);setTimeout(()=>cb(snap(id,read(c)[id])),0);return()=>subs.delete(f)}}}
  };
  const assets={async upload(file){const id='a'+uid();const c=await caches.open('tuna-blobs');await c.put('/_blob/'+id,new Response(file,{headers:{'Content-Type':file.type||'application/octet-stream'}}));return {id,url:'/_blob/'+id}}};
  const downloads={async save({filename,data}){const u=URL.createObjectURL(data);const a=document.createElement('a');a.href=u;a.download=filename||'tuna';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000)}};
  // 참토의 보관(공개): /archive/archive.json — 누구나 보고, 고칠 수는 없다
  PUB={};
  const pub=fetch('/archive/archive.json').then(r=>r.ok?r.json():{}).then(j=>{Object.assign(PUB,j);subs.forEach(f=>{try{f('works')}catch(e){}})}).catch(()=>{});
  const caps={db,assets,downloads};
  const ready=('serviceWorker' in navigator)?navigator.serviceWorker.register('/sw.js').then(()=>navigator.serviceWorker.ready).catch(()=>null):Promise.resolve();
  window.claude={use:name=>ready.then(()=>caps[name]||null)};
  window.TUNA_LOCAL=true;
})();

/* 방문 · 열람 기록: 모두의 것을 모아(supabase tuna_log) 주인 기기에서만 본다.
   주인 기기 표시: 한 번 tunaplan.github.io/#me=나만아는말 로 열기 (말은 Supabase tuna_owner에만 있다) */
(function(){var SB='https://esxwkzsvxlacymduuncw.supabase.co',PK='sb_publishable_nP5mWJBUMS1bJ_sSWAIlow_rBq3FKGy',H={apikey:PK,'Content-Type':'application/json'};
 var m=location.hash.match(/[#&]me=([^&]+)/);if(m){try{localStorage.setItem('tuna-me',decodeURIComponent(m[1]))}catch(e){}history.replaceState(null,'',location.pathname)}
 var me='';try{me=localStorage.getItem('tuna-me')||''}catch(e){}
 window.tunaShared={me:!!me,
  log:function(e){if(me)return;try{var o={};for(var k in e)if(k!=='at'&&typeof e[k]!=='object')o[k]=String(e[k]).slice(0,80);fetch(SB+'/rest/v1/rpc/tuna_log',{method:'POST',keepalive:true,headers:H,body:JSON.stringify({pe:o})}).catch(function(){})}catch(_){}},
  read:function(){return fetch(SB+'/rest/v1/rpc/tuna_seen',{method:'POST',headers:H,body:JSON.stringify({p:me})}).then(function(r){return r.ok?r.json():null})}};
})();
/* 공개 때 local.js 끝에 붙일 것(12/31 06:40 준비, 공개 저장소엔 아직 안 넣음).
   공개 판은 local.js가 window.claude를 먼저 만들어 index.html 안 「local-runtime」 블록이 통째로 쉬므로
   정보 화면 「기록 내려받기 · 불러오기」(#bk)가 숨어 있다. 원본 backup/restore와 같은 규칙으로 여기서 연다:
   책장 · 책 카드 · 카드 사진 · 도면 · 게임 도면 · 메뉴판 · tu:na 기록(tuna:*) · 이달의 필름(IndexedDB tuna-days). */
(function(){
  const KEEP=/^(tuna:|tuna-(bookshelf|bookcard|bkph:|shopplan|game-plan|menu$))/;
  const b64=b=>new Promise(ok=>{const r=new FileReader();r.onload=()=>ok(r.result);r.readAsDataURL(b)});
  const days=()=>new Promise(ok=>{try{const r=indexedDB.open('tuna-days',1);r.onupgradeneeded=()=>r.result.createObjectStore('d');r.onsuccess=()=>ok(r.result);r.onerror=()=>ok(null)}catch(_){ok(null)}});
  async function backup(){const out={app:'tu:na',at:Date.now(),ls:{},days:{}};
    for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(KEEP.test(k))out.ls[k]=localStorage.getItem(k)}
    const d=await days();if(d)await new Promise(ok=>{try{const c=d.transaction('d','readonly').objectStore('d').openCursor(),all=[];c.onsuccess=()=>{const x=c.result;if(!x)return Promise.all(all).then(ok);const v=x.value,k=x.key;all.push((v&&v.b?b64(v.b):Promise.resolve(null)).then(u=>{out.days[k]={...v,b:u}}));x.continue()};c.onerror=()=>ok()}catch(_){ok()}});
    const t=new Date(),f=`tuna-기록-${t.getFullYear()}${String(t.getMonth()+1).padStart(2,'0')}${String(t.getDate()).padStart(2,'0')}.json`;
    const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(out)],{type:'application/json'}));a.download=f;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}
  async function restore(file){const j=JSON.parse(await file.text());if(j.app!=='tu:na')throw new Error('not-tuna');
    for(const[k,v]of Object.entries(j.ls||{})){if(!KEEP.test(k))continue;if(k==='tuna-bookshelf'){let cur=[];try{cur=JSON.parse(localStorage.getItem(k)||'[]')}catch(_){}const ids=new Set(cur.map(c=>c.id));let add=[];try{add=JSON.parse(v||'[]').filter(c=>!ids.has(c.id))}catch(_){}localStorage.setItem(k,JSON.stringify([...cur,...add].slice(0,40)))}else if(localStorage.getItem(k)==null)try{localStorage.setItem(k,v)}catch(_){}}
    if(j.days){const d=await days();if(d)for(const[k,v]of Object.entries(j.days)){const b=v&&v.b?await (await fetch(v.b)).blob():null;await new Promise(ok=>{const t=d.transaction('d','readwrite'),s=t.objectStore('d'),g=s.get(k);g.onsuccess=()=>{if(!g.result)s.put({...v,b},k);};t.oncomplete=ok;t.onerror=ok})}}}
  addEventListener('DOMContentLoaded',()=>{const bk=document.getElementById('bk');if(!bk)return;bk.hidden=false;
    const say=t=>{const n=document.getElementById('insth')||document.getElementById('msg');if(n)n.textContent=t};
    document.getElementById('bkout').onclick=()=>backup().then(()=>say('기록을 내려받았습니다.')).catch(()=>say('내려받지 못했습니다.'));
    document.getElementById('bkin').onchange=e=>{const f=e.target.files[0];if(!f)return;restore(f).then(()=>{say('불러왔습니다. 다시 엽니다.');setTimeout(()=>location.reload(),600)}).catch(()=>say('tu:na 기록 파일이 아닙니다.'))}});
})();
