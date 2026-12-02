# Piatto del giorno: 3 proposte di grafica fissa (storia 1080x1920). Cambiano solo i dati in DATA.
import asyncio, os
from playwright.async_api import async_playwright
D = 'file://' + os.getcwd() + '/'
DATA = dict(giorno='mercoledì', data='2 dicembre', nome='Pulled Pork 2.0',
  desc='Panuozzo con pulled pork, cavolo marinato e patatine fritte', prezzo='21.00')
BASE = '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Righteous;src:url(Righteous.ttf)}@font-face{font-family:Sacramento;src:url(Sacramento.ttf)}
@font-face{font-family:'Josefin Sans';src:url(JosefinSans.ttf)}@font-face{font-family:Fraunces;src:url(Fraunces.ttf)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden}
.a{position:absolute}.rg{font-family:Righteous;text-transform:uppercase;line-height:.88}
.sc{font-family:Sacramento;line-height:.9}.fr{font-family:Fraunces;font-weight:400;letter-spacing:-.02em;line-height:1}
.js{font-family:'Josefin Sans'}.up{text-transform:uppercase;letter-spacing:.22em}
.grain{position:absolute;inset:0;background-image:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\");mix-blend-mode:overlay;opacity:.18;pointer-events:none}
.logo{width:150px;border-radius:50%;box-shadow:0 4px 18px rgba(0,0,0,.35)}
</style></head><body>'''
def foot(col, top=1585):
  return f'''<img class="a logo" src="logo.png" style="left:90px;top:{top}px">
<div class="a js" style="left:270px;top:{top+34}px;font-size:30px;line-height:1.45;color:{col}">Via Maggio 1 · Lugano<br><b>091 971 05 02</b></div>'''
d = DATA
P = {}
# 1 — NOTTE (v2, alleggerita): data chiara, piatto enorme, prezzo nella macchia oro. Niente corsivo.
P['pdg-1-notte'] = BASE + f'''<div class="a" style="inset:0;background:radial-gradient(ellipse at 30% 30%,#3a2418,#15120f 65%)"></div>
<div class="a rg" style="left:90px;top:300px;font-size:66px;color:#f3ebdf">Piatto del giorno</div>
<div class="a js up" style="left:94px;top:392px;font-size:36px;color:#d8a64c;font-weight:600;letter-spacing:.16em">{d['giorno']} {d['data']}</div>
<div class="a" style="left:88px;right:80px;top:640px;height:430px;display:flex;flex-direction:column;justify-content:center"><div class="fr" style="font-size:156px;color:#f3ebdf;line-height:.98">{d['nome']}</div>
<div class="js" style="margin:34px 60px 0 6px;font-size:42px;line-height:1.35;color:#f3ebdf;opacity:.78">{d['desc']}</div></div>
<img class="a" src="cerchio-oro.png" style="left:56px;top:1150px;width:470px;height:300px;transform:rotate(-5deg)">
<div class="a fr" style="left:118px;top:1222px;font-size:120px;color:#2a130a">{d['prezzo']}<span class="js" style="font-size:30px;font-weight:600;letter-spacing:.14em;margin-left:14px">CHF</span></div>
<div class="a js" style="left:590px;top:1255px;font-size:34px;line-height:1.4;color:#f3ebdf"><b style="letter-spacing:.14em">TAKE AWAY</b><br>bevanda inclusa</div>
<img class="a logo" src="logo.png" style="left:90px;top:1590px">
<div class="a js" style="left:270px;top:1610px;font-size:28px;line-height:1.5;color:#f3ebdf">Via Maggio 1 · Lugano · <b>091 971 05 02</b><br><span style="color:#d8a64c">Il menu della settimana sul sito</span></div>
<div class="grain"></div></body></html>'''
# 2 — COMANDA (v2, alleggerita): solo data, piatto, ingredienti, prezzo.
dash = '<div style="border-top:3px dashed #3b1a0b;opacity:.45;margin:40px 0"></div>'
P['pdg-2-comanda'] = BASE + f'''<div class="a" style="inset:0;background:#9e2a1e"></div>
<div class="a" style="left:120px;right:120px;top:360px;background:#faf3e6;padding-bottom:110px!important;transform:rotate(-2deg);box-shadow:0 24px 50px rgba(40,5,0,.45);padding:80px 70px;color:#3b1a0b;text-align:center;
 -webkit-mask:linear-gradient(#000,#000) top/100% calc(100% - 24px) no-repeat,conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) bottom/48px 24px repeat-x">
 <div class="js up" style="font-size:32px;font-weight:600;letter-spacing:.3em">Piatto del giorno</div>
 <div class="js up" style="font-size:36px;font-weight:600;color:#9e2a1e;margin-top:18px;letter-spacing:.12em">{d['giorno']} {d['data']}</div>{dash}
 <div class="fr" style="font-size:132px;line-height:.98">{d['nome']}</div>
 <div class="js" style="font-size:40px;line-height:1.35;margin-top:34px;opacity:.85">{d['desc']}</div>{dash}
 <div class="fr" style="font-size:96px">CHF {d['prezzo']}</div>
 <div class="js up" style="font-size:28px;margin-top:16px;font-weight:600;letter-spacing:.16em">Take away · bevanda inclusa</div>
</div>
<img class="a logo" src="logo.png" style="left:90px;top:1590px">
<div class="a js" style="left:270px;top:1610px;font-size:28px;line-height:1.5;color:#f6e9dc">Via Maggio 1 · Lugano · <b>091 971 05 02</b><br>Il menu della settimana sul sito</div>
<div class="grain"></div></body></html>'''
# 3 — COLORE DEL GIORNO: ogni giorno della settimana ha il suo colore; il giorno e il prezzo sono enormi.
P['pdg-3-colore'] = BASE + f'''<div class="a" style="inset:0;background:#27476e"></div>
<div class="a js up" style="left:94px;top:270px;font-size:30px;color:#f3ebdf;font-weight:600;letter-spacing:.34em">Piatto del giorno</div>
<div class="a rg" style="left:86px;top:325px;font-size:178px;color:#f3ebdf">{d['giorno']}</div>
<div class="a sc" style="left:96px;top:490px;font-size:120px;color:#e9b866">{d['data']}</div>
<div class="a fr" style="left:90px;right:90px;top:700px;font-size:150px;color:#f3ebdf;line-height:.98">{d['nome']}</div>
<div class="a js" style="left:94px;right:120px;top:900px;font-size:44px;line-height:1.35;color:#dfe6ee">{d['desc']}</div>
<div class="a rg" style="left:88px;top:1090px;font-size:230px;color:#e9b866">{d['prezzo'].replace('.00','.–')}</div>
<div class="a js up" style="left:96px;top:1310px;font-size:30px;color:#e9b866;font-weight:600">CHF · take away con bevanda inclusa</div>
<div class="a js" style="left:94px;top:1375px;font-size:30px;color:#f3ebdf">Tutti i piatti della settimana sul nostro sito ›</div>
<div class="a js up" style="left:94px;top:1455px;font-size:26px;color:#f3ebdf;opacity:.85;letter-spacing:.2em"><span style="color:#e47d64">●</span> lun &nbsp;<span style="color:#7fb08c">●</span> mar &nbsp;<b style="color:#e9b866">● mer</b> &nbsp;<span style="color:#d9a94a">●</span> gio &nbsp;<span style="color:#c06d92">●</span> ven</div>
{foot('#f3ebdf')}<div class="grain"></div></body></html>'''
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
    for k, h in P.items():
      open(k+'.html','w').write(h); await pg.goto(D+k+'.html'); await pg.wait_for_timeout(600); await pg.screenshot(path=k+'.png')
    await b.close()
if __name__ == "__main__": asyncio.run(main())
