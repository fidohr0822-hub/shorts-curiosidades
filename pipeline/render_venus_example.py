import numpy as np, subprocess, sys, json, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LANG = sys.argv[1]
W, H, FPS = 1080, 1920, 30
rng = np.random.default_rng(7)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

T = {
 "es": dict(durs=[2.44, 7.39, 3.53, 2.65],
   caps=[["EN VENUS,", "UN DÍA DURA", "MÁS QUE UN AÑO"],
         ["TARDA", "243 DÍAS", "EN GIRAR", "SOBRE SÍ MISMO...", "PERO SOLO", "225 DÍAS", "EN RODEAR EL SOL"],
         ["Y ADEMÁS", "GIRA AL REVÉS:", "EL SOL SALE", "POR EL OESTE"],
         ["SÍGUEME", "PARA UN DATO", "CURIOSO CADA DÍA"]],
   spin="1 GIRO = 243 DÍAS", orbit="1 VUELTA = 225 DÍAS", west="OESTE", east="ESTE",
   handle="@DatoCuriosoAlDia", hook="¿SABÍAS QUE...?"),
 "en": dict(durs=[3.02, 6.84, 4.04, 2.65],
   caps=[["ON VENUS,", "A DAY LASTS", "LONGER THAN A YEAR"],
         ["IT TAKES", "243 DAYS", "TO SPIN ONCE...", "BUT ONLY", "225 DAYS", "TO ORBIT THE SUN"],
         ["AND IT SPINS", "BACKWARDS:", "THE SUN RISES", "IN THE WEST"],
         ["FOLLOW", "FOR A CURIOUS", "FACT EVERY DAY"]],
   spin="1 SPIN = 243 DAYS", orbit="1 ORBIT = 225 DAYS", west="WEST", east="EAST",
   handle="@CuriousFactADay", hook="DID YOU KNOW...?"),
}[LANG]

T["durs"] = json.load(open(f"short/durs_{LANG}.json"))
starts = np.cumsum([0] + T["durs"])
TOTAL = starts[-1] + 0.6
N = int(TOTAL * FPS)

def font(s): return ImageFont.truetype(FONT, s)

# ---------- stars ----------
NS = 420
sx, sy = rng.uniform(0, W, NS), rng.uniform(0, H, NS)
ss, sp = rng.uniform(1, 3.2, NS), rng.uniform(0, 6.28, NS)
def starfield(t, drift=8):
    img = Image.new("RGB", (W, H), (6, 6, 18))
    d = ImageDraw.Draw(img)
    for i in range(NS):
        b = int(140 + 110 * np.sin(t * 2 + sp[i]))
        x = (sx[i] - t * drift * ss[i]) % W
        r = ss[i] / 2
        d.ellipse([x - r, sy[i] - r, x + r, sy[i] + r], fill=(b, b, min(255, b + 20)))
    return img

# ---------- Venus texture ----------
TW, TH = 1024, 512
def noise(scale):
    small = rng.random((TH // scale + 2, TW // scale + 2))
    im = Image.fromarray((small * 255).astype(np.uint8)).resize((TW + 2 * scale, TH + 2 * scale), Image.BICUBIC)
    return np.asarray(im, dtype=np.float32)[:TH, :TW] / 255
lat = np.linspace(-1, 1, TH)[:, None]
n = 0.5 * noise(64) + 0.3 * noise(24) + 0.2 * noise(8)
bands = 0.5 + 0.5 * np.sin(lat * 14 + n * 6)
v = 0.55 * bands + 0.45 * n
c1, c2 = np.array([235, 205, 150]), np.array([190, 135, 70])
tex = (c2[None, None] + (c1 - c2)[None, None] * v[..., None]).astype(np.float32)

S = 900
yy, xx = np.mgrid[0:S, 0:S]
nx, ny = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
rr = nx ** 2 + ny ** 2
inside = rr <= 1
nz = np.sqrt(np.clip(1 - rr, 0, 1))
plat = np.arcsin(np.clip(ny, -1, 1))
plon = np.arctan2(nx, nz)
ty = ((plat / np.pi + 0.5) * (TH - 1)).astype(int)
light = np.clip(0.15 + 0.95 * (-0.6 * nx - 0.25 * ny + 0.75 * nz), 0, 1.15)
edge = np.clip((1 - rr) * 30, 0, 1)
def venus(rot):
    tx = (((plon / np.pi + 1) / 2 + rot) % 1 * (TW - 1)).astype(int)
    col = tex[ty, tx] * light[..., None]
    a = (inside * edge * 255).astype(np.uint8)
    rgba = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a])
    return Image.fromarray(rgba, "RGBA")

def glow(size, color, alpha=170):
    g = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([size * .3, size * .3, size * .7, size * .7], fill=color + (alpha,))
    return g.filter(ImageFilter.GaussianBlur(size / 9))

def paste_c(img, src, cx, cy):
    img.alpha_composite(src, (int(cx - src.width / 2), int(cy - src.height / 2)))

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

# ---------- text ----------
def text_c(d, y, s, size, fill=(255, 255, 255), stroke=10):
    f = font(size)
    w = d.textlength(s, font=f)
    while w > W - 100:
        size -= 4; f = font(size); w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

def caption(d, t):
    for i in range(4):
        if starts[i] <= t < starts[i + 1]:
            chunks = T["caps"][i]
            spd = (T["durs"][i] - 0.35) / len(chunks)
            k = min(int((t - starts[i]) / spd), len(chunks) - 1)
            s = chunks[k]
            hl = any(c.isdigit() for c in s)
            pop = ease((t - starts[i] - k * spd) / 0.12)
            text_c(d, 1180, s, int(92 + 14 * pop), (255, 214, 60) if hl else (255, 255, 255))

# ---------- scenes ----------
def scene1(t, img):
    p = t / starts[1]
    R = 640 + 160 * ease(p)
    paste_c(img, glow(int(R * 2.2), (255, 190, 110), 90), W / 2, 760)
    paste_c(img, venus(t * 0.02).resize((int(R), int(R)), Image.LANCZOS), W / 2, 760)
    d = ImageDraw.Draw(img)
    text_c(d, 180, T["hook"], 84, (255, 214, 60))

def scene2(t, img):
    lt = t - starts[1]; D = T["durs"][1]
    sunx, suny = W / 2, 1000
    paste_c(img, glow(900, (255, 200, 90), 200), sunx, suny)
    d = ImageDraw.Draw(img)
    d.ellipse([sunx - 110, suny - 110, sunx + 110, suny + 110], fill=(255, 236, 170))
    a, b = 430, 300
    d.ellipse([sunx - a, suny - b, sunx + a, suny + b], outline=(255, 255, 255), width=3)
    ang = -np.pi / 2 + 2 * np.pi * ease(lt / D) * 0.95
    vx, vy = sunx + a * np.cos(ang), suny + b * np.sin(ang)
    # trail
    for j in range(40):
        aa = ang - j * 0.04
        r = 9 - j * 0.2
        d.ellipse([sunx + a * np.cos(aa) - r, suny + b * np.sin(aa) - r, sunx + a * np.cos(aa) + r, suny + b * np.sin(aa) + r], fill=(255, 200, 120))
    paste_c(img, venus(lt * 0.004).resize((170, 170), Image.LANCZOS), vx, vy)
    # counters
    frac = ease(lt / D)
    text_c(d, 200, T["orbit"], 64, (255, 214, 60), 8)
    text_c(d, 290, T["spin"], 64, (130, 200, 255), 8)
    # progress bars
    d.rounded_rectangle([140, 400, 940, 430], 15, fill=(40, 40, 60))
    d.rounded_rectangle([140, 400, 140 + 800 * frac, 430], 15, fill=(255, 214, 60))
    d.rounded_rectangle([140, 450, 940, 480], 15, fill=(40, 40, 60))
    d.rounded_rectangle([140, 450, 140 + 800 * frac * 225 / 243, 480], 15, fill=(130, 200, 255))

def scene3(t, img):
    lt = t - starts[2]; D = T["durs"][2]
    sky = np.zeros((H, W, 3), np.float32)
    g = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([70, 30, 15]), np.array([235, 140, 50])
    sky[:] = (top + (bot - top) * g[..., None] ** 1.3)
    base = Image.fromarray(sky.astype(np.uint8)).convert("RGBA")
    img.paste(base)
    p = ease(lt / (D * 0.9))
    sunx, suny = 250, 1150 - 600 * p
    paste_c(img, glow(700, (255, 240, 200), 220), sunx, suny)
    d = ImageDraw.Draw(img)
    d.ellipse([sunx - 80, suny - 80, sunx + 80, suny + 80], fill=(255, 245, 215))
    # ground with ridges
    pts = [(0, H)]
    for x in range(0, W + 40, 40):
        pts.append((x, 1150 + 40 * np.sin(x / 130) + 25 * np.sin(x / 47 + 1)))
    pts.append((W, H))
    d.polygon(pts, fill=(60, 28, 14))
    d.polygon([(0, H), *[(x, 1300 + 30 * np.sin(x / 90)) for x in range(0, W + 40, 40)], (W, H)], fill=(38, 17, 9))
    text_c(d, 1460, "← " + T["west"], 70, (255, 214, 60), 8)
    f = font(56)
    d.text((W - 60 - d.textlength(T["east"] + " →", font=f), 1590), T["east"] + " →", font=f, fill=(200, 160, 130), stroke_width=6, stroke_fill=(0, 0, 0))

def scene4(t, img):
    lt = t - starts[3]
    paste_c(img, glow(1100, (255, 190, 110), 80), W / 2, 760)
    paste_c(img, venus(t * 0.02).resize((560, 560), Image.LANCZOS), W / 2, 760)
    d = ImageDraw.Draw(img)
    s = 1 + 0.06 * np.sin(lt * 6)
    text_c(d, 1460, T["handle"], int(78 * s), (255, 214, 60), 8)

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", f"short/voicefx_{LANG}.wav", "-i", "short/music.wav",
                       "-filter_complex", "[2:a]volume=0.22[m];[1:a][m]amix=inputs=2:duration=longest:normalize=0,apad[a]",
                       "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "160k", f"short/venus_{LANG}.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS
    img = starfield(t).convert("RGBA")
    if t < starts[1]: scene1(t, img)
    elif t < starts[2]: scene2(t, img)
    elif t < starts[3]: scene3(t, img)
    else: scene4(t, img)
    caption(ImageDraw.Draw(img), t)
    fade = min(1, t / 0.3, (TOTAL - t) / 0.4)
    arr = np.asarray(img.convert("RGB"), dtype=np.float32) * max(fade, 0)
    ff.stdin.write(arr.astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
print("done", LANG, TOTAL)
