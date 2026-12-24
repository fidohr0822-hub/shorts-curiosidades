# Tiempos por palabra: python3 pipeline/estilo2/palabras.py out/spec.json out/voice_es.wav out/words.json
import sys,json,subprocess,re,difflib,unicodedata,numpy as np
from faster_whisper import WhisperModel
L=json.load(open(sys.argv[1]))["es"]["lines"];D=json.load(open("out/durs_es.json"))
raw=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[2],"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.float32);m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
n=lambda s:re.sub(r"\W","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
out=[];t0=0
for l,d in zip(L,D):
    W=l.split();s,_=m.transcribe(x[int(t0*16000):int((t0+d)*16000)],language="es",word_timestamps=True,beam_size=1,initial_prompt="mil doscientas, setenta, ochenta, cincuenta")
    H=[w for q in s for w in q.words];end=d-.35
    st=[None]*len(W)
    for a,b,c in difflib.SequenceMatcher(None,[n(w) for w in W],[n(h.word) for h in H],autojunk=False).get_matching_blocks():
        for i in range(c):st[a+i]=float(H[b+i].start)
    st[0]=0.0;st.append(end);K=[i for i,v in enumerate(st) if v is not None]
    for a,b in zip(K,K[1:]):
        c=np.cumsum([0]+[len(w)+1 for w in W[a:b]])
        for i in range(a+1,b):st[i]=st[a]+(st[b]-st[a])*c[i-a]/c[-1]
    out.append([[w,round(t0+st[i],3)] for i,w in enumerate(W)]);print(round(t0,2)," ".join(f"{w}@{st[i]:.2f}" for i,w in enumerate(W)));t0+=d
json.dump({"durs":D,"words":out},open(sys.argv[3],"w"),ensure_ascii=False)
