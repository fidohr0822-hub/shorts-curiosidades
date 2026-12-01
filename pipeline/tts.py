# Uso: python3 pipeline/tts.py spec.json   -> crea out/voice_<lang>.wav y out/durs_<lang>.json
import sys, json, numpy as np, soundfile as sf, subprocess, os
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); os.makedirs("out", exist_ok=True)
k = Kokoro("models/kokoro.onnx", "models/voices.bin")
VOICES = {"es": lambda: 0.5*k.get_voice_style("af_heart")+0.5*k.get_voice_style("ef_dora"), "en": lambda: "af_heart"}
CODES = {"es": "es", "en": "en-us"}
FX = "highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=3,aecho=0.8:0.5:30:0.12,loudnorm=I=-14"
for lang in [l for l in ("es", "en") if l in spec]:
    segs, durs = [], []
    for line in spec[lang]["lines"]:
        a, sr = k.create(line, voice=VOICES[lang](), speed=1.08, lang=CODES[lang])
        pad = np.zeros(int(sr*0.35)); segs += [a, pad]; durs.append((len(a)+len(pad))/sr)
    sf.write(f"out/raw_{lang}.wav", np.concatenate(segs), sr)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"out/raw_{lang}.wav","-af",FX,"-ar","24000",f"out/voice_{lang}.wav"],check=True)
    json.dump(durs, open(f"out/durs_{lang}.json","w")); print(lang, [round(d,2) for d in durs])
