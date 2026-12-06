import re,sys,os
from PIL import Image,ImageDraw
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
title=re.search(r'<title>(.*?)</title>',s).group(1)
s=s.replace('<meta name="claude:viewport-fit-sides" content="cover">','')
head=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Form">
<meta name="theme-color" content="#e9e9e6" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<style>[hidden]{{display:none!important}}img{{max-width:100%}}html{{-webkit-text-size-adjust:100%}}.wrap{{padding-top:calc(12px + env(safe-area-inset-top,0px))!important}}</style>
'''
tail='''<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(()=>{});</script></body></html>'''
open(os.path.join(out,'index.html'),'w').write(head+s.replace('<title>','</head><body>\n<title>',1)+tail)
open(os.path.join(out,'manifest.webmanifest'),'w').write('''{"name":"Form Training","short_name":"Form","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#000000","theme_color":"#000000",
"icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}''')
import hashlib;v=hashlib.md5(s.encode()).hexdigest()[:8]
open(os.path.join(out,'sw.js'),'w').write('''const V="form-'''+v+'''",SHELL=["./","index.html","manifest.webmanifest","icon-180.png","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{if(e.request.method!=="GET")return;const u=new URL(e.request.url);
 if(u.origin===location.origin&&(e.request.mode==="navigate"||u.pathname.endsWith(".html"))){e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match("index.html"))));return}
 e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{if(res.ok||res.type==="opaque"){const c=res.clone();caches.open(V).then(x=>x.put(e.request,c))}return res})))});''')
# icon: black tile, white 5x7 dot-matrix F, orange dot
F=["11111","10000","10000","11110","10000","10000","10000"]
for size in (180,192,512):
  im=Image.new("RGB",(size,size),"#000");d=ImageDraw.Draw(im);u=size/12;r=u*0.38
  ox=size/2-2*u;oy=size/2-3*u
  for y,row in enumerate(F):
    for x,c in enumerate(row):
      cx,cy=ox+x*u,oy+y*u;d.ellipse([cx-r,cy-r,cx+r,cy+r],fill="#f1f1f1" if c=="1" else "#1c1c1c")
  R=u*0.55;cx,cy=size-2.2*u,2.2*u;d.ellipse([cx-R,cy-R,cx+R,cy+R],fill="#ff4d1f")
  im.save(os.path.join(out,f'icon-{size}.png'))
print("built",v)
