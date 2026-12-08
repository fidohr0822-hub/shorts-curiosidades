# Motor "Top 5" con mapas. Uso:
#   python3 pipeline/top5.py <spec_lang.json> <voice.wav> <durs.json> <music.wav> <out.mp4>
# spec: {"handle","hook_text","caps":[[...]...],"scenes":[...]}  (una escena por frase de voz)
# escena world:   {"type":"world","countries":[NAME...],"center":[lon,lat],"span":lat_deg}
# escena country: {"type":"country","name":NAME(Natural Earth NAME),"label","rank",
#                  "badge_top","badge_big","span_start","span_end"}
# escena emoji:   {"type":"emoji","emoji":"1f419","label","rank","badge_top","badge_big","bg":[r,g,b]}  (temas no geográficos)
# escena hook con emojis: {"type":"emoji_grid","emojis":["1f419",...],"bg":[r,g,b]}
#   emoji = código Twemoji (https://github.com/jdecked/twemoji, CC-BY 4.0: poner "Emojis: Twemoji (CC-BY 4.0)" en la descripción)
# escena hero (USAR SIEMPRE COMO PRIMERA): {"type":"hero","emojis":["1f9e0"] (1 o 2),"bg":[r,g,b]}  gancho + emoji gigante desde el fotograma 0
# escena cta:     {"type":"cta"}
import json, sys, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1]))
VOICE, DURS, MUSIC, OUT = sys.argv[2], json.load(open(sys.argv[3])), sys.argv[4], sys.argv[5]
W, H, FPS = 1080, 1920, 30
FONT = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
YEL, WHITE, BLACK = (255, 214, 60), (255, 255, 255), (0, 0, 0)
def font(s): return ImageFont.truetype(FONT, s)

# ---------- geo ----------
GEO = json.load(open(os.path.join(HERE, "data", "countries.geojson")))
POLYS = {}
for f in GEO["features"]:
    g = f["geometry"]; name = f["properties"]["NAME"]
    rings = [p[0] for p in g["coordinates"]] if g["type"] == "MultiPolygon" else [g["coordinates"][0]]
    POLYS[name] = [np.array(r, dtype=np.float64) for r in rings]

def bbox(name):
    a = np.concatenate(POLYS[name]); return a[:, 0].min(), a[:, 1].min(), a[:, 0].max(), a[:, 1].max()

def centroid(name):
    big = max(POLYS[name], key=lambda r: (np.ptp(r[:, 0]) * np.ptp(r[:, 1])))
    return big[:, 0].mean(), big[:, 1].mean()

rng = np.random.default_rng(3)
def noise(h, w, scale):
    small = rng.random((h // scale + 2, w // scale + 2))
    return np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w + 2 * scale, h + 2 * scale), Image.BICUBIC), np.float32)[:h, :w] / 255

def render_base(clon, clat, span_lat, Z, highlight):
    """Mapa base que cubre la vista inicial a resolución Z veces la de salida."""
    bw, bh = int(W * Z), int(H * Z)
    k = math.cos(math.radians(clat))
    span_x = span_lat * W / H  # grados proyectados
    def proj(r):
        x = ((r[:, 0] - clon) * k / span_x + 0.5) * bw
        y = (0.5 - (r[:, 1] - clat) / span_lat) * bh
        return list(zip(x, y))
    land = Image.new("L", (bw, bh), 0); dl = ImageDraw.Draw(land)
    lines = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); dli = ImageDraw.Draw(lines)
    hl = Image.new("L", (bw, bh), 0); dh = ImageDraw.Draw(hl)
    lon_half = span_x / k / 2 + 5
    for name, rings in POLYS.items():
        for r in rings:
            if r[:, 0].max() < clon - lon_half or r[:, 0].min() > clon + lon_half: continue
            if r[:, 1].max() < clat - span_lat / 2 - 5 or r[:, 1].min() > clat + span_lat / 2 + 5: continue
            pts = proj(r)
            if len(pts) < 3: continue
            dl.polygon(pts, fill=255)
            dli.line(pts + [pts[0]], fill=(255, 255, 255, 90), width=max(2, int(2 * Z)))
            if name in highlight: dh.polygon(pts, fill=255)
    # textures
    n1, n2 = noise(bh, bw, max(8, bh // 40)), noise(bh, bw, max(4, bh // 160))
    tex = 0.6 * n1 + 0.4 * n2
    gy = np.linspace(0, 1, bh)[:, None]
    ocean = np.stack([20 + 25 * tex + 10 * gy, 70 + 40 * tex + 20 * gy, 140 + 50 * tex + 10 * gy], -1)
    landc = np.stack([95 + 60 * tex, 125 + 45 * tex, 70 + 25 * tex], -1)
    m = np.asarray(land.filter(ImageFilter.GaussianBlur(1.2 * Z)), np.float32)[..., None] / 255
    img = ocean * (1 - m) + landc * m
    # coast shadow
    sh = np.asarray(land.filter(ImageFilter.GaussianBlur(10 * Z)), np.float32)[..., None] / 255
    img = img * (1 - 0.25 * sh * (1 - m))
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    base.alpha_composite(lines)
    if highlight:
        hm = np.asarray(hl, np.float32)[..., None] / 255
        arr = np.asarray(base, np.float32)
        arr[..., :3] = arr[..., :3] * (1 - 0.85 * hm) + np.array((255, 200, 40)) * 0.85 * hm
        base = Image.fromarray(arr.astype(np.uint8), "RGBA")
        edge = hl.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5))
        glow = Image.new("RGBA", (bw, bh), WHITE + (0,)); glow.putalpha(edge.filter(ImageFilter.GaussianBlur(6 * Z)))
        base.alpha_composite(glow)
        solid = Image.new("RGBA", (bw, bh), WHITE + (0,)); solid.putalpha(edge)
        base.alpha_composite(solid)
    def to_px(lon, lat):
        return ((lon - clon) * k / span_x + 0.5) * bw, (0.5 - (lat - clat) / span_lat) * bh
    return base.convert("RGB"), to_px

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pop(x): x = min(max(x, 0), 1); return 1 + 0.25 * math.sin(math.pi * x) * (1 - x) if x < 1 else 1

def text_c(d, xc, y, s, size, fill=WHITE, stroke=10, maxw=W - 100):
    f = font(size); w = d.textlength(s, font=f)
    while w > maxw: size -= 4; f = font(size); w = d.textlength(s, font=f)
    d.text((xc - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLACK)

def hook(d):
    """hook_text; usar "|" para partirlo en 2 líneas grandes."""
    for j, ln in enumerate(spec["hook_text"].split("|")): text_c(d, W / 2, 120 + j * 135, ln.strip(), 124, YEL, 12)

sys.path.insert(0, HERE)
import mascots as _M
MASCOT = spec.get("mascot", "explorador")
def mascot(img, cx, cy, s, t, look=0):
    """Personaje del canal (spec["mascot"]: bombi | bit | michi | explorador)."""
    blink = (t * 10) % 37 < 1.2
    sz = int(s * 4.6)
    sp = _M.sprite(MASCOT, blink).resize((sz, sz), Image.LANCZOS)
    sp = sp.rotate(5 * math.sin(t * 3), resample=Image.BICUBIC)
    by = cy + 10 * math.sin(t * 5)
    img.alpha_composite(sp, (int(cx - sz / 2), int(by - sz / 2)))

def badge(img, cx, y, top, big, p):
    if p <= 0: return
    sc = pop(p)
    d = ImageDraw.Draw(img)
    w, h = 640 * sc, 250 * sc
    d.rounded_rectangle([cx - w / 2 + 10, y + 12, cx + w / 2 + 10, y + h + 12], 36, fill=BLACK)
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + h], 36, fill=WHITE, outline=BLACK, width=8)
    text_c(d, cx, y + 22 * sc, top, int(54 * sc), BLACK, 0, w - 40)
    text_c(d, cx, y + 88 * sc, big, int(120 * sc), (230, 40, 40), 0, w - 40)

# ---------- emojis / fondos ----------
import urllib.request, tempfile
_EMO = {}
def emoji_img(code, size):
    key = (code, size)
    if key not in _EMO:
        d = os.path.join(tempfile.gettempdir(), "twemoji"); os.makedirs(d, exist_ok=True)
        svg = os.path.join(d, code + ".svg"); png = os.path.join(d, f"{code}_{size}.png")
        own = os.path.join(HERE, "data", "svg", code + ".svg")  # dibujos propios (emu, jupiter)
        if os.path.exists(own): svg = own
        if not os.path.exists(svg):
            urllib.request.urlretrieve(f"https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/{code}.svg", svg)
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg, "-o", png], check=True)
        _EMO[key] = Image.open(png).convert("RGBA")
    return _EMO[key]

_BG = {}
def bg_img(color):
    color = tuple(color)
    if color not in _BG:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - H * .45) ** 2) / (H * .7), 0, 1)[..., None]
        c = np.array(color, np.float32)
        _BG[color] = Image.fromarray(np.clip(c * 1.25 * (1 - r) + c * 0.35 * r, 0, 255).astype(np.uint8))
    return _BG[color]

PART = rng.uniform(0, 1, (40, 4))
def fancy_bg(color, t):
    img = bg_img(color).copy().convert("RGBA")
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rays)
    cx, cy = W / 2, 860
    for k in range(16):
        a0 = k * math.pi / 8 + t * 0.25
        d.polygon([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)), (cx + 2000 * math.cos(a0 + .12), cy + 2000 * math.sin(a0 + .12))], fill=(255, 255, 255, 22))
    for px, py, ps, pv in PART:
        x = px * W; y = (py * H - t * 60 * (0.5 + pv)) % H; r = 4 + ps * 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 60))
    img.alpha_composite(rays)
    return img

# ---------- timeline ----------
starts = np.cumsum([0] + DURS)
TOTAL = float(starts[-1]) + 0.8
scenes = spec["scenes"]
assert len(scenes) == len(DURS) == len(spec["caps"]), "una escena y un grupo de subtítulos por frase"

prep = []
for sc in scenes:
    if sc["type"] == "world":
        base, to_px = render_base(sc["center"][0], sc["center"][1], sc["span"], 1.3, set(sc["countries"]))
        pins = [to_px(*centroid(n)) for n in sc["countries"]]
        prep.append((base, to_px, 1.3, pins))
    elif sc["type"] == "country":
        x0, y0, x1, y1 = bbox(sc["name"]); clon, clat = centroid(sc["name"])
        ss, se = sc.get("span_start", 40), sc.get("span_end", max(4, (y1 - y0) * 2.6))
        Z = float(min(3.2, ss / se)); ss = se * Z
        base, to_px = render_base(clon, clat + se * 0.12, ss, Z, {sc["name"]})
        prep.append((base, to_px, Z, [to_px(clon, clat)]))
    else:
        prep.append(None)

DEFAULT_BG = next((sc["bg"] for sc in scenes if "bg" in sc), [40, 90, 200])

def cam(base, Z, p, zoom_to):
    bw, bh = base.size
    z = 1 + (zoom_to - 1) * ease(p / 0.55)
    cw, ch = bw / z, bh / z
    box = ((bw - cw) / 2, (bh - ch) / 2, (bw + cw) / 2, (bh + ch) / 2)
    return base.resize((W, H), Image.BILINEAR, box=box), box

def map_xy(pt, box):
    return (pt[0] - box[0]) / (box[2] - box[0]) * W, (pt[1] - box[1]) / (box[3] - box[1]) * H

last_cr = None
def frame(t):
    i = int(np.searchsorted(starts, t, side="right") - 1); i = min(i, len(scenes) - 1)
    sc, lt, D = scenes[i], t - starts[i], DURS[i]
    p = lt / D
    if sc["type"] == "cta":
        src = next((k for k in range(i - 1, -1, -1) if prep[k]), None)
        if src is None: img = fancy_bg(DEFAULT_BG, t)
        else:
            base, _, Z, _ = prep[src]
            img, _ = cam(base, Z, 1, Z); img = img.filter(ImageFilter.GaussianBlur(14)).convert("RGBA")
        d = ImageDraw.Draw(img)
        mascot(img, W / 2, 760, 190, t)
        text_c(d, W / 2, 1000, spec["handle"], int(96 * pop(lt / .5)), YEL, 10)
        return img
    if sc["type"] in ("emoji", "emoji_grid", "hero"):
        img = fancy_bg(sc.get("bg", DEFAULT_BG), t); d = ImageDraw.Draw(img)
        if sc["type"] == "hero":
            ex = sc.get("extras", [])  # opcional: lluvia de emojis detrás
            for j in range(10 if ex else 0):
                e = emoji_img(ex[j % len(ex)], 190).rotate(40 * math.sin(t * 3 + j), resample=Image.BICUBIC)
                x = 40 + (j * 397) % 850; y = 380 + ((j * 283) + t * (420 + 30 * (j % 4))) % 1000
                img.alpha_composite(e, (int(x), int(y)))
            em = sc["emojis"]; base_sz = 700 if len(em) == 1 else 480
            punch = 1 + 0.18 * math.exp(-lt * 5) + 0.06 * min(lt / D, 1)  # golpe de zoom, nunca vacío
            for j, code in enumerate(em):
                sz = int(base_sz * punch); e = emoji_img(code, 800).resize((sz, sz), Image.LANCZOS)
                e = e.rotate(7 * math.sin(t * 7 + j * 2), resample=Image.BICUBIC, expand=True)
                x = W / 2 + (j - (len(em) - 1) / 2) * 490
                img.alpha_composite(e, (max(0, int(x - e.width / 2)), int(890 - e.height / 2 + 14 * math.sin(t * 6 + j))))
            hook(d)
            mascot(img, W - 170, 1330, 90, t, -1)
        elif sc["type"] == "emoji_grid":
            em = sc["emojis"]
            for j, code in enumerate(em):
                a = 0.55 + (lt - j * .12) / .35  # visibles desde el 1er fotograma
                if a <= 0: continue
                sz = int(230 * pop(a)); e = emoji_img(code, 460).resize((sz, sz), Image.LANCZOS)
                col, row = j % 3, j // 3
                n_row = 3 if row == 0 else len(em) - 3
                x = W / 2 + (col - (n_row - 1) / 2) * 300; y = 640 + row * 330 + 15 * math.sin(t * 4 + j)
                img.alpha_composite(e, (int(x - sz / 2), int(y - sz / 2)))
            hook(d)
            mascot(img, W - 200, 1270, 100, t, -1)
        else:
            a = 0.4 + lt / .3  # visible desde el primer fotograma de la escena
            if a > 0:
                sz = int(560 * pop(a)); e = emoji_img(sc["emoji"], 560).resize((sz, sz), Image.LANCZOS)
                e = e.rotate(6 * math.sin(t * 3), resample=Image.BICUBIC, expand=True)
                img.alpha_composite(e, (int(W / 2 - e.width / 2), int(980 - e.height / 2 + 12 * math.sin(t * 4))))
            text_c(d, W / 2, 1215, sc["label"], 84, WHITE, 10, 780)
            if sc.get("rank"): d.text((90, 230), "#%d" % sc["rank"], font=font(150), fill=WHITE, stroke_width=12, stroke_fill=BLACK)
            elif sc.get("tag"): text_c(d, W / 2, 230, sc["tag"], 90, YEL, 10)
            if sc.get("badge_big"): badge(img, W / 2 + (60 if sc.get("rank") else 0), 420 if sc.get("rank") or sc.get("tag") else 300, sc.get("badge_top", ""), sc["badge_big"], (lt - 0.4) / 0.4)
            mascot(img, W - 140, 1395, 75, t, -1)
        chunks = spec["caps"][i]; spd = max(D - 0.35, .3) / len(chunks)
        k = min(int(lt / spd), len(chunks) - 1); s_ = chunks[k]
        hlt = any(c.isdigit() for c in s_) or s_.startswith("#")
        text_c(d, W / 2, 1480, s_, int(110 * pop((lt - k * spd) / .15)), YEL if hlt else WHITE, 12)
        return img
    base, to_px, Z, pins = prep[i]
    img, box = cam(base, Z, p, Z if sc["type"] == "country" else 1.15)
    img = img.convert("RGBA"); d = ImageDraw.Draw(img)
    if sc["type"] == "world":
        for j, pt in enumerate(pins):
            x, y = map_xy(pt, box); a = ease((lt - j * .25) / .3)
            if a <= 0: continue
            r = 22 * pop(a); d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 40, 40), outline=WHITE, width=5)
        hook(d)
        mascot(img, W - 200, 1250, 105, t, -1)
    else:
        x, y = map_xy(pins[0], box)
        x0, y0, x1, y1 = bbox(sc["name"]); vis = (x1 - x0) / max(1e-6, (box[2] - box[0]) / Z)
        rr = 46 + 8 * math.sin(lt * 6)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(230, 40, 40), width=9)
        d.polygon([(x - 22, y - rr - 40), (x + 22, y - rr - 40), (x, y - rr - 6)], fill=(230, 40, 40), outline=BLACK)
        text_c(d, x, y - rr - 125, sc["label"], 72, WHITE, 8, 900)
        if sc.get("rank"): d.text((90, 230), "#%d" % sc["rank"], font=font(150), fill=WHITE, stroke_width=12, stroke_fill=BLACK)
        elif sc.get("tag"): text_c(d, W / 2, 230, sc["tag"], 90, YEL, 10)
        if sc.get("badge_big"): badge(img, W / 2 + (60 if sc.get("rank") else 0), 420 if sc.get("rank") or sc.get("tag") else 300, sc.get("badge_top", ""), sc["badge_big"], (lt - 0.4) / 0.4)
        mx = W - 170 if x < W * 0.55 else 170
        mascot(img, mx, 1240, 95, t, -1 if mx > W / 2 else 1)
    # subtítulos
    chunks = spec["caps"][i]; spd = max(D - 0.35, .3) / len(chunks)
    k = min(int(lt / spd), len(chunks) - 1); s = chunks[k]
    hlt = any(c.isdigit() for c in s) or s.startswith("#")
    text_c(d, W / 2, 1480, s, int(110 * pop((lt - k * spd) / .15)), YEL if hlt else WHITE, 12)
    return img

N = int(TOTAL * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", VOICE, "-i", MUSIC,
                       "-filter_complex", "[2:a]volume=0.18[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,apad[a]",
                       "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", OUT], stdin=subprocess.PIPE)
for n in range(N):
    t = n / FPS
    im = frame(t).convert("RGB")
    fade = min(1, (TOTAL - t) / 0.4)  # sin fundido de entrada: el gancho se ve desde el 1er fotograma
    if fade < 1: im = Image.fromarray((np.asarray(im, np.float32) * max(fade, 0)).astype(np.uint8))
    ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait()
print("ok", OUT, round(TOTAL, 2))
