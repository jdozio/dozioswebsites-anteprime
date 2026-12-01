# Tre composizioni alternative per il post "mezzanotte" (g1.png): A cerchio, B editoriale, C pellicola.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
HEAD = '''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>
.t{position:absolute;color:#f3ebdf;text-shadow:0 2px 20px rgba(30,12,4,.5)}
.rg{font-family:'Righteous';text-transform:uppercase;line-height:.86}
.fr{font-family:'Fraunces';font-weight:300;letter-spacing:-.02em}
.sc{font-family:'Sacramento'}
.js{font-family:'Josefin Sans';text-transform:uppercase}
</style></head><body><div class="bg" style="background-image:url(g1.png)"></div>'''
END = '<img class="stamp" src="logo.png" style="width:124px;right:84px;bottom:84px"><div class="grain" style="opacity:.14"></div></body></html>'
CIRCLE = lambda x,y,w,c,r=0: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w*765/798:.0f}px;background:{c};-webkit-mask:url(cerchio.png) center/contain no-repeat;transform:rotate({r}deg)"></div>'
P = {}
# A — IL CERCHIO: il numero e' il gancio, cerchiato a mano col pennello del logo; il marchio firma in fondo.
P['g1-A-cerchio'] = HEAD + '''<div class="grade" style="background:linear-gradient(160deg,rgba(20,10,5,.55),transparent 62%),linear-gradient(0deg,rgba(15,8,4,.55),transparent 30%)"></div>
<div class="t js" style="left:96px;top:118px;font:600 30px/1 'Josefin Sans';letter-spacing:.32em">APERTI FINO A</div><img src="cerchio-oro.png" style="position:absolute;left:40px;top:170px;width:690px;height:500px;transform:rotate(-6deg);filter:drop-shadow(0 4px 16px rgba(0,0,0,.35))">
<div class="t fr" style="left:112px;top:300px;font-size:228px;line-height:1;color:#2a130a;text-shadow:none;font-weight:400">24:00</div>
<div class="t sc" style="left:300px;top:590px;font-size:130px;transform:rotate(-6deg)">mezzanotte</div>
<div class="t rg" style="left:90px;bottom:150px;font-size:84px">Spuntino 2.0</div>
<div class="t js" style="left:94px;bottom:96px;font:400 26px/1 'Josefin Sans';letter-spacing:.22em">LUN – VEN &nbsp;·&nbsp; VIA MAGGIO 1, LUGANO</div>''' + END
# B — EDITORIALE: testata in alto come una rivista, titolo-frase in serif come un articolo, servizio in una riga.
P['g1-B-editoriale'] = HEAD + '''<div class="grade" style="background:linear-gradient(180deg,rgba(20,10,5,.55),transparent 26%),linear-gradient(0deg,rgba(15,8,4,.82),rgba(15,8,4,.35) 38%,transparent 60%)"></div>
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t js" style="left:90px;right:90px;top:200px;display:flex;justify-content:space-between;font:400 22px/1 'Josefin Sans';letter-spacing:.3em;border-top:1.5px solid #f3ebdf;padding-top:16px"><span>LUGANO</span><span>CASSARATE</span><span>VIA MAGGIO 1</span></div>
<div class="t fr" style="left:90px;bottom:340px;font-size:128px;line-height:.98">Aperti fino<br>a mezzanotte.</div>
<div class="t sc" style="left:96px;bottom:222px;font-size:68px;color:#d8a64c">dal primo caffè all'ultimo brindisi</div>
<div class="t js" style="left:90px;right:250px;bottom:120px;display:flex;justify-content:space-between;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;border-top:1.5px solid rgba(243,235,223,.6);padding-top:22px"><span>LUN – VEN</span><span>07:00 – 24:00</span></div>''' + END
# C — PELLICOLA: cornice e scritte sul bordo come un negativo anni '70; marchio in verticale, frase al centro.
P['g1-C-pellicola'] = HEAD + '''<div class="grade" style="background:linear-gradient(90deg,rgba(15,8,4,.6),transparent 45%)"></div>
<div style="position:absolute;inset:56px;border:2px solid rgba(243,235,223,.85)"></div>
<div class="t rg" style="left:92px;bottom:96px;font-size:150px;line-height:.9;transform:rotate(-90deg);transform-origin:left bottom;translate:150px 0;white-space:nowrap">Spuntino 2.0</div>
<div class="t sc" style="left:300px;top:250px;font-size:138px;line-height:.8;transform:rotate(-6deg)">aperti fino<br><span style="margin-left:70px">a mezzanotte</span></div>
<div class="t fr" style="left:300px;top:560px;font-size:96px;line-height:1">07—24</div>
<div class="t js" style="left:304px;top:676px;font:600 26px/1.6 'Josefin Sans';letter-spacing:.24em">LUN – VEN<br><span style="font-weight:400">VIA MAGGIO 1 · LUGANO</span></div>
<div class="t js" style="left:56px;right:56px;top:20px;display:flex;justify-content:space-between;font:600 20px/1 'Josefin Sans';letter-spacing:.3em;color:#d8a64c"><span>▸ 24A</span><span>SPUNTINO 2.0</span><span>400 ▸ 25</span></div>
<div class="t js" style="left:56px;right:56px;bottom:20px;display:flex;justify-content:space-between;font:600 20px/1 'Josefin Sans';letter-spacing:.3em;color:#d8a64c"><span>CASSARATE</span><span>07:00 ▸ 24:00</span><span>LUGANO</span></div>''' + END
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(600); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
