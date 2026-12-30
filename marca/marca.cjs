// Banner (2560x1440, zona segura 1546x423 al centro) y foto de perfil (800x800). Uso: node marca/marca.cjs
const{chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/..';
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(R+'/'+f).toString('base64'),F=n=>b('motor/fuentes/'+n,'font/woff2');
const im={};for(const k of['leo-cara','tauro-cara','aries-cara','escorpio-cara','capricornio-cara','cancer-cara','luna'])im[k]=b('biblioteca/'+k+'.jpg','image/jpeg');
const html=`<style>@font-face{font-family:Cin;font-weight:700;src:url(${F('cinzel-latin-700-normal.woff2')})}@font-face{font-family:Zod;src:url(${F('simbolos.woff2')})}body{margin:0}</style><canvas id=c></canvas>`;
const draw=async([im,modo])=>{
 await Promise.all([document.fonts.load('700 50px Cin','HORÓSCOPO'),document.fonts.load('50px Zod','♈♌')]);
 const I={};for(const k in im){I[k]=new Image;I[k].src=im[k];await I[k].decode()}
 const C=document.getElementById('c'),B=modo=='banner',W=C.width=B?2560:800,H=C.height=B?1440:800,c=C.getContext('2d');
 c.fillStyle='#050404';c.fillRect(0,0,W,H);
 let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const oro=(y,h)=>{const g=c.createLinearGradient(0,y-h,0,y+h*.2);g.addColorStop(0,'#fff0b8');g.addColorStop(.45,'#e0ad4a');g.addColorStop(1,'#8f5c17');return g};
 const luz=(x,y,r,col)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,W,H)};
 const Z='♈♉♊♋♌♍♎♏♐♑♒♓';
 const rueda=(x,y,r,a,t)=>{c.save();c.translate(x,y);c.globalAlpha=a;c.strokeStyle='#d9a441';
  for(const[q,l]of[[1,t*2],[.965,t*.7],[.8,t*1.2],[.785,t*.5]]){c.lineWidth=l;c.beginPath();c.arc(0,0,r*q,0,7);c.stroke()}
  for(let i=0;i<72;i++){const q=i*Math.PI/36,m=i%6==0;c.lineWidth=m?t*1.5:t*.6;c.beginPath();c.moveTo(Math.cos(q)*r*(m?.8:.94),Math.sin(q)*r*(m?.8:.94));c.lineTo(Math.cos(q)*r*.965,Math.sin(q)*r*.965);c.stroke()}
  c.textAlign='center';c.textBaseline='middle';c.font=r*.115+'px Zod';c.fillStyle='#f0c566';c.shadowColor='#e09a2a';c.shadowBlur=r*.03;
  [...Z].forEach((g,i)=>{const q=(i+.5)*Math.PI/6-Math.PI/2;c.fillText(g+'\uFE0E',Math.cos(q)*r*.875,Math.sin(q)*r*.875)});c.restore()};
 // animal: recorte con bordes difuminados, sumado sobre negro
 const bicho=(k,x,y,w,sx,sy,sw,sh,a,lum=1)=>{const h=w*sh/sw,o=document.createElement('canvas');o.width=w;o.height=h;const q=o.getContext('2d');q.imageSmoothingQuality='high';q.filter='brightness('+lum+') contrast(1.06)';q.drawImage(I[k],sx,sy,sw,sh,0,0,w,h);q.filter='none';q.globalCompositeOperation='destination-in';
  q.save();q.translate(w/2,h/2);q.scale(w/2,h/2);const g=q.createRadialGradient(0,0,.55,0,0,1);g.addColorStop(0,'#000');g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.fillRect(-1,-1,2,2);q.restore();c.globalAlpha=a;c.globalCompositeOperation='lighten';c.drawImage(o,x-w/2,y-h/2);c.globalAlpha=1;c.globalCompositeOperation='source-over'};
 if(B){
  luz(1280,720,1200,'rgba(120,60,14,.34)');luz(200,900,900,'rgba(110,12,10,.28)');luz(2360,560,900,'rgba(110,12,10,.28)');
  rueda(1280,720,660,.5,2);
  { const g=c.createRadialGradient(1280,720,200,1280,720,560);g.addColorStop(0,'rgba(5,4,4,.9)');g.addColorStop(1,'rgba(5,4,4,0)');c.fillStyle=g;c.fillRect(0,0,W,H)}
  const P=JSON.parse(window.POS);for(const p of P){const g=c.createRadialGradient(p[1],p[2],150,p[1],p[2],330);g.addColorStop(0,'#050404');g.addColorStop(.6,'rgba(5,4,4,.97)');g.addColorStop(1,'rgba(5,4,4,0)');c.fillStyle=g;c.fillRect(0,0,W,H);bicho(...p)}
  for(let i=0;i<260;i++){c.fillStyle='rgba(255,'+(170+rnd()*60|0)+',90,'+(rnd()*.5)+')';c.beginPath();c.arc(rnd()*W,rnd()*H,rnd()*2+.4,0,7);c.fill()}
  c.textAlign='center';c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=30;
  c.letterSpacing='8px';c.font='700 92px Cin';c.fillStyle=oro(712,80);for(let i=0;i<2;i++)c.fillText('HORÓSCOPO',1284,714);
  c.letterSpacing='5px';c.font='700 32px Cin';c.fillStyle='#f3e6c6';c.fillText('LO QUE TE DICE TU SIGNO',1282,772);
  c.shadowBlur=0;c.strokeStyle='#d9a441';c.lineWidth=2;c.font='44px Zod';c.letterSpacing='0px';c.fillStyle='#f0c566';c.shadowColor='#e09a2a';c.shadowBlur=14;[...Z].forEach((g,i)=>c.fillText(g+'\uFE0E',1280+(i-5.5)*56,868));c.shadowBlur=0;for(const y of[602,808]){c.beginPath();c.moveTo(1060,y);c.lineTo(1262,y);c.moveTo(1298,y);c.lineTo(1500,y);c.stroke();c.save();c.translate(1280,y);c.rotate(Math.PI/4);c.fillStyle='#f0c566';c.fillRect(-6,-6,12,12);c.restore()}
 }else{
  luz(400,400,420,'rgba(150,70,14,.55)');bicho(...JSON.parse(window.PER));
  {const g=c.createRadialGradient(400,400,250,400,400,330);g.addColorStop(0,'rgba(5,4,4,0)');g.addColorStop(1,'rgba(5,4,4,.93)');c.fillStyle=g;c.fillRect(0,0,W,H)}
  rueda(400,400,385,1,3)}
};
(async()=>{const br=await chromium.launch(),p=await br.newPage();await p.setContent(html);
const Y=[0,40,720,900];
await p.evaluate(([a,b])=>{window.POS=a;window.PER=b},[JSON.stringify([
 ['escorpio-cara',250,720,470,0,100,720,900,.85,1.25],['capricornio-cara',2310,720,480,0,60,720,900,.85,1.35],
 ['leo-cara',722,700,470,...Y,1,1.2],['aries-cara',1838,705,470,...Y,1,1.45]]),JSON.stringify(['leo-cara',400,385,620,...Y,1,1.25])]);
for(const m of['banner','perfil']){await p.evaluate(draw,[im,m]);const d=await p.evaluate(()=>document.getElementById('c').toDataURL('image/png'));fs.writeFileSync(__dirname+'/'+m+'.png',Buffer.from(d.split(',')[1],'base64'))}await br.close()})();
