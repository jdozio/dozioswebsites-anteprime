import asyncio
from playwright.async_api import async_playwright
U='<svg width="560" height="40" viewBox="0 0 560 40"><path d="M6 30 C 150 12, 350 8, 552 16" stroke="#f3ebdf" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
def H(bg,grade,body):
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>body{{height:1920px}}.ttl{{top:290px;font-size:190px}}.stamp{{bottom:330px;right:80px;width:170px}}</style></head><body>
<div class="bg" style="{bg}"></div><div class="grade" style="background:{grade}"></div><div class="ttl">Spuntino<br>2.0</div>{body}<img class="stamp" src="logo.png"><div class="grain"></div></body></html>'''
P={
'story-brand':H("background-image:url(insegna.webp);background-position:50% 55%;inset:-80px;filter:blur(16px) saturate(1.3) brightness(1.05)","linear-gradient(180deg,rgba(30,15,5,.45),transparent 50%,rgba(30,15,5,.4))",
 f'<div class="scr" style="top:660px">breakfast, lunch<br><span style="margin-left:60px">aperitivi &amp; smile</span>{U}</div><div class="info" style="top:990px;font-size:38px">LUN – VEN · 07:00 – 24:00</div><div class="addr" style="top:1055px;font-size:30px">Via Maggio 1<br>Lugano</div>'),
'story-aperitivo':H("background-image:url(vino.webp);background-position:58% 70%;filter:saturate(1.1) contrast(1.05) sepia(.12)","linear-gradient(180deg,rgba(10,14,22,.6),rgba(10,14,22,0) 50%),linear-gradient(90deg,rgba(10,12,18,.45),transparent 55%)",
 f'<div class="scr" style="top:660px">aperitivo e tapas{U}</div><div class="info" style="top:880px;font-size:38px">07:00 – 24:00</div><div class="addr" style="top:945px;font-size:30px">Via Maggio 1<br>Lugano</div>'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
    for k,h in P.items():
      open(k+'.html','w').write(h);await pg.goto('file:///home/claude/ig/'+k+'.html');await pg.wait_for_timeout(600);await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
