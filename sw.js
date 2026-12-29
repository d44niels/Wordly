/* Wordly offline. Wird von tools/build.py erzeugt, nicht von Hand ändern. */
const V='c7b45ae6e7',KERN=["./index.html", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png", "./fonts/figtree-latin-ext-wght-normal.woff2", "./fonts/figtree-latin-wght-normal.woff2", "./fonts/gabarito-latin-ext-wght-normal.woff2", "./fonts/gabarito-latin-wght-normal.woff2"],APP='wordly-app-'+V,TON='wordly-ton';
self.addEventListener('install',e=>e.waitUntil(caches.open(APP).then(c=>c.addAll(KERN.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('wordly-app-')&&x!==APP).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.includes('/ton/')){if(!u.search)e.respondWith(caches.open(TON).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)));return}
  /* Seite: aus dem Speicher, neue Version holt der Browser im Hintergrund über sw.js */
  e.respondWith(caches.open(APP).then(c=>c.match(e.request.mode==='navigate'?'./index.html':e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
