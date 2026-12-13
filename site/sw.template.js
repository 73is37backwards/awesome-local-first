/* One content-verified, immutable offline snapshot per build. */
const VERSION = "__VERSION__";
const ROUTES = __ROUTES__;
const SCOPE = new URL(self.registration.scope);
const PREFIX = "alf-pwa:" + SCOPE.pathname + ":";
const CACHE = PREFIX + VERSION;
const owns = path => Object.prototype.hasOwnProperty.call(ROUTES, path);
async function verified(path) {
  const response = await fetch(new Request(new URL(path, SCOPE.origin), {cache:"reload", credentials:"same-origin"}));
  if (!response.ok || response.redirected) throw new Error("Cannot cache " + path);
  const bytes = await response.clone().arrayBuffer();
  const actual = Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",bytes)), x=>x.toString(16).padStart(2,"0")).join("");
  if (actual !== ROUTES[path]) throw new Error("Snapshot mismatch: " + path);
  return response;
}
self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    try {
      const paths = Object.keys(ROUTES);
      for (let i=0;i<paths.length;i+=8) {
        await Promise.all(paths.slice(i,i+8).map(async path => {
          const response=await verified(path); await cache.put(new URL(path,SCOPE.origin),response);
        }));
      }
    } catch (error) { await caches.delete(CACHE); throw error; }
  })());
});
self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const keys=(await caches.keys()).filter(k=>k.startsWith(PREFIX)&&k!==CACHE);
    for(const k of keys.slice(0, Math.max(0,keys.length-1))) await caches.delete(k);
    await self.clients.claim();
  })());
});
self.addEventListener("message", event => {
  if(event.data?.type==="ACTIVATE_UPDATE"&&event.source?.url?.startsWith(SCOPE.href)) event.waitUntil(self.skipWaiting());
});
function route(path) {
  if(owns(path)) return path;
  if(path.endsWith("/index.html")&&owns(path.slice(0,-10)))return path.slice(0,-10);
  if(!path.endsWith("/")&&owns(path+"/"))return path+"/";
  return null;
}
self.addEventListener("fetch", event => {
  const request=event.request, url=new URL(request.url);
  if(request.method!=="GET"||url.origin!==SCOPE.origin||!url.pathname.startsWith(SCOPE.pathname))return;
  const path=route(url.pathname);
  if(path){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE), key=new URL(path,SCOPE.origin);
      const cached=await cache.match(key); if(cached)return cached;
      try{const response=await verified(path);await cache.put(key,response.clone());return response}catch{
        if(request.mode==="navigate")return await cache.match(new URL("offline.html",SCOPE))||Response.error();
        return Response.error();
      }
    })());
  }else if(request.mode==="navigate"){
    event.respondWith(fetch(request).catch(async()=>await (await caches.open(CACHE)).match(new URL("offline.html",SCOPE))||Response.error()));
  }else if(url.pathname.startsWith(SCOPE.pathname+"_astro/")){
    event.respondWith((async()=>{for(const k of (await caches.keys()).filter(k=>k.startsWith(PREFIX))){const hit=await (await caches.open(k)).match(request);if(hit)return hit}return fetch(request)})());
  }
});
