import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_gps.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
def beep(f,d=.09):
    t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.005,(d-t)/.02))
def zap(d=.9,a=500,b=1900):
    t=tt(d);return np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d)))*np.sin(np.pi*t/d)**1.2*.5+noise(d,1500,6000)[:len(t)]*np.sin(np.pi*t/d)*.12
tick=lambda:noise(.02,2500,8000)
def bells(t0,F=(1047,1319,1568,2093),g=.16):
    for i,f in enumerate(F):add(t0+i*.07,bell(f,1.0),g)
for t in S[1:9]:add(t-.22,whoosh(),.45)
add(0,thump(45,.45),.9);add(.18,bell(1047,1.0),.22);add(1.35,zap(.6,900,200),.4);add(1.4,thump(50,.4),.9)
for i in range(4):add(2.1+i*.1,pop(520-i*50),.28,(i%2-.5)*.8)
add(S[1]+.3,pop(650),.35);add(S[1]+.2,zap(1.8,300,700),.2);add(S[1]+2.35,pop(500),.35);add(S[1]+2.75,bell(1568,1.0),.2)
for i in range(9):add(S[1]+2.4+i*.23,tick(),.6)
add(S[2]+.7,pop(700),.3)
for i in range(10):add(S[2]+.3+i*.2,beep(1568 if i%2 else 1175,.07),.13,.4)
add(S[2]+.78,pop(560),.35);add(S[2]+1.68,pop(680),.35);add(S[2]+3.0,bell(1319,.9),.2)
for i in range(6):add(S[2]+2.7+i*.28,beep(880,.06),.1,(i%3-1)*.6)
for k in(0,.95):add(S[3]+k,zap(.9,500,1700),.24)
for i in range(9):add(S[3]+.05+i*.2,tick(),.6)
add(S[3]+1.0,pop(620),.35)
for i in range(4):add(S[3]+1.95+i*.28,pop(480+i*130),.42,(i%2-.5)*.9);add(S[3]+1.95+i*.28,zap(.4,400+i*100,900+i*150),.15)
add(S[3]+3.17,thump(55,.35),1);bells(S[3]+3.2)
add(S[4]+.38,thump(45,.45),1.1);add(S[4]+.4,zap(.6,700,180),.35);add(S[4]+1.35,pop(600),.35);add(S[4]+1.55,pop(480),.3)
x=S[4]+.1
while x<S[5]-.35:add(x,tick(),.65,.3);x+=.4 if x<S[4]+1.6 else .13
for i in range(19):add(S[5]+.2+i*.05,beep(900+i*40,.04),.12)
add(S[5]+1.2,thump(60,.3),.9);add(S[5]+1.25,bell(1319,.8),.2);bells(S[5]+3.0,(784,988,1175,1568),.16)
add(S[6]+.05,pop(420),.35);add(S[6]+1.3,pop(600),.35);add(S[6]+1.5,zap(1.3,800,250),.35);add(S[6]+1.7,pop(520),.3)
add(S[6]+2.52,thump(45,.5),1.1);add(S[6]+3.5,pop(380),.45)
add(S[7]+.3,pop(700),.35);bells(S[7]+1.7)
add(S[8]+.1,pop(700),.4);add(S[8]+.2,bell(1568,1.0),.15)
for i in range(7):add(S[8]+.5+i*.09,beep((1047,1319,1568,2093)[i%4],.07),.1)
mix("../../out/voz_gps.wav","../../out/mix_gps.wav",[(0,.22),(1.3,.12),(S[1],.21),(S[4]+.3,.12),(S[5],.19),(S[6]+1,.15),(S[7],.24),(T-.5,.26),(T,0)],seed=77)
