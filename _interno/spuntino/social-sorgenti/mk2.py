import asyncio
from playwright.async_api import async_playwright
U='<svg width="560" height="40" viewBox="0 0 560 40"><path d="M6 30 C 150 12, 350 8, 552 16" stroke="#f3ebdf" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
def H(img,body,shade='rgba(20,10,5,.35)'):
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>.ttl,.scr,.info,.addr{{text-shadow:0 2px 18px rgba(40,15,5,.45)}}</style></head><body>
<div class="bg" style="background-image:url({img})"></div><div class="grade" style="background:linear-gradient(165deg,{shade},transparent 55%)"></div>
<div class="ttl">Spuntino<br>2.0</div>{body}<img class="stamp" src="logo.png"><div class="grain" style="opacity:.14"></div></body></html>'''
P={
'n2-fondue':H('n2f.png','<div class="scr" style="top:525px;font-size:92px">fondue chinoise<br><span style="margin-left:120px">a volontà</span><svg width="380" height="34" viewBox="0 0 380 34"><path d="M6 26 C 100 10, 240 6, 374 14" stroke="#f3ebdf" stroke-width="4" fill="none" stroke-linecap="round"/></svg></div><div class="addr" style="top:745px;font-size:24px;color:#e9b866">Prenota su WhatsApp</div><div class="info" style="top:795px;font-size:28px;line-height:1.5">MANZO MARINATO<br>CLASSICO · CERVO</div>','rgba(0,0,0,.2)').replace('<div class="ttl">','<div class="ttl" style="top:195px;font-size:170px">'),
'n3-brunch':H('n3.png',f'<div class="scr" style="top:440px">sunday<br><span style="margin-left:50px">brunch</span><svg width="300" height="34" viewBox="0 0 300 34"><path d="M6 26 C 80 10, 190 6, 294 14" stroke="#f3ebdf" stroke-width="4" fill="none" stroke-linecap="round"/></svg></div><div class="info" style="top:730px">DOMENICA<br>10:30 – 15:00</div><div class="addr" style="top:835px">Brunch, bubbles<br>&amp; sun</div>','rgba(10,40,70,.18)'),
'n4-morning':H('n4.png',f'<div class="scr" style="top:440px">morning clubbing{U.replace("#f3ebdf","#3b1a0b")}</div><div class="info" style="top:640px">DOMENICA · DALLE 10:00</div><div class="addr" style="top:696px">DJ set<br>breakfast &amp; lunch<br>Via Maggio 1</div>','rgba(255,255,255,0)').replace('<style>','<style>.ttl,.scr,.info,.addr{color:#3b1a0b!important;text-shadow:none!important}'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for k,h in P.items():
      open(k+'.html','w').write(h);await pg.goto('file:///home/claude/ig/'+k+'.html');await pg.wait_for_timeout(500);await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
