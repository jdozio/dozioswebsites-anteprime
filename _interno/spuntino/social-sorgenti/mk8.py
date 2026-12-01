# Impaginazione "stile Pinard v2" (come g1v2-mezzanotte) su Gennaro, fondue, brunch, aperitivo.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
def U(w, c):
  return f'<svg width="{w}" height="30" viewBox="0 0 {w} 30"><path d="M4 22 C {w*.3:.0f} 8, {w*.65:.0f} 6, {w-4} 12" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>'
def H(img, t, scr, sw, hrs, ad, dark=False, grade='linear-gradient(165deg,rgba(20,10,5,.4),transparent 60%)', extra=''):
  col = '#3b1a0b' if dark else '#f3ebdf'
  sh = 'none' if dark else '0 2px 18px rgba(40,15,5,.5)'
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>
.ttl{{top:{t['tt']}px;left:80px;font-size:{t['ts']}px;color:{col}}}
.scr2{{position:absolute;left:84px;font:400 {t.get('ss',112)}px/.82 'Sacramento';transform:rotate(-5deg);transform-origin:left top}}
.scr2 svg{{display:block;margin:4px 0 0 -10px}}
.hrs{{position:absolute;left:84px;font:600 {t.get('hs',50)}px/1 'Josefin Sans';letter-spacing:.03em}}
.hrs span{{font-size:30px;letter-spacing:.14em;margin-right:18px;opacity:.9}}
.ad{{position:absolute;left:84px;font:400 28px/1.5 'Josefin Sans';letter-spacing:.16em;text-transform:uppercase;opacity:.92}}
.ttl,.scr2,.hrs,.ad{{color:{col};text-shadow:{sh}}}
</style></head><body>
<div class="bg" style="background-image:url({img})"></div><div class="grade" style="background:{grade}"></div>
<div class="ttl">Spuntino<br>2.0</div>
<div class="scr2" style="top:{t['st']}px">{scr}{U(sw, col)}</div>
<div class="hrs" style="{t['hp']}">{hrs}</div>
<div class="ad" style="{t['ap']}">{ad}</div>{extra}
<img class="stamp" src="logo.png" style="width:124px;right:84px;bottom:84px"><div class="grain" style="opacity:.14"></div></body></html>'''
P = {
 'gennaro-P': H('g5.png', dict(tt=70, ts=140, st=340, ss=104, hp='top:575px', ap='top:640px'),
   'il padrone<br>di casa', 330, 'GENNARO', 'Ti aspetta in<br>Via Maggio 1'),
 'fondue-P': H('n2f.png', dict(tt=195, ts=170, st=490, hp='top:628px;font-size:40px', ap='top:695px'),
   'a volontà', 420, '<span>FONDUE</span>CHINOISE', 'Manzo marinato<br>classico · cervo<br><b style="color:#e9b866;font-weight:600">Prenota su<br>WhatsApp</b>',
   grade='rgba(0,0,0,.15)'),
 'brunch-P': H('n3.png', dict(tt=80, ts=130, st=330, ss=104, hp='top:590px', ap='top:660px'),
   'sunday<br>brunch', 320, '<span>DOMENICA</span>10:30', 'Fino alle 15:00<br>Via Maggio 1', dark=True, grade='transparent'),
 'vino-P': H('vino.webp', dict(tt=110, ts=160, st=420, hp='bottom:190px', ap='bottom:96px'),
   'aperitivo<br>&amp; tapas', 420, '<span>LUN – VEN</span>07:00 – 24:00', 'Via Maggio 1 · Lugano',
   grade='linear-gradient(165deg,rgba(10,6,4,.45),transparent 50%),linear-gradient(0deg,rgba(10,6,4,.75),transparent 32%)'),
}
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
