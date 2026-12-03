# Wine & tapas (storie 1080x1920): 4 impaginazioni stile Pinard + 1 stile Pallanza. Foto intere, nessun ritaglio.
import asyncio, os, re
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
G = re.search(r'background-image:url\("(data:image[^"]*)"\)', open('post.css').read()).group(1)
BASE = '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Righteous;src:url(Righteous.ttf)}@font-face{font-family:Sacramento;src:url(Sacramento.ttf)}
@font-face{font-family:J;src:url(JosefinSans.ttf)}@font-face{font-family:Fraunces;src:url(Fraunces.ttf)}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden}.a{position:absolute}
.t{color:#f3ebdf;text-shadow:0 2px 18px rgba(40,10,5,.5)}
.rg{font-family:Righteous;text-transform:uppercase;line-height:.86}.sc{font-family:Sacramento;line-height:.85}
.fr{font-family:Fraunces;font-weight:300;letter-spacing:-.02em;line-height:1}.js{font-family:J}.up{text-transform:uppercase}
.grain{position:absolute;inset:0;background-image:url("GRAIN");mix-blend-mode:overlay;opacity:.12}
.stamp{position:absolute;right:84px;bottom:300px;width:124px;border-radius:50%;box-shadow:0 4px 16px rgba(0,0,0,.35)}
</style></head><body><img class="a" src="IMG" style="inset:0;width:1080px;height:1920px">'''.replace('GRAIN', G)
END = '<img class="stamp" src="logo.png"><div class="grain"></div></body></html>'
U = '<svg width="520" height="30" viewBox="0 0 520 30" style="display:block;margin:6px 0 0 -8px"><path d="M4 22 C 156 8, 338 6, 516 12" stroke="#f3ebdf" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>'
TOPG = '<div class="a" style="inset:0;background:linear-gradient(165deg,rgba(40,8,4,.35),transparent 55%)"></div>'
B = BASE.replace('IMG', 'wine-pinard.png')
P = {}
P['wine-pinard-P'] = B + TOPG + f'''
<div class="a t rg" style="left:80px;top:270px;font-size:160px">Spuntino<br>2.0</div>
<div class="a t sc" style="left:84px;top:575px;font-size:116px;transform:rotate(-5deg);transform-origin:left top">wine &amp; tapas{U}</div>
<div class="a t js" style="left:84px;top:790px;font:600 50px/1 J;letter-spacing:.03em"><span style="font-size:30px;letter-spacing:.14em;margin-right:18px">LUN – VEN</span>17:00 – 24:00</div>
<div class="a t js up" style="left:84px;top:862px;font-size:28px;line-height:1.5;letter-spacing:.16em">Via Maggio 1<br>Lugano</div>''' + END
P['wine-pinard-A'] = B + TOPG + f'''
<div class="a t js up" style="left:96px;top:270px;font:600 30px/1 J;letter-spacing:.32em">Lun – Ven</div>
<img class="a" src="cerchio-oro.png" style="left:30px;top:310px;width:640px;height:360px;transform:rotate(-6deg);filter:drop-shadow(0 4px 16px rgba(0,0,0,.3))">
<div class="a fr" style="left:110px;top:405px;font-size:160px;font-weight:400;color:#2a130a">17–24</div>
<div class="a t sc" style="left:96px;top:690px;font-size:120px;transform:rotate(-5deg)">wine &amp; tapas</div>
<div class="a t rg" style="left:84px;top:880px;font-size:76px">Spuntino 2.0</div>
<div class="a t js up" style="left:88px;top:965px;font-size:26px;letter-spacing:.22em">Via Maggio 1 · Lugano</div>''' + END
P['wine-pinard-B'] = B + '<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(40,8,4,.45),transparent 28%),linear-gradient(0deg,rgba(15,5,3,.75),transparent 22%)"></div>' + '''
<div class="a t rg" style="left:0;right:0;top:270px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="a t js up" style="left:90px;right:90px;top:386px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.3em;border-top:1.5px solid #f3ebdf;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="a t fr" style="left:88px;top:490px;font-size:128px;line-height:1">Wine<br>&amp; tapas.</div>
<div class="a t sc" style="left:96px;top:770px;font-size:76px;color:#f1c98a">dal lunedì al venerdì</div>
<div class="a t js" style="left:90px;right:250px;top:1560px;display:flex;justify-content:space-between;font:600 30px/1 J;letter-spacing:.16em;border-top:1.5px solid rgba(243,235,223,.6);padding-top:22px"><span>LUN – VEN</span><span>17:00 – 24:00</span></div>''' + END
edge = lambda top, items: f'<div class="a js up" style="left:56px;right:56px;top:{top}px;display:flex;justify-content:space-between;font:600 20px/1 J;letter-spacing:.3em;color:#f1c98a">' + ''.join(f'<span>{i}</span>' for i in items) + '</div>'
P['wine-pinard-C'] = B + '<div class="a" style="inset:0;background:linear-gradient(90deg,rgba(30,6,3,.45),transparent 45%)"></div>' + '''
<div class="a" style="left:56px;right:56px;top:240px;bottom:270px;border:2px solid rgba(243,235,223,.85)"></div>''' + edge(206, ['▸ 17A','SPUNTINO 2.0','400 ▸ 24']) + edge(1664, ['CASSARATE','VIA MAGGIO 1','LUGANO']) + '''
<div class="a t rg" style="left:88px;top:290px;font-size:120px;line-height:.9;writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap">Spuntino 2.0</div>
<div class="a t sc" style="left:270px;top:290px;font-size:118px">wine<br><span style="margin-left:40px">&amp; tapas</span></div>
<div class="a t fr" style="left:280px;top:520px;font-size:100px">17—24</div>
<div class="a t js up" style="left:284px;top:640px;font:600 26px/1.6 J;letter-spacing:.24em">Lun – Ven<br><span style="font-weight:400">Via Maggio 1 · Lugano</span></div>''' + END
# PALLANZA
col = '#f2d3c3'
P['wine-pallanza-storia'] = BASE.replace('IMG', 'wine-pallanza-foto.png') + f'''
<img class="a" src="logo.png" style="left:480px;top:248px;width:120px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.3)">
<div class="a js up" style="left:90px;top:262px;font-size:30px;line-height:1.25;letter-spacing:.06em;color:{col}"><b>Dal lunedì</b><br>al venerdì</div>
<div class="a js up" style="right:90px;top:262px;text-align:right;font-size:30px;line-height:1.25;letter-spacing:.06em;color:{col}"><b>Dalle 17</b><br>alle 24</div>
<div class="a js up" style="left:90px;right:90px;top:404px;display:flex;justify-content:space-between;font-size:28px;letter-spacing:.12em;color:{col}"><span>Wine</span><span>·</span><span>Tapas</span><span>·</span><span>Aperitivo</span></div>
<div class="a js" style="left:0;right:0;top:446px;text-align:center;font-weight:700;font-size:58px;color:{col}">Wine &amp; Tapas</div>
<div class="a js" style="left:0;right:0;top:516px;text-align:center;font-size:30px;color:{col}">Via Maggio 1 · 6900 Lugano</div>
<div class="a js up" style="left:90px;bottom:165px;font-size:30px;line-height:1.25;letter-spacing:.06em;color:{col}">Via Maggio 1,<br><b>Lugano</b></div>
<div class="a js up" style="right:90px;bottom:165px;text-align:right;font-size:30px;line-height:1.25;letter-spacing:.06em;color:{col}">Cassarate<br><b>Spuntino 2.0</b></div></body></html>'''
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(600); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
