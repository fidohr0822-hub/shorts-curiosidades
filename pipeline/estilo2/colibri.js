// Escenas de "El colibrí se apaga cada noche"
const S=[0,3.4,6.01,9.28,13.01,17.11,20.08,25.0,28.02,31.91,34.37],TOTAL=35.1,TURN=29.82;
const G1=['#0d5c4a','#13806a','#0b4a52','#1a9b72'],G2=['#0b2a4a','#123c63','#0c2140','#1a4f74'];
const sky=(st)=>{c.fillStyle=grad(st);c.fillRect(0,0,W,H)};
const day=(t,px=0)=>{sky([[0,'#1fb5c9'],[.45,'#8fe3c0'],[.75,'#ffe9a8']]);glow(800,430,620,'#fff3b0',.8);hills(['#4cc19a','#259a7c','#11705f'],t,px);motes(t,30,'#fff7c0')};
const fol=(k,cols,t,z=1,amp=1)=>{const im=foliage(k,cols,k.length*17);c.drawImage(im,-120-10*Math.sin(t*.9)*amp-(z-1)*250,0);c.drawImage(im,0,0)};
const frameFol=(k,cols,t)=>c.drawImage(foliage(k,cols,k.length*17),-120+12*Math.sin(t*.9),10*Math.cos(t*.7));
function hud(x,y,n,lab,col,ph,sc=1){at(x,y,sc,0,()=>{rr(-250,-95,500,190,46,'rgba(8,10,32,.82)',col,7);heart(-172,4,.95*(1+.2*beat(ph)),col);txt(n,48,-16,88,'#fff',{st:1,max:300});txt(lab,48,58,36,col,{st:1})})}
const dots=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,'.');

function s1(t){ // rayos X: el corazón
 const u=t,z=1.5-.32*ss(0,.5,u)+.1*u/3.4;sky([[0,'#1a0f45'],[.55,'#4a1466'],[1,'#120a30']]);
 cam(z,570,880,()=>{glow(600,900,900,'#ff2d7a',.55);
  for(let i=0;i<6;i++){const p=((t*1.7+i/6)%1);c.strokeStyle='#ff5c93';al((1-p)*.5,()=>{c.lineWidth=10*(1-p)+2;c.beginPath();c.arc(640,885,120+p*640,0,TAU);c.stroke()})}
  frameFol('n1',['#2a1a66','#3b1f7a','#241556','#51268c'],t);
  bird(545,880+8*Math.sin(t*9),1.72,.04*Math.sin(t*3),{t,flap:'blur',xray:1,heart:beat(t*6.5),hs:1.0})},7*beat(t*6.5),t);
 motes(t,26,'#ff9ac0',60);ecg(0,1235,W,120,11,t*7,'#ff4f86',9);vign();
 const p=.82+.18*back(t/.22);txt('1.200',W/2,285,300,'#ffd93b',{sc:p*(1+.035*beat(t*6.5)),max:900});txt('LATIDOS POR MINUTO',W/2,475,96,'#fff',{sc:p})}

function person(t,b){ // tú, con el celular en la mano
 glow(540,1150,560,'#6ec8ff',.65);
 c.fillStyle='#18305e';c.beginPath();c.moveTo(130,1500);c.bezierCurveTo(140,1020,330,985,430,960);c.lineTo(650,960);c.bezierCurveTo(750,985,940,1020,950,1500);c.fill();
 c.fillStyle='#24468a';c.beginPath();c.moveTo(190,1500);c.bezierCurveTo(200,1070,350,1025,440,990);c.quadraticCurveTo(540,1070,640,990);c.bezierCurveTo(730,1025,880,1070,890,1500);c.fill();
 c.fillStyle='#c98a63';c.beginPath();c.roundRect(470,850,140,170,60);c.fill();
 c.fillStyle='#e8a878';c.beginPath();c.ellipse(540,760,150,178,0,0,TAU);c.fill();for(const k of[-1,1]){c.beginPath();c.ellipse(540+k*152,775,26,42,0,0,TAU);c.fill()}
 c.fillStyle='#2b1a2e';c.beginPath();c.moveTo(385,760);c.bezierCurveTo(350,520,470,520,560,535);c.bezierCurveTo(720,530,730,660,696,765);c.bezierCurveTo(680,690,640,660,560,672);c.bezierCurveTo(480,690,420,660,385,760);c.fill();
 const bl=(t%2.1)<.1?.1:1;for(const k of[-1,1]){c.fillStyle='#fff';c.beginPath();c.ellipse(540+k*62,790,30,24*bl,0,0,TAU);c.fill();c.fillStyle='#1b1430';c.beginPath();c.ellipse(540+k*58,798,13,15*bl,0,0,TAU);c.fill();c.strokeStyle='#2b1a2e';c.lineWidth=10;c.lineCap='round';c.beginPath();c.moveTo(540+k*36,745);c.lineTo(540+k*88,738);c.stroke()}
 c.strokeStyle='#8a4b3a';c.lineWidth=9;c.beginPath();c.arc(540,850,36,.35,Math.PI-.35);c.stroke();
 glow(540,1000,380,'#9fe0ff',.35);glow(655,1130,190+90*b,'#ff3b5c',.95);heart(655,1130,1.35*(1+.2*b),'#ff2447');
 at(330,1235,1,-.12,()=>{rr(-95,-150,190,310,30,'#0b1020','#5a6aa8',6);c.fillStyle='#7fd4ff';c.beginPath();c.arc(-55,-115,14,0,TAU);c.fill();c.fillStyle='#e8a878';for(let i=0;i<4;i++){c.beginPath();c.roundRect(58,-50+i*42,62,34,17);c.fill()}c.beginPath();c.roundRect(-128,-20,60,120,28);c.fill()})}
function s2(t){const u=t-S[1],ph=u*70/60*1.0+.02;sky([[0,'#0b1738'],[1,'#15305f']]);cam(1.12-.07*u/2.6,540,950,()=>{for(let i=0;i<30;i++)al(.5,()=>{c.fillStyle='#ffd98a';const x=rnd(i)*W,y=rnd(i+50)*900;c.beginPath();c.arc(x,y,3+rnd(i+9)*20,0,TAU);c.globalAlpha=.09;c.fill()});person(t,beat(ph))});
 ecg(0,1560,W,150,2.2,u*1.15,'#5ef0b0',10);vign();hud(540,300,'70','TÚ, POR MINUTO','#5ef0b0',ph,back(u/.3))}

function s3(t){const u=t-S[2];day(t);frameFol('d1',G1,t);
 cam(1+.05*u,540,980,()=>{const drop=t-S[2];const a=.27*back(ss(1.35,2.5,u)*1)*ss(1.35,1.7,u)+.02*Math.sin(u*5)*(1-ss(1.2,1.5,u))+.05*Math.sin(u*9)*Math.exp(-Math.max(0,u-1.9)*2)*ss(1.7,1.9,u);
 c.fillStyle='#5b3a1e';c.beginPath();c.moveTo(515,800);c.lineTo(565,800);c.lineTo(590,1330);c.lineTo(490,1330);c.fill();rr(370,1310,340,56,26,'#3f2714');
 const R=325,cx=540,cy=800;c.save();c.translate(cx,cy);c.rotate(a);rr(-345,-20,690,40,20,'#8a5a2c','#4a2d13',6);c.restore();
 const e=k=>[cx+k*R*Math.cos(a),cy+k*R*Math.sin(a)];
 for(const k of[-1,1]){const[x,y]=e(k);c.strokeStyle='#4a2d13';c.lineWidth=6;c.beginPath();c.moveTo(x-125,y+300);c.lineTo(x,y);c.lineTo(x+125,y+300);c.stroke();if(k>0){const dy=-650*(1-ss(.95,1.4,u));at(x,y+205+dy,1,(1-ss(.95,1.4,u))*2,()=>{c.fillStyle='#a86c00';c.beginPath();c.ellipse(8,8,112,112,0,0,TAU);c.fill();const g=c.createLinearGradient(-100,-100,100,100);g.addColorStop(0,'#fff0a0');g.addColorStop(.5,'#ffc62e');g.addColorStop(1,'#d98b00');c.fillStyle=g;c.beginPath();c.arc(0,0,110,0,TAU);c.fill();c.strokeStyle='#b87800';c.lineWidth=7;c.beginPath();c.arc(0,0,88,0,TAU);c.stroke();txt('5 g',0,2,84,'#8a5200',{st:.01})})}else bird(x-10,y+178,.62,.02*Math.sin(t*3),{t,flap:'fold',feet:1,eye:(t%1.9)<.1?0:1});
  c.fillStyle='#7a4c22';c.beginPath();c.moveTo(x-150,y+296);c.quadraticCurveTo(x,y+410,x+150,y+296);c.fill();rr(x-158,y+284,316,24,12,'#a5703a')}});
 vign(.4);al(ss(1.6,1.9,u),()=>txt('¡PESA MENOS!',540,330,140,'#ffd93b',{sc:back((u-1.6)/.3)}));if(u<1.5)txt('COLIBRÍ',540,330,170,'#fff',{sc:back(u/.3)})}

function s4(t){const u=t-S[3],slow=1-ss(1.35,1.75,u);sky([[0,'#ff7a3d'],[.5,'#ffb347'],[1,'#ff4f7b']]);
 c.save();c.translate(540,930);c.rotate(t*.12);for(let i=0;i<18;i++){c.rotate(TAU/18);c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.moveTo(0,0);c.lineTo(-130,-1500);c.lineTo(130,-1500);c.fill()}c.restore();
 c.fillStyle='#ffe27a';c.beginPath();c.arc(540,930,430,0,TAU);c.fill();c.fillStyle='#fff3b8';c.beginPath();c.arc(540,930,370,0,TAU);c.fill();
 cam(lerp(1.18,1,ss(1.2,1.8,u))+.04*u,540,930,()=>{if(!slow)for(let i=0;i<5;i++){const p=(t*2.4+i/5)%1;al((1-p)*.55,()=>{c.strokeStyle='#fff';c.lineWidth=8;c.beginPath();c.arc(500,880,220+p*420,Math.PI*1.02,Math.PI*1.55);c.stroke();c.beginPath();c.arc(500,880,220+p*420,-.5,.25);c.stroke()})}
 bird(510,940+(slow?22*Math.cos(u*TAU*.95):7*Math.sin(t*20)),1.5,.03*Math.sin(t*3),{t,flap:slow>.5?u*.95:'blur'})},slow?0:3,t);
 frameFol('o1',['#a3264f','#c43a55','#7d1c48','#d9583e'],t);vign(.35);
 if(slow>.5)txt('EN CÁMARA LENTA',540,320,96,'#fff',{sc:back(u/.25)});else{const n=Math.round(80*ss(1.5,2.3,u));txt(n,540,290,310,'#fff',{sc:1+.03*Math.sin(t*50)});txt('ALETEOS POR SEGUNDO',540,480,84,'#ffd93b')}}

function s5(t){const u=t-S[4];day(t,u*160);frameFol('d2',G1,t);
 const F=[[830,1010,1.15],[270,820,1.0],[840,700,1.05]],T=[.5,1.75,2.95];
 F.forEach(([x,y,s],i)=>{c.strokeStyle='#0d6b4f';c.lineWidth=20;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+(i==1?-120:120),y+400,x+(i==1?-60:60),1920);c.stroke();leaf(x+(i==1?-50:50),y+330,230,i==1?-.4:-2.7,'#17a072','#4fd6a0');flower(x,y,s*(1+.06*Math.max(0,Math.sin((u-T[i])*12))*Math.exp(-Math.max(0,u-T[i])*2)*(u>T[i])),(i-1)*.25+.05*Math.sin(t*2+i),['#ff3d81','#ff8a1f','#b14dff'][i])});
 const P=[[-260,1200,0],[500,1130,0],[590,945,1],[500,820,0],[1300,300,0]],K=[0,T[0],T[1],T[2],4.3];let i=0;while(i<3&&u>K[i+1]+.45)i++;const k0=i?K[i]+.45:K[i],k=ss(k0,K[i+1],u),a=P[i],b=P[i+1];const x=lerp(a[0],b[0],k),y=lerp(a[1],b[1],k)-150*Math.sin(k*Math.PI);
 const sip=(i<3&&u>K[i+1])?1:0,fl=k<.5?a[2]:b[2];bird(x,y+6*Math.sin(t*18),.92,(k>0&&k<1?.18:0)*(b[0]>a[0]?1:-1),{t,flap:'blur',flip:fl,tongue:sip*(.6+.4*Math.sin(t*40))});
 vign(.35);let e=.75;for(const q of T){}const dec=[[0,.7],[.5,.22],[.95,.95],[1.75,.2],[2.2,.95],[2.95,.18],[3.4,.95],[4.2,.6]];for(let j=0;j<7;j++)if(u>=dec[j][0])e=lerp(dec[j][1],dec[j+1][1],cl((u-dec[j][0])/(dec[j+1][0]-dec[j][0])));
 at(540,310,back(u/.3),0,()=>battery(e,t))}
function battery(e,t){const k=e>.55?'#3ee68a':e>.3?'#ffc62e':'#ff4060';rr(-330,-75,660,150,44,'rgba(8,10,32,.85)','#fff',9);rr(338,-32,28,64,10,'#fff');const w=620*e;if(w>30)rr(-310,-55,w,110,28,k);c.fillStyle='rgba(255,255,255,.3)';if(w>60)c.fillRect(-290,-42,w-40,20);txt('ENERGÍA',0,2,72,'#fff');if(e<.3&&Math.sin(t*22)>0){c.strokeStyle='#ff4060';c.lineWidth=14;c.beginPath();c.roundRect(-346,-91,692,182,54);c.stroke()}}

// escena continua: la rama. n = noche (0..1)
function branch(t,n,px=0){const m=(a,b)=>mix(a,b,n),q=(a,d,b)=>n<.5?mix(a,d,n*2):mix(d,b,n*2-1);sky([[0,q('#ff8a5c','#5a2a86','#060a26')],[.4,q('#ffb978','#d9487e','#101c4d')],[.75,q('#ffe0a0','#ff9a62','#234a80')]]);
 al(n,()=>{for(let i=0;i<110;i++){c.globalAlpha=n*(.4+.6*Math.abs(Math.sin(t*1.3+i)));c.fillStyle='#fff';c.beginPath();c.arc(rnd(i)*W,rnd(i+200)*1050,1.5+rnd(i+3)*3.2,0,TAU);c.fill()}});
 const my=lerp(1250,560,n);al(ss(.15,.7,n),()=>{glow(800,my,430,'#bcd4ff',.6);c.fillStyle='#f3f6ff';c.beginPath();c.arc(800,my,125,0,TAU);c.fill();c.fillStyle='#d5def5';for(const[a,b,r]of[[-40,-20,26],[35,40,34],[20,-55,16],[-50,50,15]]){c.beginPath();c.arc(800+a,my+b,r,0,TAU);c.fill()}});
 const sy=lerp(700,1500,n);al(1-n,()=>{glow(260,sy,650,'#fff0a0',.95);c.fillStyle='#fff6c8';c.beginPath();c.arc(260,sy,120,0,TAU);c.fill()});
 hills([m('#d9705a','#16305f'),m('#a8465a','#0f2148'),m('#6b2c52','#0a1533')],t,px);
 c.strokeStyle=m('#5a3022','#1c1a3a');c.lineCap='round';c.lineWidth=52;c.beginPath();c.moveTo(-60,1300);c.bezierCurveTo(300,1215,700,1240,1140,1160);c.stroke();c.lineWidth=12;c.strokeStyle=m('#8a5236','#37407a');c.beginPath();c.moveTo(-60,1284);c.bezierCurveTo(300,1199,700,1224,1140,1144);c.stroke();
 for(const[x,y,a,L]of[[130,1270,2.3,190],[190,1255,-1.9,170],[900,1210,-.9,200],[960,1200,1.2,210],[780,1225,1.7,160]])leaf(x,y,L,a+.05*Math.sin(t*1.4+x),m('#2f8a5a','#164a6a'),m('#7fd08a','#3f86a8'))}
const BX=500,BY=1030;
function s6(t){const u=t-S[5],n=ss(.3,2.6,u);cam(1.02+.05*u,540,980,()=>{branch(t,n);const k=ss(0,.65,u);bird(lerp(-250,BX,k),lerp(600,BY,k),1.12,.15*(1-k),{t,flap:u<.72?'blur':'fold',feet:u>.6,eye:(u>1.5&&u<1.6)?0:1})});
 frameFol('n2',G2,t);vign(.5);at(540,310,1,0,()=>battery(lerp(.6,.12,ss(.2,2.4,u)),t));
 if(u>.75)for(let i=0;i<3;i++)al(ss(.8+i*.3,1+i*.3,u),()=>txt('?',760+i*85,850-i*105,150+i*45,'#ffd93b',{rot:.15*Math.sin(t*3+i),sc:back((u-.8-i*.3)/.3)}))}
const bpm=t=>{const u=t-S[6];if(t<S[7])return lerp(500,50,ss(.7,4.0,u));if(t<S[8])return lerp(50,1200,Math.pow(ss(.6,2.8,t-S[7]),2));return 50};
// fase del latido integrada una sola vez (más lenta que la real cuando es muy rápida, para que se vea)
const PH=[0];for(let i=1;i<=TOTAL*60;i++)PH.push(PH[i-1]+Math.min(bpm(i/60),390)/60/60);const phase=t=>PH[Math.min(PH.length-1,Math.round(t*60))];
function s7(t){const u=t-S[6],k=ss(.1,2.6,u),b=beat(phase(t));const z=lerp(1.17,1.42,ss(.2,4.5,u));
 cam(z,lerp(540,570,k),lerp(980,960,k),()=>{branch(t,1);const br=Math.sin(u*1.6);bird(BX,BY+14*k+3*br*k,1.12,.16*k,{t,flap:'fold',feet:1,fluff:k*(1+.1*br),eye:1-ss(.05,.6,u),cold:k,heart:b,hs:.6,hglow:1-.75*k});
 for(let i=0;i<4;i++){const p=((u*.32+i/4)%1);al(k*Math.sin(p*Math.PI),()=>txt('Z',700+p*150,850-p*280,60+p*80,'#bfe0ff',{rot:.2*Math.sin(t+i)}))}});
 c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(120,165,255,${.42*k})`;c.fillRect(0,0,W,H);c.restore();
 for(let i=0;i<40;i++){const y=(rnd(i)*H+t*(50+rnd(i+5)*60))%H;al(k*.7,()=>{c.fillStyle='#e6f4ff';c.beginPath();c.arc((rnd(i+70)*W+30*Math.sin(t+i))%W,y,2+rnd(i+8)*4,0,TAU);c.fill()})}
 vign(.65);ecg(0,1580,W,150,lerp(7,1.6,ss(.7,3.8,u)),phase(t),'#6fb6ff',10);hud(540,300,dots(bpm(t)),'LATIDOS POR MINUTO','#7cc0ff',phase(t));
 al(ss(1.15,1.4,u),()=>{const x=130,y0=600,y1=1010,q=ss(1.2,3.2,u);rr(x-32,y0-30,64,y1-y0+60,32,'rgba(8,10,32,.8)','#fff',7);const g=mix('#ff4060','#6fc4ff',q),yy=lerp(y0+20,y1-60,q);rr(x-13,yy,26,y1-yy+15,13,g);c.fillStyle=g;c.beginPath();c.arc(x,y1+30,48,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=7;c.stroke()})}
function s8(t){const u=t-S[7],n=1-ss(0,2.4,u),w=ss(.5,2.6,u),sh=ss(.7,1.0,u)*(1-ss(2.5,2.9,u));
 cam(lerp(1.42,1.3,w),570,960,()=>{branch(t,n);for(let i=0;i<3&&sh>0;i++)for(const k of[-1,1])al(sh*.8,()=>{c.strokeStyle='#fff';c.lineWidth=8;c.lineCap='round';c.beginPath();const x=BX+30+k*(215+i*34),h=40+18*i;c.moveTo(x,BY-h);c.quadraticCurveTo(x+k*22+6*Math.sin(t*60),BY,x,BY+h);c.stroke()});
 bird(BX+9*sh*Math.sin(t*83),BY+14*(1-w)+5*sh*Math.sin(t*71),1.12,.16*(1-w)+.03*sh*Math.sin(t*66),{t,flap:'fold',feet:1,fluff:1-w,eye:ss(2.0,2.4,u),cold:1-w,heart:beat(phase(t)),hs:.6,hglow:.25+.75*w})});
 c.save();c.globalCompositeOperation='multiply';c.fillStyle=`rgba(120,165,255,${.42*(1-ss(0,1.8,u))})`;c.fillRect(0,0,W,H);c.restore();
 vign(.5);const k=mix('#7cc0ff','#ff4f86',w);ecg(0,1580,W,150,lerp(1.6,11,w),phase(t),k,10);hud(540,300,dots(bpm(t)),'LATIDOS POR MINUTO',k,phase(t),1+.05*w*beat(phase(t)))}
function s9(t){const u=t-S[8];if(t<TURN){cam(1.35+.06*u,570,960,()=>{branch(t,1);bird(BX,BY+14,1.12,.16,{t,flap:'fold',feet:1,fluff:1,eye:0,cold:1,heart:beat(u*50/60),hs:.6,hglow:.2})});
  c.save();c.globalCompositeOperation='saturation';c.fillStyle='rgba(110,110,125,.88)';c.fillRect(0,0,W,H);c.restore();vign(.8);txt('¿MUERTO?',540,330,200,'#cfd6ee',{sc:back(u/.3),rot:-.04});return}
 const v=t-TURN;sky([[0,'#17b8d4'],[.5,'#ffd25e'],[1,'#ff6a5e']]);c.save();c.translate(540,900);c.rotate(t*.35);for(let i=0;i<16;i++){c.rotate(TAU/16);c.fillStyle='rgba(255,255,255,.2)';c.beginPath();c.moveTo(0,0);c.lineTo(-150,-1600);c.lineTo(150,-1600);c.fill()}c.restore();glow(540,900,800,'#fff6c0',.9);frameFol('d3',G1,t);
 for(let i=0;i<34;i++){const a=rnd(i)*TAU,d=(180+rnd(i+4)*900)*(1-Math.exp(-v*2.6)),x=540+Math.cos(a)*d,y=900+Math.sin(a)*d+v*v*60;at(x,y,.8+rnd(i+2),a+t*3,()=>{c.fillStyle=['#ff3d81','#ff8a1f','#b14dff','#fff'][i%4];c.beginPath();c.ellipse(0,0,30,15,0,0,TAU);c.fill()})}
 const s=lerp(.5,1.62,back(v/.5));bird(520,950+16*Math.sin(t*5),s,-.12+.05*Math.sin(t*4),{t,flap:'blur'});
 al(Math.exp(-v*7),()=>{c.fillStyle='#fff';c.fillRect(0,0,W,H)});vign(.3);txt('¡VIVO OTRA VEZ!',540,330,165,'#ffd93b',{sc:back((v-.1)/.35)})}
function s10(t){const u=t-S[9];day(t,u*60);frameFol('d4',G1,t);flower(190,1180,.95,-.2);flower(900,1230,1.05,.3,'#ff8a1f');
 const a=u*1.9-2.4,x=540+330*Math.cos(a),y=800+190*Math.sin(a),front=Math.sin(a)>0;const B=()=>bird(x,y,.62,.05,{t,flap:'blur',flip:Math.sin(a)>0});if(!front)B();
 c.drawImage(MI[(t*10)%30<1.3?1:0],540-250,800-250+10*Math.sin(t*5),500,500);if(front)B();
 vign(.35);txt('@DatoCuriosoAlDia',540,330,120,'#ffd93b',{sc:back(u/.3)});const p=back((u-.15)/.3)*(1+.04*Math.sin(t*7));at(540,1180,p,0,()=>{rr(-270,-78,540,156,78,'#ff2447','#fff',9);txt('SÍGUEME',0,2,104,'#fff',{st:1})})}
const SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10];let MI=[];
async function init(data){await document.fonts.load('80px Anton');buildCaps(data);for(const n of[0,1]){const i=new Image();i.src='michi'+n+'.png';await i.decode();MI.push(i)}}
function draw(t){c=g0;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';let i=9;while(i&&t<S[i])i--;SC[i](t);if(i<9)caps(t);for(const j of[1,2,3,4,5,8,9])wipe(t,S[j]);if(t>TOTAL-.25){c.fillStyle=`rgba(0,0,0,${(t-TOTAL+.25)/.25})`;c.fillRect(0,0,W,H)}}
