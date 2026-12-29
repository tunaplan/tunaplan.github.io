/* 튜나문고 공개 판 다리 — Supabase(가게 기록 · 함께 보기) + 브라우저 음성 인식. AI는 없다.
   운영자: /shop/#op 에서 전자우편 로그인 링크(비밀번호 없음). 누가 운영자인지는 Supabase shop_ops 표에만 있다(이 파일 · 주소에는 없다).
   초대자: /shop/#join-guest · join-author · join-vendor · join-part · join-staff — 로그인 없이 역할 행동만.
   가게 기록 쓰기는 운영자만(RLS). 열쇠 · 비밀번호는 여기 없다(publishable 키는 공개용). */
(function(){
 var SB='https://esxwkzsvxlacymduuncw.supabase.co',PK='sb_publishable_nP5mWJBUMS1bJ_sSWAIlow_rBq3FKGy';
 var lib=null,cl=null,ch=null,role=null,uid=null;
 function load(){if(lib)return lib;lib=new Promise(function(ok){var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js';s.onload=function(){try{cl=window.supabase.createClient(SB,PK,{auth:{flowType:'pkce',detectSessionInUrl:true,persistSession:true}});ok(cl)}catch(e){ok(null)}};s.onerror=function(){ok(null)};document.head.appendChild(s)});return lib}
 var who=load().then(function(c){if(!c)return null;return c.auth.getSession().then(function(r){var s=r.data&&r.data.session;if(location.search.indexOf('code=')>=0)history.replaceState(null,'',location.pathname+location.hash);if(!s)return null;uid=s.user.id;return c.rpc('shop_is_op').then(function(x){role=x.data||null;return role})}).catch(function(){return null})});
 /* 운영자 로그인: 주소 #op 일 때만 보인다. 화면에는 캐릭터 이름만 */
 function loginBox(){if(!/#op\b/.test(location.hash))return;who.then(function(r){var d=document.createElement('div');d.id='oplog';d.style.cssText='position:fixed;left:8px;right:8px;bottom:8px;z-index:9;background:#fff;color:#161716;border-radius:12px;padding:12px;box-shadow:0 8px 30px rgba(0,0,0,.25);font:14px "IBM Plex Sans KR",sans-serif;max-width:420px;margin:0 auto';
  if(r){d.innerHTML='<b>'+(r==='tree'?'초록':'토마토')+'</b>(으)로 들어옴. <button type="button" style="float:right">나가기</button>';d.querySelector('button').onclick=function(){cl.auth.signOut().then(function(){location.reload()})};document.body.appendChild(d);setTimeout(function(){d.remove()},4000);return}
  d.innerHTML='<b>운영자</b><p style="margin:4px 0 8px;color:#5f6360">전자우편으로 들어가는 링크를 보낸다. 비밀번호 없음.</p><form style="display:flex;gap:6px"><input type="email" required autocomplete="email" aria-label="전자우편" style="flex:1;min-height:40px;border:1px solid #ccc;border-radius:8px;padding:0 10px;font:16px sans-serif"><button style="border:0;border-radius:8px;background:#0B3A8C;color:#fff;padding:0 14px">링크 받기</button></form><p id="opm" style="margin:6px 0 0;color:#5f6360"></p>';
  d.querySelector('form').onsubmit=function(e){e.preventDefault();var v=d.querySelector('input').value.trim();load().then(function(c){if(!c){d.querySelector('#opm').textContent='연결이 안 된다.';return}c.auth.signInWithOtp({email:v,options:{emailRedirectTo:location.origin+'/shop/#op',shouldCreateUser:true}}).then(function(x){d.querySelector('#opm').textContent=x.error?'보내지 못했다.':'메일함의 링크를 누르면 들어온다.';d.querySelector('input').value=''})})};document.body.appendChild(d)})}
 /* room: Supabase Realtime presence → 튜나문고가 쓰는 모양({peers,joined}) */
 function room(){return load().then(function(c){if(!c)return null;var key=Math.random().toString(36).slice(2,10),cbs=[],joined=[];ch=c.channel('tuna-shop',{config:{presence:{key:key}}});
  function emit(){var st=ch.presenceState(),peers=[];Object.keys(st).forEach(function(k){var m=st[k][0]||{};peers.push({peer:k,sameTab:k===key,presence:m.p||null,updatedAt:m.at||0,guest:!m.op})});var j=joined;joined=[];cbs.forEach(function(f){try{f({peers:peers,joined:j})}catch(e){}})}
  ch.on('presence',{event:'sync'},emit).on('presence',{event:'join'},function(e){(e.newPresences||[]).forEach(function(){joined.push({peer:e.key,sameTab:e.key===key})})});
  var ready=new Promise(function(ok){ch.subscribe(function(s){if(s==='SUBSCRIBED')ok()})});
  return {onPeers:function(f,err){cbs.push(f)},presence:function(o){return ready.then(function(){return ch.track({p:o,at:Date.now(),op:role?1:0})})}}})}
 /* db: 운영자만 — shop_doc 표(path → data) */
 function dbns(){return who.then(function(r){if(!r)return null;var c=cl;
  function doc(path){return {get:function(){return path==='shop/co'?c.rpc('shop_ops_ids').then(function(x){return snap({ids:x.data||{}})}):c.from('shop_doc').select('data').eq('path',path).maybeSingle().then(function(x){return snap(x.data&&x.data.data)})},
   set:function(o){if(path==='shop/co')return Promise.resolve();return c.from('shop_doc').upsert({path:path,data:o,updated_at:new Date().toISOString()}).then(function(x){if(x.error)throw x.error})},
   onSnapshot:function(f,err){var get=this.get;get().then(f).catch(function(){});if(path==='shop/co')return function(){};var sub=c.channel('doc-'+path+Math.random().toString(36).slice(2,6)).on('postgres_changes',{event:'*',schema:'public',table:'shop_doc',filter:'path=eq.'+path},function(e){f(snap(e.new&&e.new.data))}).subscribe();return function(){c.removeChannel(sub)}}}}
  function snap(d){return {exists:d!=null,data:function(){return d}}}
  return {doc:doc}})}
 var SR=window.SpeechRecognition||window.webkitSpeechRecognition,rec=null;
 window.TUNA_PUBLIC=true;
 /* 12/29 초록이 판 저장 칸(tools: tuna-src supabase-chorok-save.sql) — 링크 끝 열쇠로만 읽고 쓴다. 로그인 없음. 칸이 아직 없으면 null */
 function rpc(fn,body,keep){return fetch(SB+'/rest/v1/rpc/'+fn,{method:'POST',headers:{apikey:PK,'Content-Type':'application/json'},body:JSON.stringify(body),keepalive:!!keep}).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
 window.TUNA_SHOP_BRIDGE={saveGet:function(k){return rpc('tuna_save_get',{k:k})},savePut:function(k,d,v,keep){return rpc('tuna_save_put',{k:k,d:d,v:v==null?null:v},keep)},room:room,dbns:dbns,uid:function(){return who.then(function(){return uid})},isOwner:function(){return who.then(function(r){return r==='tomato'})},
  has:function(){return {ai:false,mic:!!SR}},
  listen:function(){if(!SR)return false;try{rec=new SR();rec.lang='ko-KR';rec.onresult=function(e){var t=Array.prototype.map.call(e.results,function(x){return x[0].transcript}).join(' ');try{window.__shopHear&&window.__shopHear(t)}catch(_){}};rec.onstart=function(){try{window.__shopState&&window.__shopState('listening')}catch(_){}};rec.onend=function(){try{window.__shopState&&window.__shopState('idle')}catch(_){}};rec.start();return true}catch(e){return false}},
  stop:function(){try{rec&&rec.stop()}catch(_){}},
  save:function(blob,fn){var u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download=fn||'tunamungo';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000);return Promise.resolve(true)}};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',loginBox);else loginBox();
})();
