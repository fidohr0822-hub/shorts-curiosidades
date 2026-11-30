# Render del Short "pulpo: 3 corazones". Uso: python3 pipeline/render_octopus.py es|en
import numpy as np, subprocess, sys, json, os, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LANG = sys.argv[1]
W, H, FPS = 1080, 1920, 30
rng = np.random.default_rng(11)
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
if not os.path.exists(FONT): FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
spec = json.load(open("out/spec.json"))[LANG]
YEL, WHT, BLU, RED, PINK = (255, 214, 60), (255, 255, 255), (90, 170, 255), (235, 70, 80), (240, 110, 130)
T = {"es": dict(hook="¡TIENE 3 CORAZONES!", hearts="CORAZONES", cu="COBRE = AZUL", handle="@DatoCuriosoAlDia", gills="BRANQUIAS", body="CUERPO",
                neur="NEURONAS", arms="EN LOS BRAZOS", swim="NADANDO", crawl="ARRASTRÁNDOSE", stop="SE DETIENE"),
     "en": dict(hook="IT HAS 3 HEARTS!", hearts="HEARTS", cu="COPPER = BLUE", handle="@CuriousFactADay", gills="GILLS", body="BODY",
                neur="NEURONS", arms="IN THE ARMS", swim="SWIMMING", crawl="CRAWLING", stop="STOPPED")}[LANG]
durs = json.load(open(f"out/durs_{LANG}.json"))
caps = spec["caps"]
starts = np.cumsum([0] + durs)
TOTAL = starts[-1] + 0.6
N = int(TOTAL * FPS)
fcache = {}
def font(s):
    if s not in fcache: fcache[s] = ImageFont.truetype(FONT, s)
    return fcache[s]
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pop(x): x = min(max(x, 0), 1); return 1 + 0.25 * np.sin(x * np.pi) if x < 1 else 1

# ---------- music (original, numpy) ----------
def make_music(path, dur=46.0, sr=44100):
    t = np.arange(int(dur * sr)) / sr
    out = np.zeros_like(t)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    beat = 60 / 112
    for bar in range(int(dur / (beat * 4)) + 1):
        ch = chords[bar % 4]; t0 = bar * beat * 4
        for n in ch:  # pad
            f = 440 * 2 ** ((n - 69) / 12); m = (t >= t0) & (t < t0 + beat * 4)
            tt = t[m] - t0; env = np.minimum(tt / 0.4, 1) * np.minimum((beat * 4 - tt) / 0.4, 1)
            out[m] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt))
        for k in range(8):  # pluck arpeggio
            n = ch[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12; f = 440 * 2 ** ((n - 69) / 12)
            s0 = t0 + k * beat / 2; m = (t >= s0) & (t < s0 + 0.6)
            tt = t[m] - s0; out[m] += 0.09 * np.exp(-tt * 7) * np.sin(2 * np.pi * f * tt) * (1 + 0.2 * np.sin(2 * np.pi * 3 * f * tt))
        for k in range(4):  # soft kick
            s0 = t0 + k * beat; m = (t >= s0) & (t < s0 + 0.25); tt = t[m] - s0
            out[m] += 0.18 * np.exp(-tt * 18) * np.sin(2 * np.pi * (50 + 80 * np.exp(-tt * 30)) * tt)
    out *= np.minimum(1, (dur - t) / 2)
    out /= np.abs(out).max() * 1.1
    sf.write(path, np.stack([out, out], 1), sr)
if not os.path.exists("out/music.wav"): make_music("out/music.wav")

# ---------- background: ocean ----------
g = np.linspace(0, 1, H)[:, None, None]
top, bot = np.array([10, 70, 120]), np.array([3, 12, 35])
BG = Image.fromarray((top + (bot - top) * g ** 0.8).repeat(W, 1).astype(np.uint8))
NB = 70
bx, by0, bs, bv = rng.uniform(0, W, NB), rng.uniform(0, H, NB), rng.uniform(4, 16, NB), rng.uniform(60, 180, NB)
def background(t):
    img = BG.copy().convert("RGBA")
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rays)
    for k in range(5):
        x = 150 + k * 210 + 60 * np.sin(t * 0.5 + k)
        d.polygon([(x - 30, 0), (x + 30, 0), (x + 260, H), (x + 80, H)], fill=(150, 220, 255, 18))
    img.alpha_composite(rays.filter(ImageFilter.GaussianBlur(25)))
    d = ImageDraw.Draw(img)
    for i in range(NB):
        y = (by0[i] - t * bv[i]) % (H + 40) - 20; x = bx[i] + 12 * np.sin(t * 2 + i); r = bs[i]
        d.ellipse([x - r, y - r, x + r, y + r], outline=(180, 230, 255, 120), width=2)
    return img

# ---------- drawn shapes ----------
def heart_pts(cx, cy, s):
    u = np.linspace(0, 2 * np.pi, 60)
    x = 16 * np.sin(u) ** 3; y = 13 * np.cos(u) - 5 * np.cos(2 * u) - 2 * np.cos(3 * u) - np.cos(4 * u)
    return list(zip(cx + x * s / 16, cy - y * s / 16))
def heart(d, cx, cy, s, col):
    d.polygon(heart_pts(cx, cy, s), fill=col, outline=(0, 0, 0), width=max(3, int(s / 12)))
    d.ellipse([cx - s * .55, cy - s * .55, cx - s * .25, cy - s * .3], fill=(255, 255, 255, 120))

def octopus(img, cx, cy, sc, t, col=(235, 90, 110), swim=0.0, eyes=True):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    dark = tuple(int(c * 0.75) for c in col)
    for a in range(8):
        base = -0.95 + a * (1.9 / 7)
        bxp = cx + base * 150 * sc; byp = cy + 120 * sc
        L = 26
        for j in range(L):
            u = j / L
            spread = base * (1 - swim) + base * 0.25 * swim
            x = bxp + spread * 240 * sc * u + 40 * sc * np.sin(t * 3 + a + u * 5) * u
            y = byp + (330 + 150 * swim) * sc * u - 60 * sc * (1 - swim) * u * u * abs(base)
            r = (34 - 26 * u) * sc
            d.ellipse([x - r, y - r, x + r, y + r], fill=col if j % 2 == 0 or u < .3 else dark)
            if j % 5 == 3 and u > .2:
                d.ellipse([x - r * .35, y + r * .1, x + r * .35, y + r * .6], fill=(255, 200, 200))
    hw, hh = 170 * sc, (210 + 30 * swim) * sc
    d.ellipse([cx - hw, cy - hh * 1.35, cx + hw, cy + hh * 0.75], fill=col, outline=dark, width=int(6 * sc) + 1)
    d.ellipse([cx - hw * .55, cy - hh * 1.15, cx - hw * .1, cy - hh * .75], fill=(255, 170, 180, 150))
    if eyes:
        for s in (-1, 1):
            ex, ey = cx + s * 70 * sc, cy + 10 * sc
            d.ellipse([ex - 38 * sc, ey - 38 * sc, ex + 38 * sc, ey + 38 * sc], fill=WHT)
            d.ellipse([ex - 18 * sc, ey - 14 * sc, ex + 18 * sc, ey + 22 * sc], fill=(20, 20, 30))
    img.alpha_composite(lay)

def glow(size, color, alpha=170):
    gl = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([size * .3, size * .3, size * .7, size * .7], fill=color + (alpha,))
    return gl.filter(ImageFilter.GaussianBlur(size / 9))
GLOWS = {}
def paste_glow(img, size, color, alpha, cx, cy):
    k = (size, color, alpha)
    if k not in GLOWS: GLOWS[k] = glow(size, color, alpha)
    src = GLOWS[k]; img.alpha_composite(src, (int(cx - size / 2), int(cy - size / 2)))

def text_c(d, y, s, size, fill=WHT, stroke=10, x=None):
    f = font(size); w = d.textlength(s, font=f)
    while w > W - 100: size -= 4; f = font(size); w = d.textlength(s, font=f)
    xx = (W - w) / 2 if x is None else x - w / 2
    d.text((xx, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

def caption(d, t):
    for i in range(len(caps)):
        if starts[i] <= t < starts[i + 1]:
            ch = caps[i]; spd = (durs[i] - 0.35) / len(ch)
            k = min(int((t - starts[i]) / spd), len(ch) - 1); s = ch[k]
            hl = any(c.isdigit() for c in s)
            pp = ease((t - starts[i] - k * spd) / 0.12)
            text_c(d, 1330, s, int(96 + 16 * pp), YEL if hl else WHT, 11)

def beat(t, bpm=80):  # 0..1 pulse
    p = (t * bpm / 60) % 1
    return np.exp(-p * 8)

# ---------- scenes ----------
def s_hook(t, img, lt, D):
    octopus(img, W / 2, 780 + 15 * np.sin(t * 2), 1.0 + 0.1 * ease(lt / D), t)
    d = ImageDraw.Draw(img)
    for k, (hx, hy) in enumerate([(250, 520), (540, 430), (830, 520)]):
        a = (lt + 0.3 - k * 0.3) / 0.25
        if a > 0:
            s = 70 * pop(a) * (1 + 0.12 * beat(t + k * .2))
            heart(d, hx, hy, s, RED)
    text_c(d, 150, T["hook"], 100, YEL, 12)

def s_diagram(t, img, lt, D):
    cx, cy = W / 2, 800
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 260, cy - 380, cx + 260, cy + 250], fill=(235, 90, 110, 70), outline=(255, 170, 180), width=6)
    # gills
    for s in (-1, 1):
        gx = cx + s * 300
        for j in range(5):
            d.arc([gx - 60, cy - 60 + j * 26, gx + 60, cy + 40 + j * 26], 200 if s < 0 else -20, 340 if s < 0 else 160 + 0, fill=(255, 150, 170), width=8)
        text_c(d, cy + 200, T["gills"], 46, WHT, 6, x=gx)
        bh = 60 * (1 + 0.2 * beat(t))
        if lt > 0.3: heart(d, cx + s * 150, cy - 10, bh, BLU)
        # flow dots
        for k in range(4):
            u = ((t * 1.2 + k / 4) % 1)
            x = cx + s * (150 + 120 * u); y = cy - 10
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=BLU)
    if lt > 1.5:
        heart(d, cx, cy - 200, 95 * (1 + 0.2 * beat(t + .3)), RED)
        for k in range(6):
            u = ((t * 1.0 + k / 6) % 1); ang = k / 6 * 2 * np.pi
            x = cx + np.cos(ang) * 230 * u; y = cy - 200 + np.sin(ang) * 230 * u
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 120, 120))
        text_c(d, cy - 420, T["body"], 54, YEL, 7)
    n = 2 if lt < 1.5 else 3
    text_c(d, 170, f"{n} {T['hearts']}", 110, YEL, 12)

def drop(d, cx, cy, s, col):
    pts = [(cx, cy - 1.7 * s)] + [(cx + s * np.cos(a), cy + s * np.sin(a)) for a in np.linspace(-0.35, np.pi + 0.35, 40)]
    d.polygon(pts, fill=col, outline=(0, 0, 0), width=8)

def s_blood(t, img, lt, D):
    d = ImageDraw.Draw(img)
    a = ease(lt / 0.5)
    # human (red, iron) shrinks to the left, octopus blue grows
    drop(d, 290, 760, 130 * (1 - 0.3 * ease((lt - 1.5) / 0.6)), (200, 40, 50))
    text_c(d, 700, "Fe", 90, WHT, 8, x=290)
    if lt > 1.8:
        d.line([200, 640, 380, 880], fill=(0, 0, 0), width=26); d.line([200, 640, 380, 880], fill=WHT, width=14)
    s = 190 * a * (1 + 0.04 * np.sin(t * 5))
    if s > 5:
        paste_glow(img, 700, (80, 160, 255), 140, 760, 760)
        drop(d, 760, 780, s, (40, 110, 240))
        if lt > 1.2: text_c(d, 700, "Cu", int(110 * pop((lt - 1.2) / 0.3)), YEL, 9, x=760)
    text_c(d, 170, T["cu"], 110, YEL, 12)

def s_neurons(t, img, lt, D):
    octopus(img, W / 2, 620, 0.85, t, col=(200, 80, 120))
    d = ImageDraw.Draw(img)
    p = ease(lt / (D * 0.6))
    nr = rng_n
    lit = int(len(nr) * p)
    for i, (x, y, inarm) in enumerate(nr[:lit]):
        b = 0.6 + 0.4 * np.sin(t * 9 + i)
        c = (int(255 * b), int(240 * b), 120) if inarm else (int(150 * b), int(220 * b), 255)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=c)
    val = int(500_000_000 * p)
    sep = "." if LANG == "es" else ","
    text_c(d, 150, f"{val:,}".replace(",", sep), 104, YEL, 12)
    text_c(d, 280, T["neur"], 60, WHT, 8)
    if lt > D * 0.55:
        # pie 2/3
        cx, cy, r = W / 2, 1120, 85
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 220, 255), outline=(0, 0, 0), width=6)
        d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 240 * ease((lt - D * .55) / .5), fill=YEL, outline=(0, 0, 0), width=6)
_r = np.random.default_rng(3); rng_n = []
for _ in range(110):  # neurons in arms (yellow)
    a = _r.integers(0, 8); base = -0.95 + a * (1.9 / 7); u = _r.uniform(.15, .9)
    rng_n.append((W / 2 + base * 150 * .85 + base * 240 * .85 * u, 620 + 120 * .85 + 330 * .85 * u - 60 * .85 * u * u * abs(base), True))
for _ in range(55):  # in head (blue)
    rng_n.append((W / 2 + _r.uniform(-110, 110), 620 + _r.uniform(-230, 40), False))
_r.shuffle(rng_n); rng_n = [tuple(x) for x in rng_n]

def ecg(d, t, lt, x0, y0, w, flat_from):
    pts = []
    for i in range(160):
        x = x0 + w * i / 159; tt = lt - (159 - i) / 159 * 2.0
        if tt > flat_from: y = 0
        else:
            ph = (tt * 1.4) % 1; y = 0
            if .1 < ph < .14: y = -110 * np.sin((ph - .1) / .04 * np.pi)
            elif .14 < ph < .18: y = 50 * np.sin((ph - .14) / .04 * np.pi)
        pts.append((x, y0 + y))
    d.line(pts, fill=(0, 0, 0), width=16); d.line(pts, fill=(90, 255, 140) if lt < flat_from + .3 else (255, 80, 80), width=8)

def s_swim(t, img, lt, D):
    p = ease(lt / D)
    octopus(img, W / 2 + 40 * np.sin(t * 2), 980 - 300 * p, 0.8, t * 1.6, swim=0.8)
    d = ImageDraw.Draw(img)
    stopped = lt > 1.4
    hs = 80 * (1 + (0 if stopped else 0.2 * beat(t)))
    heart(d, W / 2, 400, hs, (120, 120, 130) if stopped else RED)
    ecg(d, t, lt, 90, 230, 900, 1.4)
    if stopped and int(t * 4) % 2 == 0: text_c(d, 500, T["stop"], 70, (255, 90, 90), 9)
    text_c(d, 80, T["swim"], 60, WHT, 8)

def s_crawl(t, img, lt, D):
    d = ImageDraw.Draw(img)
    floor = [(0, H)] + [(x, 1180 + 25 * np.sin(x / 120)) for x in range(0, W + 40, 40)] + [(W, H)]
    d.polygon(floor, fill=(150, 125, 80))
    for k in range(9):
        rx = (k * 140 + 30) % W; d.ellipse([rx - 30, 1170, rx + 30, 1205], fill=(110, 105, 100))
    octopus(img, 180 + 700 * ease(lt / D), 900, 0.7, t * 0.7)
    d = ImageDraw.Draw(img)
    heart(d, W / 2, 380, 80 * (1 + 0.2 * beat(t)), RED)
    ecg(d, t, lt + 10, 90, 230, 900, 99)
    text_c(d, 80, T["crawl"], 60, WHT, 8)

def s_cta(t, img, lt, D):
    octopus(img, W / 2, 800 + 15 * np.sin(t * 2), 0.95, t)
    d = ImageDraw.Draw(img)
    for k, hx in enumerate([300, 540, 780]):
        heart(d, hx, 360, 55 * (1 + 0.15 * beat(t + k * .2)), RED)
    s = 1 + 0.06 * np.sin(lt * 6)
    text_c(d, 1580, T["handle"], int(84 * s), YEL, 10)

SC = [s_hook, s_diagram, s_blood, s_neurons, s_swim, s_crawl, s_cta]
os.makedirs("videos", exist_ok=True)
slug = os.environ.get("SLUG", "octopus"); date = os.environ.get("DATE")
outp = f"videos/{date}_{slug}_{LANG}.mp4"
only = os.environ.get("FRAMES")  # e.g. "0.1,6,12" -> PNGs only
if only:
    for ts in only.split(","):
        t = float(ts); img = background(t)
        i = int(np.searchsorted(starts, t, side="right") - 1); i = min(i, len(SC) - 1)
        SC[i](t, img, t - starts[i], durs[i]); caption(ImageDraw.Draw(img), t)
        img.convert("RGB").save(f"out/frame_{LANG}_{ts}.png")
    sys.exit()
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", f"out/voice_{LANG}.wav", "-i", "out/music.wav",
                       "-filter_complex", "[2:a]volume=0.20[m];[1:a][m]amix=inputs=2:duration=longest:normalize=0,apad[a]",
                       "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", outp], stdin=subprocess.PIPE)
for fi in range(N):
    t = fi / FPS; img = background(t)
    i = min(int(np.searchsorted(starts, t, side="right") - 1), len(SC) - 1)
    SC[i](t, img, t - starts[i], durs[i])
    caption(ImageDraw.Draw(img), t)
    fade = min(1, (TOTAL - t) / 0.4)  # no fade-in: hook visible from frame 0
    arr = np.asarray(img.convert("RGB"), dtype=np.float32) * max(fade, 0)
    ff.stdin.write(arr.astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
print("done", outp, TOTAL)
