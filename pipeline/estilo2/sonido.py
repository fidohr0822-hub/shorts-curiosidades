# Efectos de sonido sintetizados + música + voz -> out/mix_colibri.wav
import numpy as np,soundfile as sf,subprocess,math
SR=44100;T=35.1;N=int(SR*T);R=np.random.default_rng(4);S=[0,3.4,6.01,9.28,13.01,17.11,20.08,25.0,28.02,31.91];TURN=29.82
fx=np.zeros((N,2))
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
for t in S[1:6]+[S[8],S[9]]:add(t-.22,whoosh(),.55)
for t in np.arange(0,3.2,1/6.5):add(t,thump(70,.14),.5)
add(0,hum(3.3),.10);add(.02,thump(45,.5),.9)
for k in range(3):
    t=S[1]+.02+k*60/70
    if t<S[2]-.1:add(t,thump(58,.3),.95);add(t+.22,thump(50,.25),.5)
add(S[2]+.05,pop(),.4);add(S[2]+1.0,whoosh(.35),.3);add(S[2]+1.4,bell(1900,.8),.28);add(S[2]+1.42,thump(80,.25),.6);add(S[2]+1.62,pop(700),.4)
for k in range(2):add(S[3]+.15+k*.55,whoosh(.42),.4)
add(S[3]+1.5,hum(2.1),.34)
for k in range(14):add(S[3]+1.5+k*.057,pop(500+k*45),.13)
add(S[3]+2.3,bell(1320,.9),.2)
add(S[4],hum(4.0),.14)
for t in(.5,1.75,2.95):add(S[4]+t,pop(850),.3);add(S[4]+t+.12,pop(1150),.25);add(S[4]+t+.05,bell(1568,.7),.12)
add(S[5],hum(.7),.18)
for t in(1.7,2.0,2.3,2.6):add(S[5]+t,pop(330)*.8,.3)
for i in range(3):add(S[5]+.8+i*.3,pop(420+i*130),.35)
# noche: grillos
t=tt(TURN-S[5]-.4);cr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*1.4*t)>.2);e=np.minimum(1,t/2)*np.where(t<S[7]-S[5],1,np.clip(1-(t-(S[7]-S[5]))/1.5,0,1));add(S[5]+.4,lp(cr*e,6000),.035)
# apagón y latidos con la misma fase que la imagen
d=2.6;t=tt(d);add(S[6]+.1,np.sin(2*np.pi*(320*t-52*t*t))*np.exp(-t*.9)*np.minimum(1,(d-t)/.3),.13)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
def bpm(t):
    if t<S[7]:return 500+(50-500)*ss(.7,4.0,t-S[6])
    if t<S[8]:return 50+1150*ss(.6,2.8,t-S[7])**2
    return 50
ph=0;last=-1
for i in range(int(TURN*60)):
    ph+=min(bpm(i/60),390)/3600
    if i/60>=S[6] and int(ph)!=last:add(i/60,thump(56,.28),.75 if bpm(i/60)<200 else .5)
    last=int(ph)
t=tt(1.9);add(S[7]+.8,lp(R.normal(size=len(t)),500)*(np.sin(2*np.pi*17*t)*.5+.5)*np.sin(np.pi*t/1.9),.7)
t=tt(1.6);add(TURN-1.0,hp(lp(R.normal(size=len(t)),3500),500)*np.clip(t/1.0,0,1)**3*(t<1.0),.4)
add(TURN,thump(42,.7),1.2)
for i,f in enumerate((784,988,1175,1568)):add(TURN+i*.07,bell(f,1.4),.2,(-1)**i*.3)
add(TURN,hum(1.9),.2);add(S[9]+.15,pop(700),.45);add(S[9],hum(2.6),.1)
for t,x in((1.0,.0),):pass
fx=np.tanh(fx*.8)
v,sr=sf.read("../../out/voice_es.wav");q=np.arange(N)/SR;v=np.interp(q,np.arange(len(v))/sr,v,right=0)
subprocess.run(["python3","../music.py","40","../../out/music.wav","2109"],check=True)
m,sr2=sf.read("../../out/music.wav");m=np.stack([np.interp(q,np.arange(len(m))/sr2,m[:,k]) for k in(0,1)],1)
env=lp(np.abs(v),5);duck=1-.5*np.clip(env/.08,0,1)
lvl=np.interp(q,[0,S[6]-.2,S[6]+.8,TURN-.1,TURN,T-.5,T],[.2,.2,.07,.07,.3,.26,0])
o=v[:,None]*1.0+fx*(.34*(.55+.45*duck))[:,None]+m*(lvl*duck)[:,None]
sf.write("../../out/mix_raw.wav",o/max(1,np.abs(o).max()/.98),SR)
subprocess.run(["ffmpeg","-v","error","-y","-i","../../out/mix_raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","44100","../../out/mix_colibri.wav"],check=True)
rms=lambda a:20*math.log10(np.sqrt(np.mean(a**2))+1e-9);print("voz",round(rms(v),1),"fx",round(rms(fx*.34),1),"musica",round(rms(m*lvl[:,None]),1))
