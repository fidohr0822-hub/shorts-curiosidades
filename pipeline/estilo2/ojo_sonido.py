import json,numpy as np
from sfx import *;import sfx
D=json.load(open("../../out/words_ojo.json"))["durs"];S=[0]+list(np.cumsum(D));T=S[-1]+.6;sfx.start(T)
for i in(1,5,6,7,8):add(S[i]-.22,whoosh(),.5)
def slide(a,b,d):
    t=tt(d);return np.sin(2*np.pi*(a*t+(b-a)*t*t/(2*d)))*np.sin(np.pi*t/d)*.5
add(0,thump(45,.5),1);add(.05,slide(700,180,.6),.5);add(2.55,whoosh(.35),.5);add(2.75,thump(60,.3),.9);add(2.8,bell(1175,.8),.2)
add(S[1]+.15,pop(500),.35);add(S[1]+.4,thump(95,.15),.8);add(S[1]+1.5,whoosh(.35),.4);add(S[1]+1.65,pop(800),.4);add(S[1]+3.0,bell(1319,.6),.15)
add(S[2]+.05,pop(400),.35);add(S[2]+1.95,bell(1319,.6),.15);add(S[3]+.05,pop(700),.35)
# reloj suave durante la prueba
a=S[3]+.3;k=0
while a<S[5]-.4:add(a,pop(900 if k%2 else 760),.13);a+=.5;k+=1
add(S[3]+.3,slide(260,520,3.2),.16);add(S[4]+.05,pop(700),.3);add(S[4]+3.0,slide(1200,300,.7),.4);add(S[4]+3.6,bell(1568,1.0),.2)
add(S[5]+.1,thump(55,.35),.8)
for i in range(14):add(S[5]+1.1+i*.15,pop(1000+(i%3)*160),.12)
add(S[5]+3.3,bell(1760,.9),.22);add(S[5]+3.35,thump(60,.3),.8)
for i in range(9):add(S[6]+.4+i*.23,noise(.16,900,4500)*np.sin(np.pi*np.linspace(0,1,int(.16*SR))),.4,(i%2)*.6-.3)
for i,f in enumerate((1047,1319,1568,2093)):add(S[6]+2.6+i*.07,bell(f,1.0),.17)
for i in range(9):add(S[7]+.05+i*.22,pop(380+(i*97)%300),.25)
add(S[7]+.85,bell(1319,.8),.2)
add(S[8]+.05,pop(700),.4);add(S[8]+.45,pop(900),.35);add(S[8]+1.5,pop(700),.45)
mix("../../out/voz_ojo.wav","../../out/mix_ojo.wav",[(0,.22),(S[2],.18),(S[3],.12),(S[5]-.3,.12),(S[5]+.2,.22),(S[7],.24),(T-.5,.26),(T,0)],seed=31)
