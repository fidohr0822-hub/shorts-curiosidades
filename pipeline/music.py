# Música original de fondo. Uso: python3 pipeline/music.py <segundos> <salida.wav> [semilla]
import numpy as np, soundfile as sf, sys
T=float(sys.argv[1]); out=sys.argv[2]; rs=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
sr=24000; t=np.arange(int(sr*T))/sr; o=np.zeros_like(t)
def hz(m): return 440*2**((m-69)/12)
prog=[[50,57,62,65],[46,53,58,62],[48,55,60,64],[45,52,57,61]]; rs.shuffle(prog)
bar=2.4
for ci in range(int(T/bar)+1):
    ch=prog[ci%4]; s=ci*bar; seg=(t>=s)&(t<s+bar+0.8)
    env=np.clip((t-s)/0.6,0,1)*np.clip((s+bar+0.8-t)/0.8,0,1)
    for m in ch:
        for det in (-0.1,0.1): o+=seg*env*0.045*np.sin(2*np.pi*hz(m+det)*t)
    o+=seg*env*0.06*np.sin(2*np.pi*hz(ch[0]-12)*t)
arp=[0,3,7,10,7,3]
for k in range(int(T/0.3)):
    s=k*0.3; ch=prog[int(s/bar)%4]; m=ch[0]+12+arp[k%6]
    seg=(t>=s)&(t<s+0.5); o+=0.035*np.exp(-np.clip(t-s,0,None)*7)*seg*np.sin(2*np.pi*hz(m)*t)
for k in range(int(T/0.6)):  # pulso suave
    s=k*0.6; seg=(t>=s)&(t<s+0.15); o+=0.05*seg*np.exp(-np.clip(t-s,0,None)*30)*np.sin(2*np.pi*55*t)
o/=np.abs(o).max(); o*=0.8
sf.write(out,np.stack([o,o],1),sr)
