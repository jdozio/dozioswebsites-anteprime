# Card Sunday Brunch per il sito: foto ChatGPT rosa 4:3 (1448x1086, usata intera, senza tagli) + scritte stile "cerchio".
import asyncio, os
from playwright.async_api import async_playwright
D='file://'+os.getcwd()+'/'
H='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:R;src:url(Righteous.ttf)}@font-face{font-family:S;src:url(Sacramento.ttf)}@font-face{font-family:J;src:url(JosefinSans.ttf)}@font-face{font-family:F;src:url(Fraunces.ttf)}
*{margin:0}body{width:1448px;height:1086px;position:relative;overflow:hidden}.a{position:absolute}
</style></head><body>
<img class="a" src="brunch-rosa-gpt.png" style="left:0;top:0;width:1448px;height:1086px">
<div class="a" style="left:186px;top:92px;font:600 27px/1 J;letter-spacing:.34em;color:#3b1a0b">SUNDAY BRUNCH</div>
<img class="a" src="cerchio-oro.png" style="left:134px;top:135px;width:530px;height:340px;transform:rotate(-6deg);filter:drop-shadow(0 4px 14px rgba(60,20,10,.25))">
<div class="a" style="left:196px;top:217px;font:400 166px/1 F;letter-spacing:-.02em;color:#2a130a">10:30</div>
<div class="a" style="left:190px;top:505px;font:400 92px/.85 S;color:#6e2414">brunch, bubbles<br><span style="margin-left:56px">&amp; sun</span></div>
<div class="a" style="left:186px;top:690px;font:400 64px/.86 R;text-transform:uppercase;color:#3b1a0b">Spuntino 2.0</div>
<img class="a" src="logo.png" style="left:1300px;top:950px;width:100px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.3)">
</body></html>'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1448,'height':1086})
    open('brunch-card2.html','w').write(H);await pg.goto(D+'brunch-card2.html');await pg.wait_for_timeout(600);await pg.screenshot(path='brunch-card2.png');await b.close()
asyncio.run(main())
