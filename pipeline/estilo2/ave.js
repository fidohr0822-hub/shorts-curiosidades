// Colibrí propio, dibujado por código. Mira a la derecha. o:{flap:'blur'|0..1|'fold',eye:0..1,fluff,heart:latido,xray,cold,t}
function plume(L,w,a,k1,k2,alpha=1){c.save();c.rotate(a);c.globalAlpha*=alpha;c.beginPath();c.moveTo(0,-w*.3);c.bezierCurveTo(L*.35,-w,L*.85,-w*.8,L,0);c.bezierCurveTo(L*.8,w*.75,L*.3,w*.7,0,w*.3);const g=c.createLinearGradient(0,0,L,0);g.addColorStop(0,k1);g.addColorStop(1,k2);c.fillStyle=g;c.fill();c.strokeStyle='rgba(255,255,255,.22)';c.lineWidth=1.6;c.beginPath();c.moveTo(4,0);c.lineTo(L*.92,0);c.stroke();c.restore()}
function wing(a,o,al_=1,sq=1){c.save();c.rotate(a);c.scale(1,sq);c.globalAlpha*=al_;for(let i=8;i>=0;i--)plume(300-i*21,27,i*.115-.2,o.cold?'#40618a':'#1b8f7c',i<4?'#3a3f78':'#2b5f8f');for(let i=5;i>=0;i--)plume(120-i*9,20,i*.17-.18,'#1fd19a','#13897f');c.restore()}
const BODY=()=>{c.beginPath();c.moveTo(60,-190);c.bezierCurveTo(125,-208,170,-165,160,-115);c.bezierCurveTo(152,-70,142,-15,108,50);c.bezierCurveTo(72,120,0,170,-72,192);c.bezierCurveTo(-98,172,-92,130,-72,80);c.bezierCurveTo(-48,10,-14,-40,6,-100);c.bezierCurveTo(12,-150,28,-180,60,-190)};
function wings(o,near){if(o.flap==='fold'){if(near)at(2,-52,1,0,()=>{for(let i=6;i>=0;i--)plume(275-i*22,30,2.02+i*.035,'#158a78','#2c3f78');for(let i=5;i>=0;i--)plume(125-i*8,25,1.85+i*.09,'#22d6a0','#138a80')});return}
 at(near?8:34,near?-48:-62,near?1:.92,0,()=>{const lo=near?-2.75:-1.05,hi=near?-1.1:-.05;if(o.flap==='blur'){const n=9;for(let i=0;i<n;i++)wing(lerp(lo,hi,i/(n-1))+.02*Math.sin((o.t||0)*60+i),o,.105,.95);const p=.5+.5*Math.sin((o.t||0)*47);wing(lerp(lo,hi,p),o,.5)}else{const p=.5-.5*Math.cos(o.flap*TAU);for(let i=3;i>=1;i--){const q=.5-.5*Math.cos((o.flap-i*.03)*TAU);wing(lerp(lo,hi,q),o,.13)}wing(lerp(lo,hi,p),o,near?1:.85,lerp(1,.75,Math.sin(p*Math.PI)))}})}
function bird(x,y,s,rot,o={}){at(x,y,1,rot,()=>{c.scale(s*(o.flip?-1:1),s);const f=o.fluff||0,k=o.cold||0;
 wings(o,false);
 for(let i=0;i<5;i++)at(-62,165,1,0,()=>plume(165-Math.abs(i-2)*10,20,2.0+(i-2)*(o.flap==='fold'?.05:.13),'#127a6e','#312f6b'));
 // pico
 c.beginPath();c.moveTo(148,-150);c.quadraticCurveTo(240,-172,345,-168);c.quadraticCurveTo(240,-158,152,-128);c.closePath();c.fillStyle='#1c1b2b';c.fill();c.strokeStyle='#6c6a88';c.lineWidth=2;c.beginPath();c.moveTo(155,-143);c.quadraticCurveTo(240,-164,335,-167);c.stroke();
 if(o.tongue){c.strokeStyle='#ff9ab5';c.lineWidth=4;c.beginPath();c.moveTo(340,-168);c.lineTo(340+70*o.tongue,-166);c.stroke()}
 c.save();c.translate(20,20);c.scale(1+f*.17,1+f*.05);c.translate(-20,-20);
 BODY();const g=c.createLinearGradient(-60,-160,150,120);g.addColorStop(0,'#0fae86');g.addColorStop(.35,'#23e09c');g.addColorStop(.6,'#0f9c8c');g.addColorStop(1,'#0b5f78');c.fillStyle=g;c.fill();
 c.save();BODY();c.clip();
 // vientre
 c.beginPath();c.moveTo(175,-70);c.bezierCurveTo(95,-20,50,60,-60,185);c.lineTo(80,230);c.lineTo(220,40);c.closePath();const b=c.createLinearGradient(40,0,150,80);b.addColorStop(0,'#d9efe0');b.addColorStop(1,'#fffaf0');c.fillStyle=b;c.fill();
 // garganta iridiscente
 c.beginPath();c.moveTo(178,-128);c.bezierCurveTo(130,-118,85,-112,66,-72);c.bezierCurveTo(70,-30,110,-12,160,-10);c.closePath();const q=.5+.5*Math.sin((o.t||0)*2.2);const m=c.createLinearGradient(70,-120,160,-10);m.addColorStop(0,'#8a1c9e');m.addColorStop(cl(.25+q*.4),'#ff4fa3');m.addColorStop(1,'#ff2d55');c.fillStyle=m;c.fill();
 // escamas
 c.lineWidth=2;for(let r=0;r<24;r++)for(let i=0;i<17;i++){const X=-95+i*17+(r%2)*8.5,Y=-185+r*16;c.strokeStyle=(X>60&&Y>-120&&Y<-10)?'rgba(255,220,240,.35)':`rgba(210,255,235,${.12+.16*Math.max(0,Math.sin(r*.5+i*.4+(o.t||0)*2))})`;c.beginPath();c.arc(X,Y,8,.2,Math.PI-.2);c.stroke()}
 // sombra del lomo
 c.fillStyle='rgba(5,30,60,.28)';c.beginPath();c.moveTo(-110,200);c.bezierCurveTo(-70,60,-30,0,20,-120);c.lineTo(-120,-60);c.fill();
 if(o.xray){c.fillStyle=`rgba(12,10,40,${.55*o.xray})`;c.fillRect(-200,-250,500,520)}
 c.restore();
 // ojo
 const e=o.eye===undefined?1:o.eye;c.fillStyle='#eafff5';c.beginPath();c.ellipse(86,-146,8,5,-.4,0,TAU);c.fill();
 if(e>.08){c.save();c.beginPath();c.ellipse(112,-142,19,19*e,0,0,TAU);c.fillStyle='#0a0a14';c.fill();c.clip();c.fillStyle='#fff';c.beginPath();c.arc(118,-149,6.5,0,TAU);c.fill();c.fillStyle='rgba(140,190,255,.8)';c.beginPath();c.arc(105,-134,3.5,0,TAU);c.fill();c.restore()}
 else{c.strokeStyle='#07302f';c.lineWidth=6;c.lineCap='round';c.beginPath();c.arc(112,-150,17,.35,Math.PI-.35);c.stroke()}
 if(o.heart!==undefined){const a=o.hglow===undefined?1:o.hglow;glow(72,-2,150+60*o.heart,'#ff2d55',.85*a);heart(72,2,(o.hs||.72)*(1+.2*o.heart),mix('#5a7bb0','#ff2447',a))}
 c.restore();
 wings(o,true);
 if(o.feet){c.strokeStyle='#2a2438';c.lineWidth=8;c.lineCap='round';for(const k of[18,48]){c.beginPath();c.moveTo(k,120);c.lineTo(k+6,160);c.stroke()}}
})}
