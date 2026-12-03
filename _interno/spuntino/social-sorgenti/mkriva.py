# Stile "RivaEst": foto still-life con parola-oggetto, info piccole agli angoli. Storia 1080x1920 + post 1080x1350 (stessa foto, ritaglio centrale).
import asyncio, os, sys
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
SUF = sys.argv[1] if len(sys.argv) > 1 else ''   # '' = foto ChatGPT, '-hq' = foto ingrandita AI
CSS = '''<style>@font-face{font-family:J;src:url(JosefinSans.ttf)}@font-face{font-family:R;src:url(Righteous.ttf)}
*{margin:0}body{position:relative;overflow:hidden;font-family:J}
.a{position:absolute}.c{text-transform:uppercase;font-size:30px;line-height:1.25;letter-spacing:.06em}.c b{font-weight:700}
.tag{left:90px;right:90px;display:flex;justify-content:space-between;text-transform:uppercase;font-size:28px;letter-spacing:.12em}
.big{left:0;right:0;text-align:center;font-weight:700;font-size:58px;letter-spacing:-.01em}
.sub{left:0;right:0;text-align:center;font-size:30px}
.logo{width:120px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.3)}
</style>'''
def page(img, W, H, y0, col, d, top, bot):
  tg = ''.join(f'<span>{w}</span>' for w in d['tag'])
  return f'''<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body style="width:{W}px;height:{H}px">
<img class="a" src="{img}" style="left:0;top:{-y0}px;width:1080px;height:1920px">
<div class="a c" style="left:90px;top:{top}px;color:{col}">{d['tl']}</div>
<div class="a c" style="right:90px;top:{top}px;text-align:right;color:{col}">{d['tr']}</div>
<img class="a logo" src="logo.png" style="left:480px;top:{top-14}px">
<div class="a tag" style="top:{top+142}px;color:{col};{d.get('alt','')}">{tg}</div>
<div class="a big" style="top:{top+184}px;color:{col};{d.get('al','')}">{d['big']}</div>
<div class="a sub" style="top:{top+254}px;color:{col};{d.get('als','')}">{d['sub']}</div>
<div class="a c" style="left:90px;bottom:{bot}px;color:{col}">Via Maggio 1,<br><b>Lugano</b></div>
<div class="a c" style="right:90px;bottom:{bot}px;text-align:right;color:{col}">Cassarate<br><b>Spuntino 2.0</b></div>
</body></html>'''
X = {
 'riva-fondue': ('fondue', '#f6cba6', 360, dict(tl='<b>Su</b><br>prenotazione', tr='<b>Salse</b><br>fatte in casa',
   tag=['Manzo','·','Manzo marinato','·','Cervo'], big='Fondue chinoise a volontà', sub='Prenota su WhatsApp')),
 'riva-natale': ('natale', '#ecd08e', 300, dict(tl='<b>Buffet natalizio</b><br>offerto', tr='<b>Dalle</b><br>17:00',
   tag=['Aperitivo','di','Natale'], big='Mercoledì 23 dicembre', sub='Vi aspettiamo per brindare', al='text-align:left;left:90px;right:auto;font-size:50px', alt='justify-content:flex-start;gap:30px', als='text-align:left;left:90px;right:auto')),
 'riva-morning': ('morning', '#5b3a0f', 270, dict(tl='<b>DJ set</b><br>+ breakfast & lunch', tr='<b>Domenica</b><br>dalle 10:00',
   tag=['Breakfast','·','DJ','·','Lunch'], big='Morning Clubbing', sub='Spuntino 2.0 · Lugano')),
}
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, (img, col, y0, d) in X.items():
      src = img + SUF + '.png'
      for fmt, W, H, yy, top, bot in [('storia', 1080, 1920, 0, 262, 300), ('post', 1080, 1350, y0, 64, 64)]:
        pg = await b.new_page(viewport={'width': W, 'height': H})
        fn = f'{k}-{fmt}{SUF}'
        open(fn + '.html', 'w').write(page(src, W, H, yy, col, d, top, bot))
        await pg.goto(D + fn + '.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=fn + '.png'); await pg.close()
    await b.close()
asyncio.run(main())
