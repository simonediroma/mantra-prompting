#!/usr/bin/env python3
"""Copertina verticale dell'eBook per KDP (1600 x 2560 px, JPEG), dall'immagine quadrata del sito.

  python3 export_copertina.py

Legge docs/cover.jpg, toglie titolo e riga del podcast, la mette su un fondo scuro ricavato
dai colori della foto e scrive titolo, sottotitolo e autore. Font: Bebas Neue e IBM Plex Mono
(licenza OFL), scaricati da Google Fonts in ~/.cache/mantra-prompting-font se mancano.
Scrive copertina/mantra-prompting-ebook-1600x2560.jpg, usata anche dall'EPUB (export_libro.py).
"""
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = Path(__file__).resolve().parent
FONT_DIR = Path.home() / ".cache" / "mantra-prompting-font"
FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
SRC = ROOT / "docs" / "cover.jpg"
OUT = ROOT / "copertina" / "mantra-prompting-ebook-1600x2560.jpg"


def font(nome, percorso):
    f = FONT_DIR / nome
    if not f.exists():
        FONT_DIR.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(FONT_URL + percorso, f)
    return str(f)


FB = font("BebasNeue-Regular.ttf", "bebasneue/BebasNeue-Regular.ttf")
FM = font("IBMPlexMono-Regular.ttf", "ibmplexmono/IBMPlexMono-Regular.ttf")
OUT.parent.mkdir(exist_ok=True)
W, H = 1600, 2560
src = Image.open(SRC).convert("RGB")
s = src.size[0]
art = src.crop((0, int(s*0.245), s, int(s*0.935)))          # senza titolo e senza riga del podcast
art = art.resize((W, int(W*art.size[1]/art.size[0])), Image.LANCZOS)
ah = art.size[1]
top = int(H*0.39)                                              # dove comincia l'immagine
a = np.asarray(art).astype(float)
bg_top = a[:40].reshape(-1,3).mean(0)*0.5
bg_bot = a[-30:].reshape(-1,3).mean(0)*0.45
canvas = np.zeros((H, W, 3))
for y in range(H):                                             # sfondo: gradiente scuro dai colori della foto
    t = y/H
    canvas[y] = bg_top*(1-t)+bg_bot*t
canvas[:] *= 1
y0, y1 = top, top+ah
fade = 480
for i in range(ah):
    y = y0+i
    if y >= H: break
    al = 1.0
    if i < fade: al = (i/fade)**1.5
    if ah-i < 220: al = min(al, ((ah-i)/220)**1.2)
    canvas[y] = canvas[y]*(1-al)+a[i]*al
img = Image.fromarray(canvas.clip(0,255).astype("uint8"))
# vignettatura leggera
vig = Image.new("L", (W, H), 0); d = ImageDraw.Draw(vig)
d.ellipse((-W*0.35, -H*0.15, W*1.35, H*1.15), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(220))
img = Image.composite(img, Image.new("RGB",(W,H),(8,10,14)), vig)
d = ImageDraw.Draw(img)
crema = (236, 228, 208)
def centra(txt, font, y, fill=crema, sp=0):
    w = d.textlength(txt, font=font) + sp*(len(txt)-1)
    x = (W-w)/2
    if sp:
        for ch in txt:
            d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font)+sp
    else:
        d.text((x, y), txt, font=font, fill=fill)
fb = ImageFont.truetype(FB, 330)
centra("MANTRA", fb, 150, sp=6)
centra("PROMPTING", fb, 455, sp=6)
fm = ImageFont.truetype(FM, 74)
centra("Incontrando Emma", fm, 800)
fa = ImageFont.truetype(FM, 70)
centra("Simone Razzano", fa, H-210)
img.save(OUT, "JPEG", quality=92)
print(OUT, img.size)
