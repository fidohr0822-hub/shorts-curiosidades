import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_bostezo.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def yawn(d=1.6,f=190,kit=1.0):
    """bostezo: aire que entra y luego 'aaah' que baja"""
    t=tt(d);u=t/d;a=.38
    inn=noise(d,500,3200)[:len(t)]*np.where(u<a,np.sin(np.pi*np.clip(u/a,0,1))**1.3,0)*.5
    v=np.clip((u-a)/(1-a),0,1);f0=f*kit*(1.25-.6*v+.12*np.sin(np.pi*v));ph=2*np.pi*np.cumsum(f0)/SR
    F1=(760-260*v)*kit**.4;F2=(1250-300*v)*kit**.4;x=0
    for k in range(1,18):
        fk=k*f0;x=x+np.sin(k*ph)/k**.6*(np.exp(-((fk-F1)/230)**2)+.4*np.exp(-((fk-F2)/280)**2)+.05)
    e=np.where(u>a,np.minimum(1,(u-a)/.08)*(1-v)**.8,0)
    return inn+(x*.5+noise(d,600,2500)[:len(t)]*.25)*e
for t in S[1:9]:add(t-.22,whoosh(),.45)
add(0,thump(45,.4),.7);add(0,yawn(1.75),.85);add(2.0,pop(600),.35)
add(S[1]+.02,pop(700),.4)
for i,(q,f) in enumerate(((.95,190),(1.35,250),(1.75,170),(2.15,270),(2.55,205))):add(S[1]+q,yawn(1.5,f),.42,(i%3-1)*.5);add(S[1]+q+.3,pop(480+i*90),.28)
add(S[1]+4.1,thump(60,.35),.9);add(S[1]+4.12,bell(1319,.9),.22)
t=tt(2.0);add(S[2]+.5,np.sin(2*np.pi*(180*t+130*t*t))*(t/2)**1.5*.35,.45)
for i in range(9):add(S[2]+.6+i*.21,thump(70+i*5,.12),.35+i*.05)
add(S[2]+2.2,thump(50,.4),1);add(S[2]+2.45,bell(1568,.6),.2);add(S[2]+2.5,yawn(1.15,200),.8)
add(S[3]+.1,pop(600),.35);add(S[3]+.95,thump(75,.25),1);add(S[3]+.95,pop(320),.45)
add(S[3]+1.75,pop(500),.35);add(S[3]+2.0,noise(1.6,2500,8000)*np.sin(np.pi*np.linspace(0,1,int(1.6*SR)))**.6,.2);add(S[3]+3.7,yawn(1.7,185),.7);add(S[3]+4.2,pop(760),.35)
add(S[4]+.1,pop(620),.35);add(S[4]+1.2,pop(480),.35);w=noise(2.7,200,1600);n=len(w);k=np.arange(n)/SR;add(S[4]+1.3,w*(.7+.3*np.sin(2*np.pi*22*k))*np.minimum(1,np.minimum(k/.4,(2.7-k)/.3)),.4,-.3);add(S[4]+1.45,bell(1568,1.0),.18)
add(S[4]+3.9,thump(45,.5),.7)
for i,f in enumerate((784,740,698,1047)):add(S[4]+4.0+i*.14,bell(f,.9),.16)
for i in range(6):add(S[5]+.1+i*.5,thump(48,.18),.7);add(S[5]+.26+i*.5,thump(42,.15),.45)
add(S[5]+.5,bell(1319,1.2),.16);add(S[5]+.4,yawn(1.3,430,1.25),.4);add(S[5]+2.0,yawn(1.25,460,1.25),.35)
add(S[6]+.1,yawn(1.5,185),.6,-.3);add(S[6]+.95,yawn(1.5,330,1.3),.6,.3);add(S[6]+1.0,pop(700),.35)
add(S[7]+.1,pop(600),.35)
for i in range(4):add(S[7]+1.3+i*.16,pop(500+i*120),.4,(i-1.5)*.4)
add(S[7]+1.75,yawn(1.35,190),.55)
add(S[8]+.05,pop(700),.35);add(S[8]+.15,pop(900),.45)
for i,f in enumerate((1047,1319,1568,2093)):add(S[8]+.3+i*.08,bell(f,1.0),.15)
mix("../../out/voz_bostezo.wav","../../out/mix_bostezo.wav",[(0,.17),(S[1],.21),(S[2]+.5,.2),(S[2]+2.2,.1),(S[3],.2),(S[4]+3.8,.2),(S[4]+4.1,.12),(S[5],.17),(S[6],.24),(T-.5,.25),(T,0)],seed=52)
