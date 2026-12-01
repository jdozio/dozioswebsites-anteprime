# Le 3 composizioni (A cerchio, B editoriale, C pellicola) applicate a Gennaro, fondue, brunch, vino.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
def page(img, body, dark=False, pos='center', grade=''):
  col = '#3b1a0b' if dark else '#f3ebdf'
  sh = 'none' if dark else '0 2px 20px rgba(30,12,4,.55)'
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>
.t{{position:absolute;color:{col};text-shadow:{sh}}}
.rg{{font-family:'Righteous';text-transform:uppercase;line-height:.86}}
.fr{{font-family:'Fraunces';font-weight:300;letter-spacing:-.02em;line-height:1}}
.sc{{font-family:'Sacramento';line-height:.85}}
.lab{{font:600 30px/1 'Josefin Sans';letter-spacing:.32em;text-transform:uppercase}}
.inf{{font:400 26px/1.55 'Josefin Sans';letter-spacing:.22em;text-transform:uppercase}}
.blob{{position:absolute;transform:rotate(-6deg);filter:drop-shadow(0 4px 16px rgba(0,0,0,.3))}}
.bigd{{color:#2a130a!important;text-shadow:none!important;font-weight:400!important}}
.vert{{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}}
.rule{{border-top:1.5px solid {col}}}
.row{{display:flex;justify-content:space-between}}
.row[style*="bottom"]{{right:250px!important}}
.frame{{position:absolute;inset:56px;border:2px solid {col};opacity:.85}}
.edge{{position:absolute;left:56px;right:56px;display:flex;justify-content:space-between;font:600 20px/1 'Josefin Sans';letter-spacing:.3em;color:{'#8c3c20' if dark else '#d8a64c'}}}
</style></head><body><div class="bg" style="background-image:url({img});background-position:{pos}"></div>
<div class="grade" style="background:{grade or 'transparent'}"></div>{body}<img class="stamp" src="logo.png" style="width:124px;right:84px;bottom:84px"><div class="grain" style="opacity:.14"></div></body></html>'''
def blob(l,t,w,h): return f'<img class="blob" src="cerchio-oro.png" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px">'
def edges(top, bot):
  f = lambda a: ''.join(f'<span>{x}</span>' for x in a)
  return f'<div class="frame"></div><div class="edge" style="top:20px">{f(top)}</div><div class="edge" style="bottom:20px">{f(bot)}</div>'
TOPG = 'linear-gradient(160deg,rgba(20,10,5,.55),transparent 55%)'
BOTG = 'linear-gradient(0deg,rgba(15,8,4,.85),rgba(15,8,4,.4) 30%,transparent 50%)'
P = {}
# ---------------- GENNARO (g5) ----------------
P['gennaro-A'] = page('g5.png', blob(16,40,720,300) + '''
<div class="t fr bigd" style="left:110px;top:118px;font-size:140px">Gennaro</div>
<div class="t sc" style="left:84px;top:370px;font-size:112px">il padrone<br><span style="margin-left:40px">di casa</span></div>
<div class="t rg" style="left:84px;top:650px;font-size:76px">Spuntino<br>2.0</div>
<div class="t inf" style="left:88px;top:820px">Ti aspetta in<br>Via Maggio 1</div>''', grade=TOPG)
P['gennaro-B'] = page('g5.png', '''
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:200px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;top:330px;font-size:92px;line-height:1.02">Il padrone<br>di casa.</div>
<div class="t sc" style="left:96px;top:545px;font-size:84px;color:#d8a64c">Gennaro</div>
<div class="t inf rule row" style="left:90px;right:90px;bottom:120px;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;padding-top:22px"><span>TI ASPETTA</span><span>VIA MAGGIO 1</span></div>''', grade=TOPG+','+BOTG)
P['gennaro-C'] = page('g5.png', edges(['▸ 05A','SPUNTINO 2.0','400 ▸ 06'],['CASSARATE','IL PADRONE DI CASA','LUGANO']) + '''
<div class="t rg vert" style="left:88px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:280px;top:96px;font-size:118px">il padrone di casa</div>
<div class="t fr" style="left:290px;top:215px;font-size:72px">Gennaro</div>''', grade='linear-gradient(90deg,rgba(15,8,4,.45),transparent 40%),'+TOPG)
# ---------------- FONDUE (n2f) ----------------
P['fondue-A'] = page('n2f.png', '''<div class="t lab" style="left:96px;top:112px">Fondue chinoise</div>''' + blob(20,160,660,380) + '''
<div class="t fr bigd" style="left:104px;top:288px;font-size:116px">a volontà</div>
<div class="t sc" style="left:150px;top:540px;font-size:104px">salse fatte in casa</div>
<div class="t rg" style="left:84px;top:690px;font-size:66px">Spuntino<br>2.0</div>
<div class="t inf" style="left:88px;top:835px;color:#e9b866;font-weight:600">Prenota su WhatsApp</div>''', grade=TOPG)
P['fondue-B'] = page('n2f.png', '''
<div class="t rg" style="left:90px;top:84px;font-size:88px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:196px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;top:300px;font-size:104px;line-height:1.02">Fondue<br>chinoise<br>a volontà.</div>
<div class="t sc" style="left:96px;top:640px;font-size:66px;color:#e9b866">manzo marinato,<br>classico e cervo</div>
<div class="t inf rule row" style="left:90px;right:90px;bottom:120px;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;padding-top:22px"><span>PRENOTA</span><span>SU WHATSAPP</span></div>''', grade=TOPG+','+BOTG)
P['fondue-C'] = page('n2f.png', edges(['▸ 02A','SPUNTINO 2.0','400 ▸ 03'],['CASSARATE','PRENOTA SU WHATSAPP','LUGANO']) + '''
<div class="t rg vert" style="left:88px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:270px;top:250px;font-size:112px">fondue<br>chinoise</div>
<div class="t fr" style="left:280px;top:470px;font-size:84px">a volontà</div>
<div class="t inf" style="left:284px;top:580px;font-weight:600">Manzo · cervo</div>''', grade='linear-gradient(90deg,rgba(15,8,4,.5),transparent 45%)')
# ---------------- BRUNCH (n3) — testo scuro ----------------
P['brunch-A'] = page('n3.png', '''<div class="t lab" style="left:96px;top:112px">Sunday brunch</div>''' + blob(36,160,480,340) + '''
<div class="t fr bigd" style="left:96px;top:262px;font-size:156px">10:30</div>
<div class="t sc" style="left:96px;top:530px;font-size:84px;color:#8c3c20">brunch,<br>bubbles<br><span style="margin-left:30px">&amp; sun</span></div>
<div class="t rg" style="left:84px;top:770px;font-size:76px">Spuntino<br>2.0</div>
<div class="t inf" style="left:88px;top:932px">Domenica<br>fino alle 15:00</div>''', dark=True)
P['brunch-B'] = page('n3.png', '''
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:200px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;top:320px;font-size:118px;line-height:1.02">Sunday<br>brunch.</div>
<div class="t sc" style="left:96px;top:575px;font-size:70px;color:#b4532e">brunch, bubbles<br>&amp; sun</div>
<div class="t inf rule" style="left:90px;width:400px;top:800px;font:600 30px/1.5 'Josefin Sans';letter-spacing:.16em;padding-top:22px">DOMENICA<br>10:30 – 15:00</div>''', dark=True)
P['brunch-C'] = page('n3.png', edges(['▸ 03A','SPUNTINO 2.0','400 ▸ 04'],['CASSARATE','BRUNCH, BUBBLES & SUN','LUGANO']) + '''
<div class="t rg vert" style="left:88px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:270px;top:110px;font-size:118px">sunday brunch</div>
<div class="t fr" style="left:280px;top:330px;font-size:96px">10:30</div>
<div class="t inf" style="left:284px;top:445px;font-weight:600">– 15:00<br><span style="font-weight:400">Domenica</span></div>''', dark=True)
# ---------------- VINO (vino.webp) ----------------
P['vino-A'] = page('vino.webp', '''<div class="t lab" style="left:96px;top:100px">Aperitivo e</div>''' + blob(30,140,380,270) + '''
<div class="t fr bigd" style="left:92px;top:212px;font-size:118px">tapas</div>
<div class="t sc" style="left:130px;top:405px;font-size:100px">&amp; smile</div>
<div class="t rg" style="left:84px;bottom:150px;font-size:84px">Spuntino 2.0</div>
<div class="t inf" style="left:88px;bottom:96px">Lun – Ven · Via Maggio 1, Lugano</div>''', grade='linear-gradient(0deg,rgba(10,6,4,.7),transparent 30%)')
P['vino-B'] = page('vino.webp', '''
<div class="t rg" style="left:0;right:0;top:84px;text-align:center;font-size:96px;line-height:1">Spuntino 2.0</div>
<div class="t inf rule row" style="left:90px;right:90px;top:200px;font-size:22px;letter-spacing:.3em;padding-top:16px"><span>Lugano</span><span>Cassarate</span><span>Via Maggio 1</span></div>
<div class="t fr" style="left:88px;bottom:300px;font-size:120px;line-height:1">Aperitivo<br>&amp; tapas.</div>
<div class="t sc" style="left:96px;bottom:212px;font-size:72px;color:#d8a64c">dal primo caffè all'ultimo brindisi</div>
<div class="t inf rule row" style="left:90px;right:90px;bottom:120px;font:600 30px/1 'Josefin Sans';letter-spacing:.16em;padding-top:22px"><span>LUN – VEN</span><span>07:00 – 24:00</span></div>''', grade='linear-gradient(180deg,rgba(10,6,4,.5),transparent 24%),'+BOTG)
P['vino-C'] = page('vino.webp', edges(['▸ 04A','SPUNTINO 2.0','400 ▸ 05'],['CASSARATE','07:00 ▸ 24:00','LUGANO']) + '''
<div class="t rg vert" style="right:84px;top:96px;font-size:120px;line-height:.9">Spuntino 2.0</div>
<div class="t sc" style="left:100px;top:96px;font-size:108px">aperitivo<br><span style="margin-left:40px">&amp; tapas</span></div>
<div class="t fr" style="left:104px;top:300px;font-size:84px">07—24</div>
<div class="t inf" style="left:108px;top:400px;font-weight:600">Lun – Ven</div>''', grade='linear-gradient(160deg,rgba(10,6,4,.6),transparent 45%)')
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(500); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
