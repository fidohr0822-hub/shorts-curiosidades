// node render.js <escenas.js> <words.json> <carpeta> [t1,t2,...]  -> jpg por cuadro (4 navegadores) o fotos sueltas
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,sc,wj,out,ts]=process.argv,FPS=30;fs.mkdirSync(out,{recursive:true});
(async()=>{const N=ts?ts.split(',').length:0,P=4,data=JSON.parse(fs.readFileSync(wj));
 await Promise.all([...Array(P).keys()].map(async w=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('http://127.0.0.1:8765/estilo2/index.html');await p.addScriptTag({url:sc});await p.evaluate(async d=>{await init(d)},data);
  const total=await p.evaluate(()=>TOTAL),L=ts?ts.split(',').map(Number):[...Array(Math.round(total*FPS)).keys()].map(i=>i/FPS);
  for(let i=w;i<L.length;i+=P){const d=await p.evaluate(t=>{draw(t);return cv.toDataURL('image/jpeg',.94)},L[i]);fs.writeFileSync(path.join(out,String(i).padStart(5,'0')+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}
  await b.close()}))})();
