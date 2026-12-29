/* ---------- Offline-App ---------- */
navigator.storage?.persist?.().catch(()=>{});
if('serviceWorker'in navigator){const alt=!!navigator.serviceWorker.controller;let frisch=false;
  /* Neue Version: erst beim nächsten Zurückkommen neu laden, nie mitten im Üben */
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(alt)frisch=true});
  document.addEventListener('visibilitychange',()=>{if(document.hidden){if(frisch&&/^(home|library)$/.test(V.name)&&!dlg.open)location.reload()}else navigator.serviceWorker.getRegistration().then(r=>r?.update()).catch(()=>{})});
  navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(tonLaden).catch(()=>{})}
/* Aufnahmen einmal herunterladen; danach nur, was neu oder geändert ist */
async function tonLaden(){const L=await(await fetch('dateien.json',{cache:'no-cache'})).json(),c=await caches.open('wordly-ton'),da=new Set((await c.keys()).map(r=>{const u=new URL(r.url);return u.pathname.split('/ton/')[1]+u.search})),soll=new Set(L.map(([p,h])=>p+'?h='+h)),fehlt=[...soll].filter(x=>!da.has(x));
  if(fehlt.length>20)toast('Aufnahmen werden für offline geladen (etwa 32 MB). Lass Wordly kurz offen.');let ok=0;
  await Promise.all([0,1,2,3].map(async()=>{for(let x;x=fehlt.shift();)try{const r=await fetch('ton/'+x);if(r.ok){await c.put('ton/'+x,r);ok++}}catch{}}));
  const jetzt=new Set((await c.keys()).map(r=>{const u=new URL(r.url);return u.pathname.split('/ton/')[1]+u.search}));
  for(const r of await c.keys()){const u=new URL(r.url),k=u.pathname.split('/ton/')[1]+u.search;if(!soll.has(k)&&[...soll].some(s=>s.split('?')[0]===k.split('?')[0]?jetzt.has(s):false)||!L.some(([p])=>p===k.split('?')[0]))await c.delete(r)}
  if(ok>20)toast([...soll].every(x=>jetzt.has(x))?'Fertig. Wordly läuft jetzt auch offline.':'Einige Aufnahmen fehlen noch. Sie werden beim nächsten Öffnen geladen.')}
