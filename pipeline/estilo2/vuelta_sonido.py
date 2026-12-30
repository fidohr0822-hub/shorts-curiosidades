import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_vuelta.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def beep(f,d=.09):
    t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.005,(d-t)/.02))
def zap(d=.9,a=500,b=1900):
    t=tt(d);return np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d)))*np.sin(np.pi*t/d)**1.2*.5+noise(d,1500,6000)[:len(t)]*np.sin(np.pi*t/d)*.12
def wind(d,lo=300,hi=2500):
    n=noise(d,lo,hi);k=np.linspace(0,1,len(n));return n*np.minimum(1,np.minimum(k/.15,(1-k)/.2))
def bells(t0,F=(1047,1319,1568,2093),g=.17):
    for i,f in enumerate(F):add(t0+i*.07,bell(f,1.0),g)
for t in S[1:9]:add(t-.22,whoosh(),.5)
add(0,thump(45,.5),.9);add(0,wind(3.4),.22)
for i in range(22):add(.2+i*.08,beep(500+i*45,.05),.13,(i%3-1)*.4)
add(1.95,bell(1319,1.0),.24);add(1.95,thump(60,.35),.8);add(3.75,pop(420),.5);add(3.8,zap(.5,700,250),.25)
add(S[1]+.5,pop(600),.35);add(S[1]+1.45,thump(55,.4),1);add(S[1]+2.4,zap(1.9,250,900),.28);bells(S[1]+4.15,(1047,1568),.16)
add(S[2],wind(2.2,400,4000),.3);add(S[2]+.28,thump(60,.35),.9);add(S[2]+1.15,pop(700),.35)
for k in(2.45,3.7):add(S[2]+k,whoosh(),1.0);add(S[2]+k,thump(50,.4),.8)
add(S[3]+.3,pop(650),.35)
for i in range(14):add(S[3]+1.1+i*.075,beep(620+i*55,.05),.15,(i%2-.5)*.8)
add(S[3]+2.1,bell(1568,.9),.24)
for i in range(4):add(S[4]+.1+i*.12,pop(420+i*90),.35)
add(S[4]+1.6,pop(600),.35);add(S[4]+2.4,thump(65,.3),.7);t=tt(1.6);add(S[4]+3.05,.3*np.sin(2*np.pi*95*t)*np.minimum(1,np.minimum(t/.2,(1.6-t)/.2)),.35);add(S[4]+3.05,bell(1175,.9),.25);add(S[4]+3.6,pop(700),.35)
for i in range(14):add(S[5]+.5+i*.1,noise(.02,2500,8000),.5)
add(S[5]+1.95,thump(80,.2),.6);add(S[5]+2.5,pop(650),.4)
for i in range(5):add(S[5]+2.8+i*.12,noise(.02,2500,8000),.6)
add(S[5]+4.1,thump(60,.35),.8);bells(S[5]+4.55);add(S[5]+5.05,pop(700),.4)
add(S[6],wind(1.9,150,1200),.3);add(S[6]+.6,thump(50,.5),.9);add(S[6]+1.9,zap(1.6,200,600),.25);add(S[6]+2.2,pop(600),.35);add(S[6]+2.6,bell(880,1.4),.25)
add(S[7]+.2,pop(650),.35)
for i in range(18):add(S[7]+.8+i*.1,beep(900+(i%2)*200,.03),.1)
add(S[7]+2.6,thump(60,.35),.9);add(S[7]+2.65,bell(1319,1.0),.22)
bells(S[8]+.05,(1047,1319,1568,2093,2637),.17)
for k in(.35,.75,1.0):add(S[8]+k,noise(.35,800,7000)*np.exp(-np.linspace(0,7,len(noise(.35,800,7000)))),.35,(k-.7)*1.2)
add(S[8]+1.2,pop(700),.45)
mix("../../out/voz_vuelta.wav","../../out/mix_vuelta.wav",[(0,.22),(S[4],.19),(S[4]+3.1,.15),(S[5],.2),(S[6],.24),(S[8],.26),(T-.5,.28),(T,0)],seed=31)
