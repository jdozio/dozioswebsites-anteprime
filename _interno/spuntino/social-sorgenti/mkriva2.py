# Stile RivaEst v2 (post 4:5): foto ChatGPT a tutta pagina, info piccole agli angoli, logo in alto al centro.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
CSS = '''<style>@font-face{font-family:J;src:url(JosefinSans.ttf)}*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:J}
.a{position:absolute}.c{text-transform:uppercase;font-size:28px;line-height:1.25;letter-spacing:.06em}.c b{font-weight:700}
.tag{text-transform:uppercase;font-size:26px;letter-spacing:.32em}.big{font-weight:700;font-size:54px;line-height:1.08}.sub{font-size:28px}
.logo{width:112px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.25)}</style>'''
def page(img, col, tl, tr, mid, center=True):
  al = 'left:0;right:0;text-align:center' if center else 'left:84px'
  return f'''<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body>
<img class="a" src="{img}" style="inset:0;width:1080px;height:1350px">
<img class="a logo" src="logo.png" style="left:484px;top:52px">
<div class="a c" style="left:84px;top:66px;color:{col}">{tl}</div>
<div class="a c" style="right:84px;top:66px;text-align:right;color:{col}">{tr}</div>
<div class="a" style="{al};top:205px;color:{col}">{mid}</div>
<div class="a c" style="left:84px;bottom:60px;color:{col}">Via Maggio 1,<br><b>Lugano</b></div>
<div class="a c" style="right:84px;bottom:60px;text-align:right;color:{col}">Cassarate<br><b>Spuntino 2.0</b></div></body></html>'''
P = {
 'riva2-morning-post': page('morning-v2.png', '#6b4421', '<b>Breakfast</b><br>& lunch', '<b>Lun – Ven</b><br>dalle 07:00',
   '<div class="tag">Caffè &nbsp;·&nbsp; Brioche &nbsp;·&nbsp; Pranzo</div><div class="big" style="margin-top:16px">Buongiorno da Spuntino</div><div class="sub" style="margin-top:12px">dal primo caffè all\'ultimo brindisi</div>'),
 'riva2-natale-post': page('natale-v2.png', '#ead9a6', '<b>Buffet natalizio</b><br>offerto', '<b>Dalle</b><br>17:00',
   '<div class="tag">Aperitivo di Natale</div><div class="big" style="margin-top:16px">Mercoledì<br>23 dicembre</div>', center=False),
}
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
