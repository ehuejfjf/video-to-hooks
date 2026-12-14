const V='bible-v1';
const SHELL=['/','/index.html','/manifest.webmanifest','/dict.json','/icons/icon-192.png','/icons/icon-512.png','/icons/apple-touch-icon.png','/icons/favicon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const put=(req,res)=>{if(res&&(res.ok||res.type==='opaque')){const c=res.clone();caches.open(V).then(x=>x.put(req,c))}return res};
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  // pages: network first so updates arrive, cache when offline
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>put('/index.html',res)).catch(()=>caches.match('/index.html')));return}
  // Bible books and dictionary never change: cache first
  if(u.origin===location.origin&&(u.pathname.startsWith('/books/')||u.pathname==='/dict.json')){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>put(r,res))));return}
  // everything else (fonts, icons): use cache, refresh in background
  if(u.origin===location.origin||/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
    e.respondWith(caches.match(r).then(m=>{const f=fetch(r).then(res=>put(r,res)).catch(()=>m);return m||f}));
  }
});
