import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_cuervo.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def caw(f=520,d=.3):
    t=tt(d);e=np.minimum(1,t/.02)*np.exp(-t*6);ph=2*np.pi*np.cumsum(f*(1.12-.5*t/d)+22*np.sin(2*np.pi*68*t))/SR
    x=sum(np.sin(k*ph)/k**.6 for k in range(1,9))+.9*R.normal(size=len(t));return hp(lp(x,2600),500)*e*.5
def caws(a,b,g=.45,s=1):
    r=np.random.default_rng(s);t=a
    while t<b:add(t,caw(430+r.random()*190,.24+r.random()*.1),g*(.6+.4*r.random()),r.random()*1.4-.7);t+=.2+r.random()*.22
def flap(a,n,g=.4):
    for i in range(n):add(a+i*.1,noise(.08,200,1800)*np.sin(np.pi*np.linspace(0,1,int(.08*SR))),g)
for t in S[1:9]:add(t-.22,whoosh(),.5)
add(0,thump(45,.5),.9);add(.15,caw(480,.35),.4);add(1.5,noise(.05,1500,7000),.8);add(1.6,pop(1200),.3);add(1.75,bell(1568,.6),.15)
add(S[1]+.15,pop(700),.35);add(S[1]+2.6,thump(70,.3),1);add(S[1]+2.6,pop(300),.4);flap(S[1]+2.95,5);add(S[1]+3.4,whoosh(.4),.8);add(S[1]+3.8,thump(80,.25),.9)
for i in range(7):add(S[1]+4.0+i*.09,pop(500+i*70),.35)
flap(S[2]+.15,15,.45);add(S[2]+.3,bell(1175,.8),.18);add(S[2]+2.8,noise(.05,1500,7000),.9);add(S[2]+2.95,bell(1568,.8),.2)
for i in range(4):add(S[3]+.4+i*.35,thump(75,.15),.6)
add(S[3]+1.95,thump(42,.7),1.1);caws(S[3]+2.3,S[4]-.15,.5,1)
add(S[4]+.1,bell(880,1.0),.15);add(S[4]+1.1,pop(500),.35);add(S[4]+2.9,thump(50,.5),1);caws(S[4]+3.2,S[5]-.15,.4,2)
add(S[5]+.1,bell(220,1.0),.35);flap(S[5]+.35,12,.4);caws(S[5]+2.0,S[5]+3.0,.45,3)
for i in range(4):add(S[5]+3.1+i*.1,pop(600+i*90),.4)
add(S[6]+.1,pop(700),.35);add(S[6]+.4,pop(900),.25)
for i,t in enumerate((1.0,2.3,2.8)):add(S[6]+t,caw(470+i*50),.5,i*.6-.6);add(S[6]+t+.05,pop(700+i*200),.35)
add(S[6]+2.45,bell(1319,.9),.2)
add(S[7]+.3,pop(600),.35)
for i in range(4):add(S[7]+2.0+i*.22,caw(450+i*40,.2),.35,i*.4-.6);add(S[7]+2.0+i*.22,pop(700+i*100),.3)
add(S[8]+.15,pop(700),.45);add(S[8]+.6,caw(500,.25),.35)
mix("../../out/voz_cuervo.wav","../../out/mix_cuervo.wav",[(0,.22),(S[3]+1.8,.24),(S[3]+2.2,.13),(S[4],.22),(S[5],.12),(S[5]+2,.2),(S[7],.26),(T-.5,.26),(T,0)])
