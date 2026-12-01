# Impaginazione "stile Pinard" v2: blocco testo compatto e allineato a sinistra,
# corsivo grande, orari in evidenza, indirizzo piccolo su due righe.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
def U(w, c='#f3ebdf'):
  return f'<svg width="{w}" height="30" viewBox="0 0 {w} 30"><path d="M4 22 C {w*.3:.0f} 8, {w*.65:.0f} 6, {w-4} 12" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>'
CSS = '''<style>
.ttl{top:110px;left:80px;font-size:160px}
.scr2{position:absolute;left:84px;font:400 112px/.82 'Sacramento';color:#f3ebdf;transform:rotate(-5deg);transform-origin:left top}
.scr2 svg{display:block;margin:4px 0 0 -10px}
.hrs{position:absolute;left:84px;font:600 50px/1 'Josefin Sans';letter-spacing:.03em}
.hrs span{font-size:30px;letter-spacing:.14em;margin-right:18px;opacity:.9}
.ad{position:absolute;left:84px;font:400 28px/1.5 'Josefin Sans';letter-spacing:.16em;text-transform:uppercase;opacity:.92}
.stamp{width:130px}
.ttl,.scr2,.hrs,.ad{text-shadow:0 2px 18px rgba(40,15,5,.5)}
</style>'''
def H(img, scr, sw, hrs, ad, shade='rgba(20,10,5,.4)'):
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css">{CSS}</head><body>
<div class="bg" style="background-image:url({img})"></div><div class="grade" style="background:linear-gradient(165deg,{shade},transparent 60%)"></div>
<div class="ttl">Spuntino<br>2.0</div>
<div class="scr2" style="top:420px">{scr}{U(sw)}</div>
<div class="hrs" style="top:690px">{hrs}</div>
<div class="ad" style="top:765px">Via Maggio 1<br>Lugano</div>
<img class="stamp" src="logo.png"><div class="grain" style="opacity:.14"></div></body></html>'''
P = {
 'g1v2-mezzanotte': H('g1.png', 'aperti fino<br>a mezzanotte', 560, '<span>LUN – VEN</span>07:00 – 24:00', ''),
}
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
