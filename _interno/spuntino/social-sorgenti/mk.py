import asyncio
from playwright.async_api import async_playwright
U='<svg width="520" height="40" viewBox="0 0 520 40"><path d="M6 30 C 140 12, 330 8, 512 16" stroke="#f3ebdf" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
H=lambda body:f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"></head><body>{body}<div class="grain"></div></body></html>'
TT='<div class="ttl">Spuntino<br>2.0</div>'
P={
'01-aperitivo':H(f'''<div class="bg" style="background-image:url(vino.webp);background-position:60% 70%;filter:saturate(1.1) contrast(1.05) sepia(.12)"></div>
<div class="grade" style="background:linear-gradient(180deg,rgba(10,14,22,.55),rgba(10,14,22,0) 45%),linear-gradient(90deg,rgba(10,12,18,.45),transparent 55%)"></div>{TT}
<div class="scr" style="top:440px">aperitivo e tapas{U}</div>
<div class="info" style="top:660px">07:00 – 24:00</div>
<div class="addr" style="top:716px">Via Maggio 1<br>Lugano</div><img class="stamp" src="logo.png">'''),
'02-morning':H(f'''<div class="bg" style="background-image:url(dj.webp);background-position:50% 80%;filter:saturate(.9) contrast(1.1) sepia(.25) brightness(.95)"></div>
<div class="grade" style="background:linear-gradient(180deg,rgba(21,18,15,.9),rgba(21,18,15,.75) 52%,rgba(21,18,15,.15) 75%),linear-gradient(0deg,rgba(180,83,46,.25),transparent 40%)"></div>{TT}
<div class="scr" style="top:440px">morning clubbing{U}</div>
<div class="info" style="top:660px">DOMENICA · DALLE 10:00</div>
<div class="addr" style="top:716px">DJ set · breakfast &amp; lunch<br>Via Maggio 1 · Lugano</div><img class="stamp" src="logo.png">'''),
'03-fondue':H(f'''<div class="bg" style="background:#9a3a1f"></div>
<div class="grade" style="background:radial-gradient(80% 60% at 70% 75%,rgba(255,170,110,.25),transparent 70%),repeating-linear-gradient(180deg,rgba(0,0,0,.0) 0 58px,rgba(0,0,0,.10) 58px 64px)"></div>{TT}
<div class="scr" style="top:440px">fondue chinoise<br><span style="margin-left:120px">a volontà</span>{U}</div>
<div class="info" style="top:760px;font-size:30px;line-height:1.6">MANZO MARINATO<br>MANZO CLASSICO<br>CERVO<br><span style="font-weight:400;opacity:.85">SALSE FATTE IN CASA E CONTORNI</span></div>
<div class="addr" style="top:1110px">Prenotazioni<br>091 971 05 02</div>
<img src="cerchio.png" style="position:absolute;right:-170px;top:900px;width:540px;opacity:.95;transform:rotate(-12deg)">
<div style="position:absolute;right:-20px;top:1090px;width:360px;text-align:center;color:#9a3a1f;font:600 22px/1.5 'Josefin Sans';letter-spacing:.2em">[ QUI LA FOTO<br>DELLA CHINOISE<br>GENERATA CON CHAT ]</div>'''),
'04-brand':H(f'''<div class="bg" style="background-image:url(insegna.webp);background-position:50% 55%;filter:blur(14px) saturate(1.3) brightness(1.05);transform:scale(1.1)"></div>
<div class="grade" style="background:linear-gradient(180deg,rgba(30,15,5,.45),transparent 50%,rgba(30,15,5,.35))"></div>{TT}
<div class="scr" style="top:440px">breakfast, lunch<br><span style="margin-left:60px">aperitivi &amp; smile</span>{U}</div>
<div class="info" style="top:770px">LUN – VEN · 07:00 – 24:00</div>
<div class="addr" style="top:826px">Via Maggio 1<br>Lugano</div><img class="stamp" src="logo.png">'''),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for k,h in P.items():
      open(k+'.html','w').write(h);await pg.goto('file:///home/claude/ig/'+k+'.html');await pg.wait_for_timeout(500)
      await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
