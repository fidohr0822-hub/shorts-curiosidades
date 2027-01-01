import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_mosquito.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def buzz(d=1.2,f=520,sw=60,sp=1.7,ph=0):
    """zumbido de mosquito que se acerca y se aleja"""
    t=tt(d);f0=f+sw*np.sin(2*np.pi*sp*t+ph)+14*np.sin(2*np.pi*11*t);p=2*np.pi*np.cumsum(f0)/SR
    return sum(np.sin(k*p)/k**1.1 for k in range(1,7))*np.sin(np.pi*t/d)**.8*(.7+.3*np.sin(2*np.pi*sp*t+ph+1))*.4
for t in S[1:9]:add(t-.22,whoosh(),.45)
add(0,thump(45,.4),.8);add(0,buzz(3.1,540,90),.5,-.5);add(.2,buzz(2.8,640,70,2.3,1),.35,-.2)
for i in range(6):add(.5+i*.3,pop(820+i*50),.26,-.4)
add(3.15,noise(.3,300,2500)*np.linspace(0,1,int(.3*SR)),.3);add(3.4,thump(48,.45),1.1);add(3.42,bell(988,.8),.2)
add(S[1]+.2,pop(650),.35);add(S[1]+.35,thump(70,.25),.8);add(S[1]+.35,pop(330),.4);add(S[1]+.1,buzz(1.3,500),.35)
add(S[1]+1.7,squish(.9),.55);add(S[1]+2.0,pop(500),.3)
for i in range(22):add(S[1]+2.85+i*.03,pop(600+i*30),.13,(i%3-1)*.4)
add(S[1]+3.0,bell(1319,.8),.18)
b=noise(1.4,400,2600);add(S[2]+.3,b*np.sin(np.pi*np.linspace(0,1,len(b)))**1.4,.45,-.4);add(S[2]+.9,pop(650),.35);add(S[2]+1.3,pop(520),.35);add(S[2]+1.5,buzz(2.5,470,60),.42,.4);add(S[2]+2.45,pop(760),.35)
for i in range(8):add(S[3]+.3+i*.17,pop(420+(i*137)%400),.14,(i%3-1)*.5)
add(S[3]+.45,pop(650),.3)
for i in range(3):add(S[3]+1.9+i*.45,buzz(1.0,520+i*70),.32,(i-1)*.5);add(S[3]+2.9+i*.45,bell(1319+i*260,.6),.16)
add(S[4]+.95,pop(650),.35);add(S[4]+1.0,buzz(3.9,560,100,1.9),.4,-.5);add(S[4]+1.3,buzz(3.6,660,80,2.7,2),.35,-.3);add(S[4]+1.6,buzz(3.2,470,70,1.3,1),.35,-.6)
for i in range(14):add(S[4]+1.2+i*.1,pop(480+i*45),.13,-.3)
add(S[4]+2.55,thump(50,.45),1.1);add(S[4]+2.6,bell(1319,1.0),.24);add(S[4]+4.0,pop(600),.3)
add(S[5]+.4,pop(650),.35)
for i,q in enumerate((2.2,2.84,3.52)):add(S[5]+q,pop(520+i*130),.42,(i-1)*.5);add(S[5]+q,buzz(.75,540+i*50),.3,(i-1)*.5)
add(S[6]+.1,pop(650),.35);add(S[6]+.5,thump(80,.2),.7);add(S[6]+.8,thump(120,.1),.5);w=noise(4.2,200,1500);k=np.arange(len(w))/SR;add(S[6]+.85,w*(.75+.25*np.sin(2*np.pi*20*k))*np.minimum(1,np.minimum(k/.5,(4.2-k)/.4)),.36,-.3);add(S[6]+2.1,bell(1568,.9),.18);add(S[6]+2.9,buzz(1.6,460,140,3.2),.28,.3)
for i in range(4):add(S[6]+3.4+i*.08,pop(700-i*70),.24)
add(S[7]+.05,pop(650),.35);add(S[7]+.5,pop(480),.38);add(S[7]+1.5,pop(820),.38);add(S[7]+1.55,bell(1568,.8),.16)
add(S[8]+.1,pop(700),.4)
for i,f in enumerate((1047,1319,1568,2093)):add(S[8]+.25+i*.08,bell(f,1.0),.15)
add(S[8]+.6,buzz(1.5,560),.2)
mix("../../out/voz_mosquito.wav","../../out/mix_mosquito.wav",[(0,.17),(S[1],.21),(S[3],.2),(S[4]+1,.16),(S[5],.22),(S[6]+.8,.17),(S[7],.23),(T-.5,.25),(T,0)],seed=64)
