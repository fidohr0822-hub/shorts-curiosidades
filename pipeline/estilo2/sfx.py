# Efectos sintetizados reutilizables. Uso: import sfx; sfx.start(dur); sfx.add(t, sfx.pop(), .4); sfx.mix(voz, salida, niveles)
import numpy as np,soundfile as sf,subprocess,math
SR=44100;R=np.random.default_rng(4);N=0;fx=None
def start(T):
    global N,fx
    N=int(SR*T);fx=np.zeros((N,2))
def add(t,x,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
tt=lambda d:np.arange(int(d*SR))/SR
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def hp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR)+1e-6;return np.fft.irfft(F/(1+(f/q)**4),len(x))
def thump(f=62,d=.22):
    t=tt(d);return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*30))/30*f/20))*np.exp(-t*20)+.25*lp(R.normal(size=len(t)),900)*np.exp(-t*70)
def whoosh(d=.45):
    t=tt(d);e=np.sin(np.pi*t/d)**2;n=R.normal(size=len(t));return (lp(hp(n,300),1500)*(1-t/d)+lp(hp(n,900),5000)*(t/d))*e
def pop(f=520):
    t=tt(.13);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)
def bell(f,d=1.2):
    t=tt(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(3+k*1.5)) for k,a in((1,1),(2.01,.4),(3.02,.2)))
def hum(d,fa=1.0):
    t=tt(d);w=lp(R.normal(size=len(t)),700)*3;e=np.minimum(1,np.minimum(t/.12,(d-t)/.15));return (.5*np.sin(2*np.pi*80*t)+.35*np.sin(2*np.pi*160*t)+w*(.5+.5*np.sin(2*np.pi*40*t)))*e*fa

def noise(d,lo,hi):
    return hp(lp(R.normal(size=int(d*SR)),hi),lo)
def squish(d=.3):
    t=tt(d);return lp(R.normal(size=len(t)),900)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*(14+30*t)*t))*2
def mix(voz,out,lv,seed=11,gfx=.34):
    """lv: [(t, nivel de musica)]. Baja sola cuando habla la voz."""
    v,sr=sf.read(voz);q=np.arange(N)/SR;v=np.interp(q,np.arange(len(v))/sr,v,right=0)
    subprocess.run(["python3","../music.py",str(int(N/SR)+5),"../../out/music.wav",str(seed)],check=True)
    m,s2=sf.read("../../out/music.wav");m=np.stack([np.interp(q,np.arange(len(m))/s2,m[:,k]) for k in(0,1)],1)
    duck=1-.5*np.clip(lp(np.abs(v),5)/.08,0,1);l=np.interp(q,*zip(*lv));f=np.tanh(fx*.8)
    o=v[:,None]+f*(gfx*(.55+.45*duck))[:,None]+m*(l*duck)[:,None]
    sf.write("../../out/mix_raw.wav",o/max(1,np.abs(o).max()/.98),SR)
    subprocess.run(["ffmpeg","-v","error","-y","-i","../../out/mix_raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","44100",out],check=True)
    r=lambda a:round(20*math.log10(np.sqrt(np.mean(a**2))+1e-9),1);print("voz",r(v),"fx",r(f*gfx),"musica",r(m*l[:,None]))
