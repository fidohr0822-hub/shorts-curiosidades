# Uso (desde la raíz del repo): python3 pipeline/examples/mes/lote_mes.py semana1 [clave ...]
# Renderiza en serie los videos de la semana; deja videos/<clave>_es.mp4, videos/<clave>_meta.json y out/sheet_<clave>.png
import json, subprocess, sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W = importlib.import_module(sys.argv[1]).V
only = set(sys.argv[2:])
run = lambda *a: subprocess.run(["python3", *a], check=True)
os.makedirs("out", exist_ok=True)
for v in W:
    k = v["k"]
    if only and k not in only: continue
    o = f"videos/{k}_es.mp4"
    if os.path.exists(o) and not only: print("ya existe", k, flush=True); continue
    L = v["L"] + [("Sígueme para más datos curiosos.", "SÍGUEME", dict(type="cta"))]
    json.dump({"es": {"lines": [a for a, _, _ in L]}}, open("out/spec.json", "w"))
    json.dump(dict(handle="@DatoCuriosoAlDia", hook_text=v["hook"], mascot=v["m"], caps=[b.split("/") for _, b, _ in L], scenes=[c for *_, c in L]), open("out/render_es.json", "w"))
    run("pipeline/tts.py", "out/spec.json")
    D = sum(json.load(open("out/durs_es.json")))
    print(k, "voz", round(D, 1), flush=True)
    if D > 41: print("LARGO", k, flush=True); continue
    run("pipeline/music.py", str(int(D) + 5), "out/music.wav", str(v["seed"]))
    run("pipeline/top5.py", "out/render_es.json", "out/voice_es.wav", "out/durs_es.json", "out/music.wav", o)
    meta = {x: v[x] for x in ("k", "m", "fmt", "cat", "title", "desc")}
    meta["first"] = L[0][0]; meta["dur"] = round(D, 1)
    json.dump(meta, open(f"videos/{k}_meta.json", "w"), ensure_ascii=False, indent=1)
    s = json.load(open("out/durs_es.json")); t = 0; ts = [0.05]
    for x in s: ts.append(t + x * .7); t += x
    for i, x in enumerate(ts[:12]): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(x), "-i", o, "-frames:v", "1", "-vf", "scale=240:-1", f"out/f_{i:02}.png"], check=True)
    subprocess.run(f"rm -f out/sheet_{k}.png; ffmpeg -loglevel error -y -i out/f_%02d.png -frames:v 1 -vf tile=6x2 out/sheet_{k}.png; rm out/f_*.png", shell=True)
    print("LISTO", k, flush=True)
