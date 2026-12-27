import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_voyager.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def beep(f,d=.09):
    t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.005,(d-t)/.02))
def zap(d=.9,a=500,b=1900):
    t=tt(d);return np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d)))*np.sin(np.pi*t/d)**1.2*.5+noise(d,1500,6000)[:len(t)]*np.sin(np.pi*t/d)*.12
def data(t0,n,g=.2,s=1,step=.075):
    r=np.random.default_rng(s)
    for i in range(n):add(t0+i*step,beep(r.choice([1047,1319,1568,1760,2093])),g,r.random()-.5)
for t in S[1:9]:add(t-.22,whoosh(),.5)
add(0,thump(45,.5),.9);add(.05,pop(700),.45);add(.55,zap(1.0),.4);add(1.72,pop(500),.4);add(1.8,zap(.8,1500,600),.22);add(2.5,thump(55,.4),1);add(2.52,bell(1175,.9),.22)
add(S[1]+.4,thump(60,.35),.9);add(S[1]+.4,hum(2.6,.5),.35)
for i in range(16):add(S[1]+1.8+i*.08,pop(500+i*35),.2)
add(S[2]+.3,zap(1.8,200,900),.3)
for i,t in enumerate((.5,.7,1.0)):add(S[2]+t,pop(600+i*150),.35)
for i in range(16):add(S[3]+.75+i*.125,noise(.02,2500,8000),.5)
add(S[3]+.75,zap(2.0,300,1500),.3);add(S[3]+2.75,bell(1319,.9),.22);add(S[3]+3.5,pop(700),.4);add(S[3]+3.6,zap(.9,900,1800),.25)
data(S[4]+.35,11,.1,2);add(S[4]+1.7,pop(500),.35);add(S[4]+2.05,thump(90,.15),.8);add(S[4]+2.15,squish(.25),.3);add(S[4]+2.45,bell(1568,.7),.2);t=tt(1.7);add(S[4]+2.5,.3*np.sin(2*np.pi*60*t)*np.minimum(1,np.minimum(t/.2,(1.7-t)/.2)),.5)
data(S[5]+.1,6,.18,3);add(S[5]+.7,zap(.7,900,120),.5);add(S[5]+.75,thump(40,.7),1.1);n=noise(1.2,500,6000);add(S[5]+.8,n*np.linspace(1,0,len(n)),.25)
add(S[5]+2.4,zap(1.2,500,1700),.35)
for i,f in enumerate((1047,1319,1568,2093)):add(S[5]+3.6+i*.07,bell(f,1.0),.17)
data(S[5]+3.8,12,.16,4)
add(S[6]+.1,bell(880,1.3),.25);add(S[6]+.7,pop(600),.35)
for i in range(8):add(S[6]+1.7+i*.12,pop(520+i*75),.35,(i%3-1)*.5)
add(S[6]+2.6,thump(70,.25),.6);add(S[6]+4.15,squish(.35),.7);add(S[6]+4.3,zap(.5,300,700),.35);add(S[6]+4.5,pop(420),.4)
add(S[7]+.1,pop(700),.4);add(S[7]+.6,bell(1047,.9),.2)
add(S[8]+.15,pop(700),.45);data(S[8]+.5,8,.12,5)
mix("../../out/voz_voyager.wav","../../out/mix_voyager.wav",[(0,.22),(S[4],.2),(S[5]+.5,.2),(S[5]+.75,.07),(S[5]+3.4,.1),(S[5]+3.8,.26),(S[7],.24),(T-.5,.26),(T,0)],seed=23)
