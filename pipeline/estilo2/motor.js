// Motor "estilo 2": dibujo vectorial cuadro a cuadro en canvas. Todo depende solo de t (determinista).
const W=1080,H=1920,TAU=Math.PI*2;
const cv=document.getElementById('c'),g0=cv.getContext('2d');let c=g0;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const back=x=>{x=cl(x);const s=1.9;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const rnd=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const mix=(a,b,k)=>{const p=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));a=p(a);b=p(b);return '#'+a.map((v,i)=>Math.round(lerp(v,b[i],cl(k))).toString(16).padStart(2,'0')).join('')};
const at=(x,y,s,r,f)=>{c.save();c.translate(x,y);c.rotate(r||0);c.scale(s,s);f();c.restore()};
const al=(a,f)=>{if(a<=0)return;c.save();c.globalAlpha*=cl(a);f();c.restore()};
function off(w,h,f){const o=document.createElement('canvas');o.width=w;o.height=h;const p=c;c=o.getContext('2d');f();c=p;return o}
const memo={};const once=(k,f)=>memo[k]||(memo[k]=f());
function grad(stops,y0=0,y1=H){const g=c.createLinearGradient(0,y0,0,y1);stops.forEach(([p,k])=>g.addColorStop(p,k));return g}
function glow(x,y,r,col,a=1){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');c.save();c.globalAlpha*=a;c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function txt(s,x,y,size,fill='#fff',o={}){c.save();c.translate(x,y);c.rotate(o.rot||0);c.scale(o.sc||1,o.sc||1);c.textAlign=o.al||'center';c.textBaseline='middle';
 let z=size;c.font=z+'px Anton';while(c.measureText(s).width>(o.max||980)){z-=3;c.font=z+'px Anton'}
 c.lineJoin='round';if(o.st!==0){c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=18;c.shadowOffsetY=8;c.strokeStyle='#0b1020';c.lineWidth=o.st||z*.17;c.strokeText(s,0,0);c.shadowColor='transparent'}
 c.fillStyle=fill;c.fillText(s,0,0);c.restore()}
function rr(x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.stroke()}}
function leaf(x,y,L,a,col,col2,w=.32){at(x,y,1,a,()=>{c.beginPath();c.moveTo(0,0);c.bezierCurveTo(L*.25,-L*w,L*.7,-L*w*.9,L,0);c.bezierCurveTo(L*.7,L*w*.9,L*.25,L*w,0,0);const g=c.createLinearGradient(0,-L*w,0,L*w);g.addColorStop(0,col2);g.addColorStop(.5,col);g.addColorStop(.51,mix(col,'#000000',.18));g.addColorStop(1,mix(col,'#000000',.35));c.fillStyle=g;c.fill();c.strokeStyle=col2;c.globalAlpha*=.6;c.lineWidth=L*.012;c.beginPath();c.moveTo(0,0);c.lineTo(L*.95,0);for(let i=1;i<7;i++){const p=L*i/7.5;c.moveTo(p,0);c.lineTo(p+L*.12,-L*w*.55*Math.sin(i/7*3));c.moveTo(p,0);c.lineTo(p+L*.12,L*w*.55*Math.sin(i/7*3))}c.stroke()})}
function flower(x,y,s,rot,col='#ff3d81'){at(x,y,s,rot,()=>{const d=mix(col,'#4a0030',.45),li=mix(col,'#ffffff',.35);
 for(let i=0;i<5;i++)at(0,0,1,i*TAU/5,()=>{c.beginPath();c.moveTo(0,0);c.bezierCurveTo(-85,-40,-95,-150,-30,-165);c.bezierCurveTo(-10,-172,10,-150,25,-168);c.bezierCurveTo(95,-150,85,-40,0,0);const g=c.createRadialGradient(0,0,8,0,0,170);g.addColorStop(0,d);g.addColorStop(.45,col);g.addColorStop(1,li);c.fillStyle=g;c.fill();c.strokeStyle=d;c.globalAlpha=.35;c.lineWidth=3;for(const k of[-34,-14,10,32]){c.beginPath();c.moveTo(0,-20);c.quadraticCurveTo(k*.7,-80,k,-138);c.stroke()}});
 c.strokeStyle='#ffe58a';c.lineWidth=11;c.lineCap='round';c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(-30,-40,-78,-52);c.stroke();c.fillStyle='#ffc21f';for(let i=0;i<9;i++){c.beginPath();c.arc(-40-i*5,-40-i*2+(i%2?10:-10),6,0,TAU);c.fill()}})}
function heart(x,y,s,col,o={}){at(x,y,s,o.rot||0,()=>{c.beginPath();c.moveTo(0,38);c.bezierCurveTo(-70,-8,-52,-62,-22,-60);c.bezierCurveTo(-8,-60,0,-48,0,-38);c.bezierCurveTo(0,-48,8,-60,22,-60);c.bezierCurveTo(52,-62,70,-8,0,38);const g=c.createRadialGradient(-16,-34,4,0,-10,70);g.addColorStop(0,mix(col,'#ffffff',.6));g.addColorStop(.35,col);g.addColorStop(1,mix(col,'#30000c',.45));c.fillStyle=g;c.fill();if(o.line){c.strokeStyle='#0b1020';c.lineWidth=o.line;c.stroke()}})}
const beat=ph=>{ph-=Math.floor(ph);return Math.exp(-ph*9)+.55*Math.exp(-Math.pow((ph-.26)/.07,2))};
function ecg(x,y,w,h,n,ph,col,lw=9){const f=u=>{u-=Math.floor(u);const b=(m,s,a)=>a*Math.exp(-Math.pow((u-m)/s,2));return b(.2,.04,.12)+b(.36,.018,-.18)+b(.42,.022,1)+b(.48,.02,-.35)+b(.68,.06,.22)};
 c.save();c.lineJoin='round';c.beginPath();for(let i=0;i<=w;i+=2){const v=f(i/w*n-ph),e=ss(0,.08,i/w)*ss(1,.94,i/w);c[i?'lineTo':'moveTo'](x+i,y-v*h*e)}c.strokeStyle=col+'44';c.lineWidth=lw*3;c.stroke();c.strokeStyle=col;c.lineWidth=lw;c.stroke();c.restore()}
// ---- fondos ----
function foliage(key,cols,seed){return once('fol'+key,()=>off(W+240,H,()=>{for(let k=0;k<2;k++)for(let i=0;i<13;i++){const L=rnd(seed+i+k*50)*230+260,y=H*.42+i*95+rnd(seed+i*3)*60,s=k?1:-1,x=k?W+260:-20;leaf(x,y,L,(k?Math.PI:0)+s*(.55-rnd(seed+i*7)*1.0)*-1,cols[i%cols.length],mix(cols[i%cols.length],'#ffffff',.25),.26)}}))}
function hills(cols,t,px=0){cols.forEach((k,j)=>{c.fillStyle=k;c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=20){const u=(x+px*(j+1)*.4)/W;c.lineTo(x,1050+j*150+70*Math.sin(u*5+j*2.1)+26*Math.sin(u*17+j*5)+(j==0?18*Math.abs(Math.sin(u*46)):0))}c.lineTo(W,H);c.fill()})}
function motes(t,n,col,sp=30){c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const x=(rnd(i)*W+40*Math.sin(t*.7+i))%W,y=H-((rnd(i+99)*H+t*sp*(.5+rnd(i+7)))%H),r=2+rnd(i+31)*6;c.globalAlpha=.25+.4*(.5+.5*Math.sin(t*2+i));c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}c.restore()}
function vign(a=.55){c.drawImage(once('vig'+a,()=>off(W,H,()=>{const g=c.createRadialGradient(W/2,H*.45,500,W/2,H*.5,1250);g.addColorStop(0,'rgba(4,6,20,0)');g.addColorStop(1,`rgba(4,6,20,${a})`);c.fillStyle=g;c.fillRect(0,0,W,H)})),0,0)}
function cam(z,x,y,f,sh=0,t=0){c.save();c.translate(W/2+sh*Math.sin(t*91),H/2+sh*Math.cos(t*77));c.scale(z,z);c.translate(-x,-y);f();c.restore()}
// ---- barrido de plumas que tapa cada corte ----
function wipe(t,T,cols=['#ff3d81','#ffd23c','#12b886']){const u=(t-T+.2)/.44;if(u<=0||u>=1)return;cols.forEach((k,i)=>{const p=u*1.5-i*.13;const x=lerp(-1500,2500,cl(p));c.save();c.translate(x,H/2);c.rotate(.18);c.fillStyle=k;c.beginPath();c.moveTo(-760+i*60,-1500);c.quadraticCurveTo(-200,0,-760+i*60,1500);c.lineTo(500-i*60,1500);c.quadraticCurveTo(1050-i*60,0,500-i*60,-1500);c.fill();c.restore()})}
// ---- subtítulos palabra por palabra ----
const NUM={'mil doscientas':'1.200','setenta.':'70','ochenta':'80','cincuenta':'50'};
let CAPS=[];
function buildCaps(data){let T=0;data.words.forEach((L,li)=>{let ws=[];for(let i=0;i<L.length;i++){let[w,s]=L[i];if(w=='mil'&&L[i+1]&&L[i+1][0]=='doscientas'){w='mil doscientas';i++}ws.push([NUM[w]||w.toUpperCase(),s,!!NUM[w]])}
 const end=T+data.durs[li]-.25;let g=[],G=[];ws.forEach((w,i)=>{const n=g.map(q=>q[0]).join(' ').length;if(g.length&&(n+w[0].length>15||g.length>=3||/[.,?]$/.test(g[g.length-1][0]))){G.push(g);g=[]}g.push(w)});G.push(g);G.forEach((g,i)=>CAPS.push({a:g[0][1],b:i<G.length-1?G[i+1][0][1]:end,w:g}));T+=data.durs[li]})}
function caps(t,y=1395){const k=CAPS.find(k=>t>=k.a&&t<k.b);if(!k)return;c.save();let z=112;c.font=z+'px Anton';const words=k.w.map(w=>w[0].replace(/[.,]$/,''));const sp=()=>c.measureText(' ').width*1.25;const tot=()=>words.reduce((a,w)=>a+c.measureText(w).width,0)+sp()*(words.length-1);while(tot()>900){z-=3;c.font=z+'px Anton'}
 const widths=words.map(w=>c.measureText(w).width),S=sp();let x=W/2-tot()/2;const p=back((t-k.a)/.16);
 words.forEach((w,i)=>{const s=k.w[i][1],n=i<words.length-1?k.w[i+1][1]:k.b,on=t>=s&&t<n,q=on?1+.13*Math.exp(-(t-s)*9):1;al(t>=s-.02?1:.55,()=>txt(w,x+widths[i]/2,y+(1-p)*30,z,on||k.w[i][2]?'#ffd93b':'#ffffff',{sc:q,max:2000}));x+=widths[i]+S});c.restore()}
