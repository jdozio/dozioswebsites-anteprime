# Card "Sunday Brunch" per il sito (4:3, 1600x1200): pannello rosa con scritte a sinistra, foto originale (muro ricolorato) a destra.
import asyncio, os
from playwright.async_api import async_playwright
D='file://'+os.getcwd()+'/'
H='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:R;src:url(Righteous.ttf)}@font-face{font-family:S;src:url(Sacramento.ttf)}@font-face{font-family:J;src:url(JosefinSans.ttf)}@font-face{font-family:F;src:url(Fraunces.ttf)}
*{margin:0}body{width:1600px;height:1200px;position:relative;overflow:hidden}.a{position:absolute}
</style></head><body>
<img class="a" src="brunch-pannello.png" style="left:0;top:0;width:640px;height:1200px">
<img class="a" src="n3-rosa-960.png" style="left:640px;top:0;width:960px;height:1200px">
<div class="a" style="left:636px;top:0;width:4px;height:1200px;background:#f3ebdf"></div>
<div class="a" style="left:74px;top:110px;font:600 28px/1 J;letter-spacing:.34em;color:#f3ebdf">SUNDAY BRUNCH</div>
<img class="a" src="cerchio-oro.png" style="left:18px;top:160px;width:560px;height:360px;transform:rotate(-6deg);filter:drop-shadow(0 4px 14px rgba(60,20,10,.25))">
<div class="a" style="left:84px;top:250px;font:400 176px/1 F;letter-spacing:-.02em;color:#2a130a">10:30</div>
<div class="a" style="left:76px;top:560px;font:400 96px/.85 S;color:#f3ebdf">brunch, bubbles<br><span style="margin-left:56px">&amp; sun</span></div>
<div class="a" style="left:74px;top:790px;font:400 68px/.86 R;text-transform:uppercase;color:#f3ebdf">Spuntino 2.0</div>
<img class="a" src="logo.png" style="left:1450px;top:1040px;width:108px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.3)">
</body></html>'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1600,'height':1200})
    open('brunch-card.html','w').write(H);await pg.goto(D+'brunch-card.html');await pg.wait_for_timeout(600);await pg.screenshot(path='brunch-card.png');await b.close()
asyncio.run(main())
