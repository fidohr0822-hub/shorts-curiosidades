# Personajes del canal (originales, dibujados por código). Devuelven sprites RGBA 520x520.
# Nombres: "bombi" (bombillo), "bit" (robot), "michi" (gato curioso), "explorador".
import math
from PIL import Image, ImageDraw, ImageFont
import os
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
S = 520; K = (0, 0, 0); Wt = (255, 255, 255); Y = (255, 214, 60)

def _eyes(d, cx, cy, sp, r, look=(0, 0), blink=False):
    for s in (-1, 1):
        x = cx + s * sp
        if blink:
            d.arc([x - r, cy - r * .6, x + r, cy + r * .9], 200, 340, fill=K, width=8); continue
        d.ellipse([x - r, cy - r * 1.25, x + r, cy + r * 1.25], fill=Wt, outline=K, width=6)
        pr = r * .5
        d.ellipse([x - pr + look[0], cy - pr + look[1], x + pr + look[0], cy + pr + look[1]], fill=K)
        d.ellipse([x - pr * .35 + look[0] + pr * .3, cy - pr * .6 + look[1], x + pr * .25 + look[0] + pr * .3, cy + look[1] - pr * .05], fill=Wt)

def _smile(d, cx, cy, w, open_=False):
    if open_:
        d.chord([cx - w, cy - w * .5, cx + w, cy + w * .9], 0, 180, fill=(150, 30, 40), outline=K, width=6)
        d.chord([cx - w * .5, cy + w * .25, cx + w * .5, cy + w * .9], 180, 360, fill=(240, 110, 120))
    else:
        d.arc([cx - w, cy - w * .6, cx + w, cy + w * .6], 20, 160, fill=K, width=8)

def bombi(blink):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = 260, 215
    for a in range(0, 360, 30):
        r = a * math.pi / 180
        d.line([cx + 150 * math.cos(r), cy + 150 * math.sin(r), cx + 190 * math.cos(r), cy + 190 * math.sin(r)], fill=Y, width=10)
    d.ellipse([cx - 125, cy - 125, cx + 125, cy + 125], fill=Y, outline=K, width=8)
    d.rectangle([cx - 55, cy + 105, cx + 55, cy + 175], fill=(170, 170, 185), outline=K, width=7)
    for yy in (128, 150): d.line([cx - 55, cy + yy, cx + 55, cy + yy], fill=K, width=5)
    d.chord([cx - 35, cy + 160, cx + 35, cy + 205], 0, 180, fill=(90, 90, 100), outline=K, width=6)
    _eyes(d, cx, cy - 15, 45, 30, (4, 2), blink); _smile(d, cx, cy + 50, 40, True)
    return im

def bit(blink):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = 260, 250
    d.line([cx, cy - 170, cx, cy - 120], fill=K, width=8); d.ellipse([cx - 20, cy - 200, cx + 20, cy - 160], fill=(255, 80, 80), outline=K, width=6)
    d.rounded_rectangle([cx - 140, cy - 125, cx + 140, cy + 75], 40, fill=(200, 210, 225), outline=K, width=8)
    d.rounded_rectangle([cx - 110, cy - 95, cx + 110, cy + 45], 30, fill=(30, 40, 70), outline=K, width=6)
    for s in (-1, 1):
        if blink: d.rounded_rectangle([cx + s * 50 - 26, cy - 38, cx + s * 50 + 26, cy - 30], 4, fill=(90, 240, 255))
        else: d.rounded_rectangle([cx + s * 50 - 26, cy - 60, cx + s * 50 + 26, cy - 10], 12, fill=(90, 240, 255))
    d.arc([cx - 40, cy - 20, cx + 40, cy + 25], 20, 160, fill=(90, 240, 255), width=8)
    d.rounded_rectangle([cx - 95, cy + 85, cx + 95, cy + 190], 25, fill=(200, 210, 225), outline=K, width=8)
    d.ellipse([cx - 25, cy + 115, cx + 25, cy + 165], fill=Y, outline=K, width=5)
    for s in (-1, 1): d.ellipse([cx + s * 150 - 18, cy - 45, cx + s * 150 + 18, cy - 5], fill=(160, 170, 185), outline=K, width=5)
    return im

def michi(blink):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = 260, 270
    d.ellipse([cx - 150, cy - 130, cx + 150, cy + 150], fill=(255, 160, 60), outline=K, width=8)
    for s in (-1, 1):
        d.polygon([(cx + s * 140, cy - 60), (cx + s * 120, cy - 200), (cx + s * 40, cy - 125)], fill=(255, 160, 60), outline=K)
        d.polygon([(cx + s * 120, cy - 80), (cx + s * 112, cy - 165), (cx + s * 65, cy - 118)], fill=(255, 190, 200))
    for k in (-1, 0, 1): d.line([cx + k * 35, cy - 125, cx + k * 30, cy - 90], fill=(200, 110, 30), width=8)
    _eyes(d, cx, cy - 15, 58, 34, (4, -2), blink)
    d.polygon([(cx - 14, cy + 40), (cx + 14, cy + 40), (cx, cy + 56)], fill=(240, 100, 130), outline=K)
    d.arc([cx - 40, cy + 40, cx, cy + 80], 0, 160, fill=K, width=6); d.arc([cx, cy + 40, cx + 40, cy + 80], 20, 180, fill=K, width=6)
    for s in (-1, 1):
        for k in (-1, 1): d.line([cx + s * 60, cy + 50 + k * 12, cx + s * 150, cy + 40 + k * 25], fill=K, width=4)
    return im

def explorador(blink):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy, s = 260, 290, 140
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=Y, outline=K, width=8)
    _eyes(d, cx, cy - 10, 52, 30, (3, 0), blink); _smile(d, cx, cy + 50, 55)
    d.ellipse([cx - s * 1.05, cy - s * .95, cx + s * 1.05, cy - s * .62], fill=(150, 105, 55), outline=K, width=6)
    d.chord([cx - s * .62, cy - s * 1.45, cx + s * .62, cy - s * .45], 180, 360, fill=(185, 135, 75), outline=K, width=6)
    d.rectangle([cx - s * .6, cy - s * .98, cx + s * .6, cy - s * .86], fill=(120, 40, 30))
    return im

DRAW = {"bombi": bombi, "bit": bit, "michi": michi, "explorador": explorador}
_cache = {}
def sprite(name, blink=False):
    key = (name, blink)
    if key not in _cache: _cache[key] = DRAW[name](blink)
    return _cache[key]
