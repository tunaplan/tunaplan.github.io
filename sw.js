// tu:na: /_blob/… 은 이 기기에 저장해 둔 사진 · 영상 · 그림을 돌려준다. 나머지는 네트워크 먼저.
const C='tuna-v7',IMG='tuna-img-v1';
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==IMG&&k!=='tuna-blobs').map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.startsWith('/_blob/')){const id=u.pathname.slice(7);e.respondWith(caches.open('tuna-blobs').then(c=>c.match(u.pathname)).then(r=>r||(id.startsWith('pub-')?fetch('/archive/'+id+(id.endsWith('-v')?'.mp4':'.jpg'),{headers:e.request.headers}):new Response('',{status:404}))));return}
  if(u.pathname.startsWith('/relay/'))return;
  // 보관 · 대문 그림은 바뀌지 않으니 한 번 받은 것을 먼저 쓴다(다시 올 때 빠르게)
  if(/^\/(archive|gate)\/.+\.jpg$/.test(u.pathname)){e.respondWith(caches.open(IMG).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok)c.put(e.request,n.clone());return n}))));return}
  e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request)));
});
