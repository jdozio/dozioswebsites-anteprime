# Aperitivo di Natale (23.12, dalle 17, buffet offerto): natale1 = vassoio, natale2 = brindisi. 4 impaginazioni.
import asyncio
from playwright.async_api import async_playwright
from lib import *
P = {}
ED_B = ['CASSARATE','VIA MAGGIO 1','LUGANO']
# ================= NATALE 1 — VASSOIO (fondo rosso, soggetto in basso a destra, ombra in basso a sinistra)
P['natale1-P'] = HP('natale1.png', dict(tt=110, ts=160, st=420, ss=108, hp='top:1010px', ap='top:1080px'),
  'aperitivo<br>di Natale', 380, '<span>MER 23.12</span>DALLE 17:00', 'Buffet natalizio offerto<br>Via Maggio 1 · Lugano', grade='rgba(40,0,0,.08)')
P['natale1-A'] = page('natale1.png', '''<div class="t lab" style="left:96px;top:112px">Mercoledì 23 dicembre</div>''' + blob(30,155,560,360) + '''
<div class="t fr bigd" style="left:118px;top:262px;font-size:180px">23.12</div>
<div class="t sc" style="left:84px;top:520px;font-size:108px">aperitivo<br><span style="margin-left:40px">di Natale</span></div>
<div class="t rg" style="left:84px;bottom:150px;font-size:76px">Spuntino 2.0</div>
<div class="t inf" style="left:88px;bottom:96px">Dalle 17:00 · buffet offerto</div>''')
P['natale1-B'] = page('natale1.png', '''
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:200px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;top:300px;font-size:96px;line-height:1.02">Aperitivo<br>di Natale.</div>
<div class="t sc" style="left:96px;top:525px;font-size:72px;color:#e9b866">buffet natalizio<br>offerto</div>
<div class="t inf rule row" style="left:90px;right:90px;bottom:120px;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;padding-top:22px"><span>MER 23 DICEMBRE</span><span>17:00</span></div>''', grade='linear-gradient(0deg,rgba(30,4,2,.6),transparent 35%)')
P['natale1-C'] = page('natale1.png', edges(['▸ 23A','SPUNTINO 2.0','400 ▸ 24'], ED_B) + '''
<div class="t rg vert" style="left:88px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:270px;top:100px;font-size:112px">aperitivo di Natale</div>
<div class="t fr" style="left:280px;top:235px;font-size:96px">23.12</div>
<div class="t inf" style="left:284px;top:350px;font-weight:600">Mercoledì · dalle 17:00<br><span style="font-weight:400">Buffet natalizio offerto</span></div>''')
# ================= NATALE 2 — BRINDISI (muro di mattoni, luci a destra, tavolo chiaro in basso)
DK = 'linear-gradient(160deg,rgba(15,6,3,.55),transparent 55%),linear-gradient(0deg,rgba(15,6,3,.8),transparent 28%)'
P['natale2-P'] = HP('natale2.png', dict(tt=80, ts=130, st=318, ss=100, hp='top:505px;font-size:44px', ap='top:566px'),
  'aperitivo<br>di Natale', 360, '<span>MER 23.12</span>DALLE 17', 'Buffet natalizio offerto', grade=DK)
P['natale2-A'] = page('natale2.png', '''<div class="t lab" style="left:96px;top:92px">Mercoledì 23 dicembre</div>''' + blob(30,128,520,330) + '''
<div class="t fr bigd" style="left:112px;top:222px;font-size:170px">23.12</div>
<div class="t sc" style="left:84px;top:455px;font-size:100px">aperitivo di Natale</div>
<div class="t rg" style="left:84px;bottom:150px;font-size:76px">Spuntino 2.0</div>
<div class="t inf" style="left:88px;bottom:96px">Dalle 17:00 · buffet offerto</div>''', grade=DK.replace('.8),transparent 28%','.85),rgba(15,6,3,.4) 22%,transparent 40%'))
P['natale2-B'] = page('natale2.png', '''
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:200px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;top:300px;font-size:96px;line-height:1.02">Aperitivo<br>di Natale.</div>
<div class="t sc" style="left:96px;top:520px;font-size:64px;color:#e9b866">buffet natalizio offerto</div>
<div class="t inf rule row" style="left:90px;right:90px;bottom:120px;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;padding-top:22px"><span>MER 23 DICEMBRE</span><span>17:00</span></div>''', grade=TOPG+','+BOTG)
P['natale2-C'] = page('natale2.png', edges(['▸ 23A','SPUNTINO 2.0','400 ▸ 24'], ED_B) + '''
<div class="t rg vert" style="left:88px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:270px;top:100px;font-size:108px">aperitivo<br><span style="margin-left:40px">di Natale</span></div>
<div class="t fr" style="left:280px;top:300px;font-size:92px">23.12</div>
<div class="t inf" style="left:284px;top:410px;font-weight:600">Dalle 17:00<br><span style="font-weight:400">Buffet offerto</span></div>''', grade='linear-gradient(90deg,rgba(15,6,3,.5),transparent 50%)')
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
