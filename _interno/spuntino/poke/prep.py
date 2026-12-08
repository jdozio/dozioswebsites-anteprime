# Prepara i livelli del poke realistico: python3 prep.py <src> <out>
# Basi: ciotola allineata (stesso centro e raggio) e ritagliata su trasparente.
# Pezzi: ogni pezzo separato dallo sfondo nero -> un file con trasparenza.
import sys, os, json, glob
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
A = lambda im: np.asarray(im.convert('RGB')).astype(np.float32) / 255
BASE = 1000            # lato delle basi in uscita
R_OUT = 0.47           # raggio esterno della ciotola, in frazione del lato

def mask_obj(a, th=0.09):
    m = a.max(-1) > th
    m = nd.binary_opening(m, iterations=2)
    return m

def bowl(name):
    im = Image.open(f'{SRC}/{name}.png').convert('RGB'); a = A(im)
    m = mask_obj(a, 0.12); lab, k = nd.label(m); sz = nd.sum(m, lab, range(1, k + 1)); m = lab == (np.argmax(sz) + 1)
    m = nd.binary_fill_holes(m)
    ys, xs = np.nonzero(m); cx, cy = xs.mean(), ys.mean(); r = np.sqrt(m.sum() / np.pi)
    # ritaglio quadrato centrato, scalato perché il bordo esterno abbia raggio R_OUT*BASE
    half = r / R_OUT / 2
    box = (cx - half, cy - half, cx + half, cy + half)
    al = Image.fromarray((nd.binary_erosion(m, iterations=2) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.copy(); rgba.putalpha(al)
    out = rgba.transform((BASE, BASE), Image.EXTENT, box, Image.BICUBIC)
    print(name, 'centro', round(cx), round(cy), 'raggio', round(r))
    return out

bv = bowl('01-ciotola-vuota'); bv.save(f'{OUT}/vuota.webp', quality=88, method=6)
br = bowl('02-riso'); br.save(f'{OUT}/riso.webp', quality=88, method=6)
bi = bowl('03-insalata'); bi.save(f'{OUT}/insalata.webp', quality=88, method=6)
# metà e metà: insalata a destra con passaggio morbido
yy, xx = np.mgrid[:BASE, :BASE]
w = np.clip((xx - BASE * 0.5) / (BASE * 0.03) + 0.5, 0, 1)
# bordo irregolare: linea ondulata + foglie che sporgono sul riso
rng = np.random.default_rng(3); n = nd.gaussian_filter(rng.standard_normal((BASE, BASE)), 40); n = n / n.std() * 22
xb = BASE * 0.5 + n
ia0 = np.asarray(bi).astype(np.float32) / 255
G = (ia0[..., 1] > ia0[..., 0] * 1.12) & (ia0[..., 1] > ia0[..., 2] * 1.25)
G = nd.binary_opening(G, iterations=2)
core = xx > xb + 30                                  # insalata piena
band = (xx > xb - 45) & ~core                        # fascia: solo dove c'è foglia
w = (core | (band & G)).astype(np.float32)
w = nd.gaussian_filter(w, 1.2)
r_in = BASE * 0.5
inside = np.hypot(xx - BASE / 2, yy - BASE / 2) < r_in
w = w * inside
ra, ia = np.asarray(br).astype(np.float32), np.asarray(bi).astype(np.float32)
mix = ra.copy(); mix[..., :3] = ra[..., :3] * (1 - w[..., None]) + ia[..., :3] * w[..., None]
Image.fromarray(mix.astype('uint8'), 'RGBA').save(f'{OUT}/misto.webp', quality=88, method=6)

# pezzi
meta = {}
def pieces(name, key, maxside=360, th=0.10, white=False, minarea=3000, close=0):
    im = Image.open(f'{SRC}/{name}.png').convert('RGB'); a = A(im)
    if white: m = a.min(-1) < 0.80; m = nd.binary_opening(m, iterations=2)
    else: m = mask_obj(a, th)
    if close: m = nd.binary_closing(m, iterations=close)
    m = nd.binary_fill_holes(m)
    lab, k = nd.label(m); out = []
    for j in range(1, k + 1):
        pm = lab == j
        if pm.sum() < minarea: continue
        ys, xs = np.nonzero(pm); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        if (x0 <= 1 or y0 <= 1 or x1 >= im.width - 1 or y1 >= im.height - 1) and key != 'wasabi': continue
        pad = 6; x0, y0, x1, y1 = max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)
        c = im.crop((x0, y0, x1, y1)).convert('RGBA')
        al = Image.fromarray((nd.binary_erosion(pm[y0:y1, x0:x1], iterations=1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
        c.putalpha(al)
        s = min(1, maxside / max(c.size)); c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
        fn = f'{key}{len(out) + 1}.webp'; c.save(f'{OUT}/{fn}', quality=88, method=6)
        out.append({'f': fn})
    meta[key] = out; print(key, len(out), 'pezzi')

pieces('10-salmone', 'salfresco', 300)
pieces('11-salmone-affumicato', 'salaff', 360)
pieces('12-pollo', 'pollo', 300)
pieces('13-ceci', 'ceci', 300)
pieces('20-avocado', 'avocado', 420)
pieces('21-edamame', 'edamame', 320)
pieces('22-wakame', 'wakame', 360, th=0.08, close=3)
pieces('23-cavolo', 'cavolo', 360, close=3)
pieces('24-zucca', 'zucca', 280)
pieces('25-cetriolo', 'cetriolo', 280)
pieces('26-mango', 'mango', 280)
pieces('27-mais', 'mais', 320)
pieces('40-sesamo', 'semi', 60, minarea=400)
pieces('30-mayo-wasabi', 'wasabi', 1000)
pieces('31-mayo-pepe', 'pepe', 1000)
pieces('32-mayo-sesamo', 'sesamo', 1000)
pieces('33-soya', 'soya', 1000, white=True)
json.dump(meta, open(f'{OUT}/pezzi.json', 'w'), indent=1)
