import json,numpy as np
from sfx import *;import sfx
J=json.load(open("../../out/words_gato.json"));D=J["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def meow(d=.6,f=560,kit=1.0):
    """maullido: tono que sube y baja, con la boca abriendo (formante que barre)"""
    t=tt(d);u=t/d;f0=f*kit*(.82+.42*np.sin(np.pi*u**.75)-.12*u)*(1+.012*np.sin(2*np.pi*7*t));ph=2*np.pi*np.cumsum(f0)/SR
    F1=(500+900*np.sin(np.pi*u**.8))*kit**.5;F2=(2100-600*u)*kit**.5;x=0
    for k in range(1,15):
        fk=k*f0;x=x+np.sin(k*ph)*(1/k**.7)*(np.exp(-((fk-F1)/420)**2)+.45*np.exp(-((fk-F2)/520)**2)+.06)
    return x*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.16)*.62
def purr(d,cry=0,at_=0):
    t=tt(d);b=(.5+.5*np.sin(2*np.pi*25*t))**3;x=lp(R.normal(size=len(t)),420)*b*2.6+.35*np.sin(2*np.pi*50*t)*b
    if cry:e=np.clip((t-at_)/.25,0,1);x=x+e*.42*sum(np.sin(2*np.pi*400*k*t+.5*np.sin(2*np.pi*5*t))/k**1.4 for k in(1,2,3))*(.65+.35*np.sin(2*np.pi*1.6*t))
    return x*np.minimum(1,np.minimum(t/.2,(d-t)/.25))
def babycry(d=.75):
    t=tt(d);u=t/d;f0=430+110*np.sin(np.pi*u)+9*np.sin(2*np.pi*9*t);ph=2*np.pi*np.cumsum(f0)/SR
    return sum(np.sin(k*ph)/k**.9 for k in range(1,9))*np.minimum(1,np.minimum(t/.05,(d-t)/.2))*.4
for t in S[1:9]:add(t-.22,whoosh(),.45)
add(0,thump(45,.5),.9);add(.95,pop(420),.4);add(1.0,thump(70,.2),.6);add(2.68,meow(.6),.85,-.3);add(3.32,meow(.65,600),.8,.3)
add(S[1]+.1,pop(700),.3);add(S[1]+.45,meow(.42,620,1.7),.6,-.3);add(S[1]+1.08,meow(.45,650,1.7),.6,-.3);add(S[1]+1.4,bell(1568,.7),.18)
add(S[2]+.95,thump(60,.3),.8);add(S[2]+1.0,pop(380),.35)
for q,f in((3.9,600),(4.95,800),(5.65,1000)):add(S[2]+q,pop(f),.42)
add(S[2]+5.7,noise(.8,1500,5000)*np.sin(np.pi*np.linspace(0,1,int(.8*SR))),.12)
add(S[3]+.1,pop(700),.3);add(S[3]+.88,meow(.42),.7,-.3);add(S[3]+1.4,meow(.55,610),.75,-.3)
for i in range(5):add(S[3]+1.85+i*.12,thump(85,.13),.6,.4)
add(S[3]+2.6,thump(120,.12),.5);
for i in range(6):add(S[3]+2.6+i*.04,noise(.03,2000,7000),.35)
w=next(q[1] for q in J["words"][4] if q[0].startswith("llanto"))-S[4]
add(S[4]+.2,purr(D[4]-.4,1,w-.2),.75);add(S[4]+w,bell(1319,.8),.18);add(S[4]+1.9,pop(700),.3)
add(S[5]+.1,babycry(),.42,-.2);add(S[5]+1.0,babycry(.6),.32,-.2);add(S[5]+1.7,purr(1.7,1,0),.7,.2)
add(S[6]+.1,pop(700),.35);add(S[6]+2.35,whoosh(.35),.35);t=tt(1.3);add(S[6]+2.75,np.sin(2*np.pi*(620*t-120*t*t))*np.sin(np.pi*t/1.3)*.4,.3);add(S[6]+4.0,bell(1047,1.0),.2)
add(S[7]+.1,purr(2.4),.6)
for i,f in enumerate((1047,1319,1568,2093)):add(S[7]+1.2+i*.08,bell(f,1.0),.17)
add(S[8]+.05,pop(700),.4);add(S[8]+.4,pop(900),.35);add(S[8]+1.5,pop(700),.45);add(S[8]+2.75,meow(.5,640),.6)
mix("../../out/voz_gato.wav","../../out/mix_gato.wav",[(0,.2),(S[4],.18),(S[4]+.5,.09),(S[6]-.3,.1),(S[6]+.2,.22),(T-.5,.24),(T,0)],seed=42)
