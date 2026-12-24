// Sổ tay mẹo vặt – mở bản trong máy trước, cập nhật ngầm sau; mất mạng vẫn đọc được
const C="sotay-meo-page",N="sotay-meo-nhanh",GOC=new URL("./",self.location).pathname;
self.addEventListener("install",()=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
const ds=x=>[...new Set([...x.matchAll(/"@@([0-9a-f]{12})\/\d+"/g)].map(m=>"chi-tiet/"+m[1]+".json"))];
// lưu trang mới; nếu người dùng đã "Lưu để xem offline" thì tải đủ file chi tiết trước rồi mới thay
async function luu(res){
 const n=await caches.open(N),x=await res.clone().text();
 if(!x.includes("const T="))return false;
 const cu=await n.match("./"),moi=!cu||(await cu.text())!==x;
 if(moi)await n.put("./",res.clone());
 const c=await caches.open(C),h=await c.match("./");
 if(h&&(moi||(await h.text())!==x)){
  const can=ds(x);
  for(let i=0;i<can.length;i+=6)await Promise.all(can.slice(i,i+6).map(async u=>{if(await c.match(u))return;const r=await n.match(u)||await fetch(u);if(!r.ok)throw 0;await c.put(u,r)}));
  await c.put("./",res.clone());
 }
 return !!cu&&moi;
}
const tai=()=>fetch(GOC,{cache:"no-cache",credentials:"same-origin"});
self.addEventListener("fetch",e=>{
 const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 if(u.pathname===GOC||u.pathname===GOC+"index.html"){
  if(r.mode!=="navigate")return; // nút "Lưu offline" tự tải bản mới nhất
  const sanco=()=>caches.open(N).then(n=>n.match("./")).then(h=>h||caches.open(C).then(c=>c.match("./")));
  const moi=tai();
  const ngam=moi.then(async res=>{if(!res.ok)return;const doi=await luu(res.clone());
   if(doi)for(const w of await self.clients.matchAll({type:"window",includeUncontrolled:true}))w.postMessage({sotay:"moi"})});
  e.waitUntil(ngam.catch(()=>{}));
  // link có ?v=... : luôn lấy bản mới nhất, mất mạng mới dùng bản trong máy
  e.respondWith((async()=>{
   if(!u.search){const h=await sanco();if(h)return h}
   try{return (await moi).clone()}catch(x){const h=await sanco();if(h)return h;throw x}
  })());return}
 if(u.pathname.startsWith(GOC+"chi-tiet/")){
  e.respondWith((async()=>{const c=await caches.open(C),n=await caches.open(N),h=await c.match(r.url)||await n.match(r.url);if(h)return h;
   const res=await fetch(r);if(res.ok)await n.put(r.url,res.clone());return res})());return}
 if(r.mode==="navigate")return;
 e.respondWith(caches.open(C).then(c=>c.match(r)).then(h=>h||fetch(r)));
});
