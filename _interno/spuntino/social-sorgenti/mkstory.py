# Versione storia (1080x1920) di ogni post: stesso HTML, sfondo esteso con LaMa, testi spostati di 285px
# (fascia sicura sotto il nome utente IG e sopra la barra di risposta), logo a 370px dal fondo.
import asyncio, os, sys
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
CSS = '''<style>body{height:1920px!important}
.t,.ttl,.scr,.scr2,.hrs,.ad,.blob,.frame,.edge,img[src^="cerchio"],div[style*="inset:56px"]{margin-top:185px!important;margin-bottom:230px!important}
.edge{margin-top:200px!important}
.bg{background-size:1188px auto!important;background-position:-54px -128px!important}
.stamp{bottom:300px!important}.fadeb{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,#15120f 0,#15120f 40px,rgba(21,18,15,0))}</style></head>'''
SUB = [('url(g1.png)','url(g1-ext.png)'),('url(g5.png)','url(g5-ext.png)'),('url(n2f.png)','url(n2f-ext.png)'),('url(n3.png)','url(n3-ext.png)'),('url(vino.webp)','url(vino-ext.png)'),('url(natale1.png)','url(natale1-ext.png)'),('url(natale2.png)','url(natale2-ext.png)')]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
    for k in sys.argv[1:]:
      h = open(k+'.html').read().replace('</head>', CSS, 1)
      h = h.replace('<div class="grade"','<div class="fadeb"></div><div class="grade"',1)
      for a, c in SUB: h = h.replace(a, c)
      open(k+'-story.html','w').write(h); await pg.goto(D+k+'-story.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'-story.png')
    await b.close()
asyncio.run(main())
