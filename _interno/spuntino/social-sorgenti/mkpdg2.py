# Piatto del giorno: 2 varianti (Mattone, Comanda crema) + 3 idee nuove (Cerchio, Gennaro consiglia, Tabellone).
import asyncio
from playwright.async_api import async_playwright
from mkpdg import BASE, DATA as d, D
P = {}
def foot(col, sub, top=1590):
  return f'''<img class="a logo" src="logo.png" style="left:90px;top:{top}px">
<div class="a js" style="left:270px;top:{top+20}px;font-size:28px;line-height:1.5;color:{col}">Via Maggio 1 · Lugano · <b>091 971 05 02</b><br><span style="color:{sub}">Il menu della settimana sul sito</span></div>'''
G = '<div class="grain"></div></body></html>'
# 3 — MATTONE (variante di Notte): fondo a mattoni come il Palazzo Botta, tutto centrato, prezzo in un sigillo crema.
P['pdg-3-mattone'] = BASE + f'''<div class="a" style="inset:0;background:#8c3c20"></div>
<div class="a" style="inset:0;opacity:.22;background:repeating-linear-gradient(0deg,#3d160a 0 3px,transparent 3px 64px),repeating-linear-gradient(90deg,#3d160a 0 3px,transparent 3px 128px);"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(140,60,32,.2),rgba(30,10,4,.65))"></div>
<div class="a" style="left:80px;right:80px;top:300px;text-align:center;color:#f3ebdf">
 <div class="rg" style="font-size:60px">Piatto del giorno</div>
 <div class="js up" style="font-size:34px;font-weight:600;margin-top:22px;color:#f1c98a;letter-spacing:.16em">{d['giorno']} {d['data']}</div>
 <div class="fr" style="font-size:150px;line-height:.98;margin-top:150px">{d['nome']}</div>
 <div class="js" style="font-size:42px;line-height:1.35;margin:36px 50px 0;opacity:.85">{d['desc']}</div>
</div>
<div class="a" style="left:50%;top:1170px;width:300px;height:300px;margin-left:-150px;border-radius:50%;background:#f3ebdf;box-shadow:0 10px 30px rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#8c3c20;transform:rotate(-8deg)">
 <div class="fr" style="font-size:96px">{d['prezzo'].replace('.00','.–')}</div><div class="js up" style="font-size:22px;font-weight:600;margin-top:6px">CHF · take away</div><div class="js" style="font-size:22px">bevanda inclusa</div></div>
{foot('#f3ebdf','#f1c98a')}''' + G
# 4 — COMANDA CREMA (variante di Comanda): carta chiara, comanda dritta appesa con una molletta, timbro della data.
dash = '<div style="border-top:3px dashed #3b1a0b;opacity:.4;margin:40px 0"></div>'
P['pdg-4-comanda-crema'] = BASE + f'''<div class="a" style="inset:0;background:#efe3cf"></div>
<div class="a" style="left:150px;right:150px;top:360px;background:#fffaf0;box-shadow:0 18px 40px rgba(60,30,10,.22);padding:110px 64px 90px;color:#15120f;text-align:center">
 <div class="js up" style="font-size:30px;font-weight:600;letter-spacing:.32em;color:#8c3c20">Piatto del giorno</div>{dash}
 <div class="fr" style="font-size:128px;line-height:.98">{d['nome']}</div>
 <div class="js" style="font-size:38px;line-height:1.35;margin-top:30px;opacity:.8">{d['desc']}</div>{dash}
 <div class="js" style="display:flex;justify-content:space-between;align-items:baseline"><span class="up" style="font-size:24px;font-weight:600;text-align:left;line-height:1.5">Take away<br><span style="font-weight:400;text-transform:none;letter-spacing:.02em;font-size:28px">bevanda inclusa</span></span><span class="fr" style="font-size:84px">{d['prezzo']}<small class="js" style="font-size:24px;font-weight:600;margin-left:8px">CHF</small></span></div>
</div>
<div class="a" style="left:470px;top:320px;width:140px;height:70px;background:#c98d4a;border-radius:10px;box-shadow:0 6px 12px rgba(0,0,0,.25)"></div>
<div class="a js up" style="left:700px;top:240px;border:5px solid #b4532e;color:#b4532e;padding:16px 22px;font-size:30px;font-weight:600;letter-spacing:.12em;transform:rotate(7deg);background:rgba(255,250,240,.6);text-align:center;line-height:1.3">{d['giorno'][:3]}<br><span style="font-size:52px">{d['data'].split()[0]}.12</span></div>
{foot('#3b1a0b','#8c3c20')}''' + G
# 5 — IL CERCHIO: il cerchio a pennello del logo, enorme al centro, contiene il piatto. Come l'apertura del sito.
P['pdg-5-cerchio'] = BASE + f'''<div class="a" style="inset:0;background:#faf6ef"></div>
<div class="a" style="left:0;right:0;top:300px;text-align:center"><div class="js up" style="font-size:30px;font-weight:600;letter-spacing:.32em;color:#15120f">Piatto del giorno</div>
<div class="js up" style="font-size:34px;font-weight:600;color:#b4532e;margin-top:16px;letter-spacing:.14em">{d['giorno']} {d['data']}</div></div>
<img class="a" src="cerchio-oro.png" style="left:40px;top:480px;width:1000px;height:820px;transform:rotate(-4deg)">
<div class="a" style="left:150px;right:150px;top:560px;height:660px;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#2a130a">
 <div class="fr" style="font-size:136px;line-height:.98">{d['nome']}</div>
 <div class="js" style="font-size:38px;line-height:1.35;margin-top:30px">{d['desc']}</div></div>
<div class="a" style="left:0;right:0;top:1340px;text-align:center;color:#15120f"><span class="fr" style="font-size:96px">{d['prezzo']}</span><span class="js up" style="font-size:26px;font-weight:600;margin-left:10px">CHF</span>
<div class="js up" style="font-size:24px;font-weight:600;letter-spacing:.2em;margin-top:6px;color:#8c3c20">Take away · bevanda inclusa</div></div>
{foot('#15120f','#8c3c20',1600)}''' + G
# 6 — GENNARO CONSIGLIA: la mascotte vera (foto del sito) presenta il piatto con un fumetto.
P['pdg-6-gennaro'] = BASE + f'''<div class="a" style="inset:0;background:#b4532e"></div>
<div class="a" style="left:80px;top:290px;color:#f3ebdf"><div class="rg" style="font-size:60px">Piatto del giorno</div>
<div class="js up" style="font-size:34px;font-weight:600;margin-top:20px;color:#f8d9a0;letter-spacing:.14em">{d['giorno']} {d['data']}</div></div>
<div class="a" style="left:70px;right:70px;top:500px;background:#faf3e6;border-radius:44px;padding:60px 64px;color:#2a130a;box-shadow:0 14px 34px rgba(60,15,5,.3)">
 <div class="js" style="font-size:30px;font-style:italic;color:#8c3c20">Oggi Gennaro consiglia:</div>
 <div class="fr" style="font-size:124px;line-height:.98;margin-top:16px">{d['nome']}</div>
 <div class="js" style="font-size:38px;line-height:1.35;margin-top:24px;opacity:.85">{d['desc']}</div>
 <div style="display:flex;align-items:baseline;gap:22px;margin-top:34px"><span class="fr" style="font-size:88px">{d['prezzo']}</span><span class="js up" style="font-size:24px;font-weight:600">CHF · take away<br><span style="text-transform:none;letter-spacing:.02em;font-weight:400;font-size:28px">bevanda inclusa</span></span></div>
 <div style="position:absolute;right:250px;bottom:-40px;width:0;height:0;border-left:44px solid transparent;border-right:20px solid transparent;border-top:48px solid #faf3e6"></div>
</div>
<img class="a" src="gennaro.webp" style="right:60px;top:1150px;height:470px;filter:drop-shadow(0 10px 20px rgba(40,10,0,.35))">
{foot('#f3ebdf','#f8d9a0',1600)}''' + G
# 7 — TABELLONE: come il tabellone delle partenze a palette; il piatto "arriva" ogni giorno.
def flaps(t, n=11):
  rows, cur = [], ''
  for w in t.upper().split():
    if len(cur) + len(w) + (1 if cur else 0) > n: rows.append(cur); cur = w
    else: cur = (cur + ' ' + w).strip()
  rows.append(cur)
  out = ''
  for r in rows:
    r = r.ljust(n)
    out += '<div style="display:flex;gap:6px;margin-bottom:8px">' + ''.join(f'<span style="width:78px;height:112px;background:#1f1c19;border-radius:8px;display:flex;align-items:center;justify-content:center;font:600 76px/1 \'Josefin Sans\';color:#f1c98a;box-shadow:inset 0 -56px 0 rgba(0,0,0,.18),inset 0 -57px 0 #0d0b0a">{c if c != " " else ""}</span>' for c in r) + '</div>'
  return out
P['pdg-7-tabellone'] = BASE + f'''<div class="a" style="inset:0;background:#2b2622"></div>
<div class="a js up" style="left:72px;top:290px;font-size:24px;font-weight:600;letter-spacing:.2em;color:#f3ebdf;opacity:.8">Piatto del giorno · {d['giorno']} {d['data']}</div>
<div class="a" style="left:72px;top:360px;padding:26px;background:#141210;border-radius:14px">{flaps(d['nome'])}</div>
<div class="a js" style="left:76px;right:120px;top:{360+60+120*len([1 for _ in range(1+len(d['nome'])//11)])+10}px;font-size:42px;line-height:1.35;color:#f3ebdf;opacity:.85">{d['desc']}</div>
<div class="a" style="left:72px;top:930px;display:flex;align-items:center;gap:30px"><div style="padding:22px 34px;background:#f1c98a;border-radius:12px"><span class="fr" style="font-size:96px;color:#141210">{d['prezzo']}</span><span class="js up" style="font-size:26px;font-weight:600;margin-left:10px;color:#141210">CHF</span></div>
<div class="js" style="font-size:32px;line-height:1.4;color:#f3ebdf"><b class="up" style="letter-spacing:.14em">Take away</b><br>bevanda inclusa</div></div>
{foot('#f3ebdf','#f1c98a')}''' + G
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(600); await pg.screenshot(path=k+'.png')
    await b.close()
asyncio.run(main())
