// Sổ tay mẹo vặt – lưu offline (mạng trước, mất mạng thì dùng bản đã lưu)
const C="sotay-meo-page";
self.addEventListener("install",e=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 if(r.mode==="navigate"||u.pathname.endsWith("/")||u.pathname.endsWith("index.html")){
  e.respondWith(fetch(r.url,{cache:"no-store",credentials:"same-origin"}).then(res=>{if(res.ok){const cl=res.clone();caches.open(C).then(c=>c.match("./").then(h=>{if(h)c.put("./",cl)}))}return res})
   .catch(()=>caches.open(C).then(c=>c.match("./")).then(h=>h||caches.match(r))));return}
 e.respondWith(caches.open(C).then(c=>c.match(r).then(h=>h||fetch(r))));
});
