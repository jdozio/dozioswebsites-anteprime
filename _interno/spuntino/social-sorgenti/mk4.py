import asyncio
from playwright.async_api import async_playwright
def UL(w,c='#f3ebdf'):return f'<svg width="{w}" height="40" viewBox="0 0 {w} 40"><path d="M6 30 C {w*.27:.0f} 12, {w*.63:.0f} 8, {w-8} 16" stroke="{c}" stroke-width="4.5" fill="none" stroke-linecap="round"/></svg>'
def H(bg,grade,body,ttl='top:235px;font-size:190px'):
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>body{{height:1920px}}.stamp{{bottom:330px;right:80px;width:170px}}.scr{{font-size:112px}}.info{{font-size:38px}}.addr{{font-size:30px}}.ttl,.scr,.info,.addr{{text-shadow:0 2px 20px rgba(0,0,0,.35)}}</style></head><body>
<div class="bg" style="{bg}"></div><div class="grade" style="background:{grade}"></div><div class="ttl" style="{ttl}">Spuntino<br>2.0</div>{body}<img class="stamp" src="logo.png"><div class="grain"></div></body></html>'''
P={
'story-brand':H("background-image:url(insegna.webp);background-position:50% 55%;inset:-80px;filter:blur(16px) saturate(1.3) brightness(1.05)","linear-gradient(180deg,rgba(30,15,5,.45),transparent 50%,rgba(30,15,5,.4))",
 f'<div class="scr" style="top:640px">breakfast, lunch<br><span style="margin-left:60px">aperitivi &amp; smile</span>{UL(600)}</div><div class="info" style="top:985px">LUN – VEN · 07:00 – 24:00</div><div class="addr" style="top:1060px">Via Maggio 1<br>Lugano</div>'),
'story-aperitivo':H("background-image:url(vino.webp);background-position:58% 70%;filter:saturate(1.1) contrast(1.05) sepia(.12)","linear-gradient(180deg,rgba(10,14,22,.6),rgba(10,14,22,0) 50%),linear-gradient(90deg,rgba(10,12,18,.45),transparent 55%)",
 f'<div class="scr" style="top:640px">aperitivo e tapas{UL(600)}</div><div class="info" style="top:860px">07:00 – 24:00</div><div class="addr" style="top:935px">Via Maggio 1<br>Lugano</div>'),
'story-fondue':H("background-image:url(n2f.png);background-size:auto 100%;background-position:92% 50%","linear-gradient(180deg,rgba(0,0,0,.15),transparent 40%)",
 f'<div class="scr" style="top:610px;font-size:104px">fondue chinoise<br><span style="margin-left:130px">a volontà</span>{UL(440)}</div><div class="info" style="top:880px;font-size:30px">MANZO MARINATO, CLASSICO E CERVO</div><div class="addr" style="top:935px;font-size:27px;color:#e9b866">Prenota su WhatsApp</div><style>.stamp{{right:auto!important;left:92px;bottom:auto!important;top:1010px;width:150px!important}}</style>','top:290px;font-size:156px'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
    for k,h in P.items():
      open(k+'.html','w').write(h);await pg.goto('file:///home/claude/ig/'+k+'.html');await pg.wait_for_timeout(600);await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
