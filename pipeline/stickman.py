# Motor de videos STICKMAN (canal Roshi Stickman). Uso:
#   python3 pipeline/stickman.py <spec.json> <voice.wav> <durs.json> <music.wav> <out.mp4>
# spec = {"handle": "@RoshiStickman", "caps": [[...] por frase], "scenes": [una por frase]}
# escena = {
#   "pose": idle|talk|walk|think|tired|nod|surprised|confused|point|celebrate|sad|sleep|run|shrug,
#   "x": 0.5 (posición horizontal 0-1, opcional), "walk_to": 0.7 (opcional, camina hasta ahí),
#   "bg": [r,g,b] (color de fondo, opcional; por defecto papel),
#   "title": "TEXTO ARRIBA" (opcional), "counter": {"from":0,"to":264,"label":"HORAS"} (opcional),
#   "prop": "1f6cf" (emoji Twemoji junto al personaje, opcional), "prop_side": "right"|"left",
#   "bubble": "1f634" (emoji dentro de una nube de pensamiento, opcional),
#   "fx": "zzz"|"?"|"!"|"sweat"|"hearts" (opcional), "cta": true (escena final con el @)
# }
import json, sys, math, subprocess, os, tempfile, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1]))
VOICE, DURS, MUSIC, OUT = sys.argv[2], json.load(open(sys.argv[3])), sys.argv[4], sys.argv[5]
W, H, FPS = 1080, 1920, 30
FONT = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
INK, PAPER, YEL, RED, WHITE = (25, 25, 30), (248, 244, 235), (255, 200, 40), (230, 50, 50), (255, 255, 255)
GROUND = 1400
def font(s): return ImageFont.truetype(FONT, s)

# ---------- utilidades ----------
_EMO = {}
def emoji_img(code, size):
    key = (code, size)
    if key not in _EMO:
        d = os.path.join(tempfile.gettempdir(), "twemoji"); os.makedirs(d, exist_ok=True)
        svg = os.path.join(d, code + ".svg"); png = os.path.join(d, f"{code}_{size}.png")
        if not os.path.exists(svg):
            urllib.request.urlretrieve(f"https://raw.githubusercontent.com/jdecked/twemoji/main/assets/svg/{code}.svg", svg)
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg, "-o", png], check=True)
        _EMO[key] = Image.open(png).convert("RGBA")
    return _EMO[key]

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pop(x): x = min(max(x, 0), 1); return 1 + 0.25 * math.sin(math.pi * x) * (1 - x) if x < 1 else 1

def text_c(d, xc, y, s, size, fill=WHITE, stroke=10, stroke_fill=INK, maxw=W - 100):
    f = font(size); w = d.textlength(s, font=f)
    while w > maxw: size -= 4; f = font(size); w = d.textlength(s, font=f)
    d.text((xc - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)

_BG = {}
def background(color):
    key = tuple(color) if color else None
    if key not in _BG:
        base = np.array(color if color else PAPER, np.float32)
        yy = np.linspace(0, 1, H)[:, None, None]
        img = np.ones((H, W, 3), np.float32) * base * (1.04 - 0.1 * yy)
        rng = np.random.default_rng(5)
        img += rng.normal(0, 2.2, (H, W, 1))  # textura de papel
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
        d = ImageDraw.Draw(im)
        d.line([(0, GROUND), (W, GROUND)], fill=INK, width=8)
        for k in range(14):  # rayitas del suelo
            x = 40 + k * 78; d.line([(x, GROUND + 26), (x + 30, GROUND + 26)], fill=INK + (0,) if False else (80, 80, 90), width=4)
        _BG[key] = im
    return _BG[key].copy()

# ---------- esqueleto ----------
L = dict(torso=230, neck=20, head=68, uarm=125, farm=118, thigh=155, shin=150)
def vec(a, l):  # a en grados: 0 = hacia abajo, 90 = derecha, 180 = arriba, -90 = izquierda
    r = math.radians(a); return math.sin(r) * l, math.cos(r) * l

def pose_at(name, t, lt):
    """Devuelve ángulos: torso (0 = recto arriba), brazos/piernas (hombro/cadera, codo/rodilla relativo), y cara."""
    s = math.sin; P = dict(torso=0, la=(-20, 10), ra=(20, -10), ll=(-10, 0), rl=(10, 0), bob=0, eyes="dot", mouth="smile", lie=False)
    if name == "idle":
        P.update(la=(-15 + 3 * s(t * 2), 10), ra=(15 - 3 * s(t * 2), -10), bob=4 * s(t * 2))
    elif name == "talk":
        P.update(la=(-35 + 20 * s(t * 5), 40 + 20 * s(t * 5)), ra=(60 + 25 * s(t * 4 + 1), -70 + 20 * s(t * 6)),
                 mouth="talk", bob=3 * s(t * 4))
    elif name in ("walk", "run"):
        sp = 9 if name == "walk" else 15; amp = 28 if name == "walk" else 45
        ph = s(t * sp)
        P.update(torso=8 if name == "run" else 3, la=(-amp * ph, 20 + (30 if name == "run" else 0)), ra=(amp * ph, -20 - (30 if name == "run" else 0)),
                 ll=(amp * ph, -max(0, -ph) * 40), rl=(-amp * ph, -max(0, ph) * 40), bob=-abs(6 * s(t * sp)), mouth="smile" if name == "walk" else "open")
    elif name == "think":
        P.update(ra=(150, -150 + 5 * s(t * 3)), la=(-25, 70), eyes="up", mouth="flat", torso=-3)
    elif name == "tired":
        P.update(torso=12 + 3 * s(t * 1.5), la=(-5, 5), ra=(5, -5), eyes="half", mouth="flat", bob=6 * s(t * 1.5))
    elif name == "nod":
        k = (lt * 0.9) % 1
        P.update(torso=10 + (25 if 0.55 < k < 0.8 else 0), la=(-5, 5), ra=(5, -5), eyes="closed" if 0.5 < k < 0.85 else "half", mouth="flat")
    elif name == "surprised":
        P.update(la=(-150, -20), ra=(150, 20), eyes="big", mouth="o", bob=-8 * abs(s(t * 6)))
    elif name == "confused":
        P.update(ra=(160, -170), la=(-20, 10), eyes="dot", mouth="wavy", torso=-6 + 3 * s(t * 2))
    elif name == "point":
        P.update(ra=(95, 0), la=(-20, 15), mouth="talk", torso=4)
    elif name == "celebrate":
        j = abs(s(t * 7))
        P.update(la=(-160 + 10 * s(t * 7), 20), ra=(160 - 10 * s(t * 7), -20), ll=(-20, 30 * j), rl=(20, -30 * j), bob=-40 * j, eyes="happy", mouth="open")
    elif name == "sad":
        P.update(torso=10, la=(-8, 0), ra=(8, 0), eyes="sad", mouth="frown", bob=2 * s(t * 2))
    elif name == "shrug":
        P.update(la=(-60, -90 + 8 * s(t * 4)), ra=(60, 90 - 8 * s(t * 4)), mouth="flat", eyes="dot")
    elif name == "sleep":
        P.update(lie=True, eyes="closed", mouth="flat")
    return P

def draw_stick(img, x, pname, t, lt, scale=1.0, flip=False, lie_lift=0):
    P = pose_at(pname, t, lt)
    d = ImageDraw.Draw(img)
    w = int(16 * scale)
    k = scale
    if P["lie"]:
        # acostado sobre el suelo, cabeza a la derecha
        y = GROUND - 40 * k - lie_lift + 3 * math.sin(t * 2)
        hip = (x - 120 * k, y); sh = (hip[0] + L["torso"] * k, y - 6)
        hd = (sh[0] + (L["head"] + L["neck"]) * k, y - 20 * k)
        lines = [(hip, sh), (sh, (sh[0] - 90 * k, y + 28 * k)), ((sh[0] - 90 * k, y + 28 * k), (sh[0] - 180 * k, y + 26 * k)),
                 (hip, (hip[0] - 150 * k, y + 8)), ((hip[0] - 150 * k, y + 8), (hip[0] - 300 * k, y + 10)),
                 (hip, (hip[0] - 150 * k, y - 22 * k)), ((hip[0] - 150 * k, y - 22 * k), (hip[0] - 300 * k, y - 12 * k))]
        for a, b in lines: d.line([a, b], fill=INK, width=w); d.ellipse([b[0] - w / 2, b[1] - w / 2, b[0] + w / 2, b[1] + w / 2], fill=INK)
        head(d, hd, P, k, t, lying=True)
        return hd
    sgn = -1 if flip else 1
    hip = (x, GROUND - (L["thigh"] + L["shin"] - 6) * k + P["bob"])
    tx, ty = vec(180 + P["torso"] * sgn, L["torso"] * k); sh = (hip[0] + tx, hip[1] + ty)
    nx, ny = vec(180 + P["torso"] * sgn, (L["neck"] + L["head"]) * k); hd = (sh[0] + nx, sh[1] + ny)
    segs = []
    for (a1, a2) in (P["la"], P["ra"]):
        a1 *= sgn; a2 *= sgn
        e = (sh[0] + vec(a1 + P["torso"] * sgn, L["uarm"] * k)[0], sh[1] + vec(a1 + P["torso"] * sgn, L["uarm"] * k)[1] + 25 * k)
        s0 = (sh[0], sh[1] + 25 * k)
        hnd = (e[0] + vec(a1 + a2 + P["torso"] * sgn, L["farm"] * k)[0], e[1] + vec(a1 + a2 + P["torso"] * sgn, L["farm"] * k)[1])
        segs += [(s0, e), (e, hnd)]
    for (a1, a2) in (P["ll"], P["rl"]):
        a1 *= sgn; a2 *= sgn
        kn = (hip[0] + vec(a1, L["thigh"] * k)[0], hip[1] + vec(a1, L["thigh"] * k)[1])
        ft = (kn[0] + vec(a1 + a2, L["shin"] * k)[0], kn[1] + vec(a1 + a2, L["shin"] * k)[1])
        segs += [(hip, kn), (kn, ft)]
    segs.append((hip, sh))
    for a, b in segs:
        d.line([a, b], fill=INK, width=w)
        d.ellipse([b[0] - w / 2, b[1] - w / 2, b[0] + w / 2, b[1] + w / 2], fill=INK)
    d.ellipse([hip[0] - w / 2, hip[1] - w / 2, hip[0] + w / 2, hip[1] + w / 2], fill=INK)
    head(d, hd, P, k, t)
    return hd

def head(d, c, P, k, t, lying=False):
    r = L["head"] * k; x, y = c; w = int(14 * k)
    d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE, outline=INK, width=w)
    # cinta amarilla (marca del canal)
    by = y - r * 0.45
    hw = math.sqrt(max(r * r - (by - y) ** 2, 0)) - w * .3
    d.line([(x - hw, by), (x + hw, by)], fill=YEL, width=int(18 * k))
    wv = 6 * math.sin(t * 6)
    d.line([(x + hw, by), (x + hw + 55 * k, by + 18 * k + wv)], fill=YEL, width=int(12 * k))
    d.line([(x + hw, by), (x + hw + 48 * k, by - 16 * k - wv)], fill=YEL, width=int(12 * k))
    ex, ey, er = 24 * k, y - 2 * k, 8 * k
    blink = (t * 10) % 41 < 1.3
    e = "closed" if blink and P["eyes"] in ("dot", "up", "big") else P["eyes"]
    for sx in (-1, 1):
        cx = x + sx * ex
        if e == "dot": d.ellipse([cx - er, ey - er, cx + er, ey + er], fill=INK)
        elif e == "up": d.ellipse([cx - er + 3, ey - er - 8, cx + er + 3, ey + er - 8], fill=INK)
        elif e == "big": d.ellipse([cx - er * 2, ey - er * 2, cx + er * 2, ey + er * 2], fill=WHITE, outline=INK, width=int(5 * k)); d.ellipse([cx - er * .8, ey - er * .8, cx + er * .8, ey + er * .8], fill=INK)
        elif e == "half": d.chord([cx - er * 1.4, ey - er * 1.2, cx + er * 1.4, ey + er * 1.2], 0, 180, fill=INK); d.line([cx - er * 1.6, ey, cx + er * 1.6, ey], fill=INK, width=int(5 * k))
        elif e == "closed": d.line([cx - er * 1.4, ey, cx + er * 1.4, ey], fill=INK, width=int(6 * k))
        elif e == "happy": d.arc([cx - er * 1.5, ey - er, cx + er * 1.5, ey + er * 1.6], 200, 340, fill=INK, width=int(6 * k))
        elif e == "sad": d.ellipse([cx - er, ey - er + 4, cx + er, ey + er + 4], fill=INK); d.line([cx - sx * er * 2, ey - er * 2.2, cx + sx * er * .5, ey - er * 3], fill=INK, width=int(5 * k))
    my = y + 30 * k; mw = 22 * k
    m = P["mouth"]
    if m == "talk": m = "open" if math.sin(t * 18) > 0 else "flat"
    if m == "smile": d.arc([x - mw, my - mw * .8, x + mw, my + mw * .6], 20, 160, fill=INK, width=int(6 * k))
    elif m == "open": d.chord([x - mw * .8, my - mw * .4, x + mw * .8, my + mw * .9], 0, 180, fill=INK)
    elif m == "o": d.ellipse([x - mw * .45, my - mw * .3, x + mw * .45, my + mw * .7], outline=INK, width=int(6 * k))
    elif m == "flat": d.line([x - mw * .7, my + 4, x + mw * .7, my + 4], fill=INK, width=int(6 * k))
    elif m == "frown": d.arc([x - mw, my, x + mw, my + mw * 1.2], 200, 340, fill=INK, width=int(6 * k))
    elif m == "wavy":
        pts = [(x - mw + i * mw / 4, my + 4 + 5 * math.sin(i * 1.6)) for i in range(9)]; d.line(pts, fill=INK, width=int(5 * k))

def fx(img, kind, hd, t, lt):
    d = ImageDraw.Draw(img); x, y = hd
    if kind == "zzz":
        for i in range(3):
            ph = (lt * 0.7 + i / 3) % 1
            d.text((x + 60 + ph * 120, y - 60 - ph * 220), "Z", font=font(int(60 + 50 * ph)), fill=(60, 90, 200, int(255 * (1 - ph))), stroke_width=4, stroke_fill=WHITE)
    elif kind in ("?", "!"):
        a = pop(lt / .3); d.text((x + 70, y - 230), kind, font=font(int(170 * a)), fill=RED if kind == "!" else (60, 90, 200), stroke_width=8, stroke_fill=INK)
    elif kind == "sweat":
        yy = y - 30 + (lt * 120) % 80
        d.ellipse([x + 80, yy, x + 104, yy + 34], fill=(90, 170, 255), outline=INK, width=4)
    elif kind == "hearts":
        for i in range(3):
            ph = (lt * 0.6 + i / 3) % 1
            d.text((x - 90 + i * 70, y - 120 - ph * 200), "♥", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 70), fill=RED)

def bubble(img, code, hd, lt):
    a = ease(lt / .4)
    if a <= 0: return
    d = ImageDraw.Draw(img); x, y = hd
    bx, by = x + 250, y - 250
    for i, rr in enumerate((14, 22)):
        d.ellipse([x + 80 + i * 55 - rr, y - 90 - i * 70 - rr, x + 80 + i * 55 + rr, y - 90 - i * 70 + rr], fill=WHITE, outline=INK, width=6)
    R = max(150 * a, 20)
    for dx, dy, rr in ((-70, 10, .7), (70, 10, .7), (0, -40, .8), (0, 40, .7), (0, 0, 1)):
        d.ellipse([bx + dx * a - R * rr, by + dy * a - R * rr * .8, bx + dx * a + R * rr, by + dy * a + R * rr * .8], fill=WHITE, outline=INK, width=6)
    for dx, dy, rr in ((-70, 10, .7), (70, 10, .7), (0, -40, .8), (0, 40, .7), (0, 0, 1)):
        d.ellipse([bx + dx * a - R * rr + 6, by + dy * a - R * rr * .8 + 6, bx + dx * a + R * rr - 6, by + dy * a + R * rr * .8 - 6], fill=WHITE)
    sz = int(170 * a); e = emoji_img(code, 340).resize((sz, sz), Image.LANCZOS)
    img.alpha_composite(e, (int(bx - sz / 2), int(by - sz / 2)))

def counter(img, c, p):
    d = ImageDraw.Draw(img)
    v = c["from"] + (c["to"] - c["from"]) * ease(p / 0.6)
    s = f"{int(round(v)):,}".replace(",", ".")
    d.rounded_rectangle([W / 2 - 330 + 10, 150 + 12, W / 2 + 330 + 10, 390 + 12], 40, fill=INK)
    d.rounded_rectangle([W / 2 - 330, 150, W / 2 + 330, 390], 40, fill=WHITE, outline=INK, width=8)
    text_c(d, W / 2, 160, s, 140, RED, 0)
    text_c(d, W / 2, 318, c.get("label", ""), 56, INK, 0)

# ---------- timeline ----------
starts = np.cumsum([0] + DURS)
TOTAL = float(starts[-1]) + 0.8
scenes = spec["scenes"]
assert len(scenes) == len(DURS) == len(spec["caps"]), "una escena y un grupo de subtítulos por frase"

def frame(t):
    i = min(int(np.searchsorted(starts, t, side="right") - 1), len(scenes) - 1)
    sc, lt, D = scenes[i], t - starts[i], DURS[i]
    p = lt / D
    img = background(sc.get("bg"))
    d = ImageDraw.Draw(img)
    x0 = sc.get("x", 0.5) * W
    pose = sc.get("pose", "talk")
    if "walk_to" in sc:
        x1 = sc["walk_to"] * W; q = ease(p / 0.85); x = x0 + (x1 - x0) * q
        if q >= 1: pose = sc.get("end_pose", "idle")
        flip = x1 < x0
    else:
        x, flip = x0, False
    if sc.get("prop"):
        side = 1 if sc.get("prop_side", "right") == "right" else -1
        a = pop(lt / .35); sz = int(sc.get("prop_size", 300) * a)
        e = emoji_img(sc["prop"], 600).resize((max(sz, 1), max(sz, 1)), Image.LANCZOS)
        px = (sc.get("prop_x", None) or (x / W + side * 0.28)) * W
        img.alpha_composite(e, (int(px - sz / 2), int(GROUND - sz + 10 + (6 * math.sin(t * 3) if not sc.get("prop_still") else 0))))
    hd = draw_stick(img, x, pose, t, lt, sc.get("scale", 1.2), flip, sc.get("lie_lift", 0))
    if sc.get("fx"): fx(img, sc["fx"], hd, t, lt)
    if sc.get("bubble"): bubble(img, sc["bubble"], hd, lt)
    if sc.get("counter"): counter(img, sc["counter"], p)
    if sc.get("title"): text_c(d, W / 2, 70, sc["title"], 104, YEL, 12)
    if sc.get("cta"): text_c(d, W / 2, 420, spec["handle"], int(100 * pop(lt / .5)), YEL, 12)
    chunks = spec["caps"][i]; spd = max(D - 0.35, .3) / len(chunks)
    k = min(int(lt / spd), len(chunks) - 1); s = chunks[k]
    hl = any(c.isdigit() for c in s)
    text_c(d, W / 2, 1560, s, int(108 * pop((lt - k * spd) / .15)), YEL if hl else WHITE, 12)
    return img

N = int(TOTAL * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", VOICE, "-i", MUSIC,
                       "-filter_complex", "[2:a]volume=0.16[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,apad[a]",
                       "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", OUT], stdin=subprocess.PIPE)
for n in range(N):
    t = n / FPS
    im = frame(t).convert("RGB")
    fade = min(1, t / 0.25, (TOTAL - t) / 0.4)
    if fade < 1: im = Image.fromarray((np.asarray(im, np.float32) * max(fade, 0)).astype(np.uint8))
    ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait()
print("ok", OUT, round(TOTAL, 2))
