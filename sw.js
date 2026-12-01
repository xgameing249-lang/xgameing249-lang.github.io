self.addEventListener('install',function(){self.skipWaiting()});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
self.addEventListener('fetch',function(e){
 var r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname==='/version.json'||r.headers.has('range'))return;
 e.respondWith(fetch(r,{cache:'no-cache'}).then(function(res){
  if(res.ok){var c=res.clone();caches.open('miko-app').then(function(x){return x.put(r,c)}).catch(function(){})}
  return res;
 }).catch(function(){return caches.match(r)}));
});
