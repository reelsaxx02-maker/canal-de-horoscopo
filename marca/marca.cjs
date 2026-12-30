// Banner (2560x1440, zona segura 1546x423 al centro) y foto de perfil (800x800). Uso: node marca/marca.cjs
// Regla del dueño: ningún signo en el centro ni más grande que otro; los 12 alrededor.
const{chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/..';
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(R+'/'+f).toString('base64'),F=n=>b('motor/fuentes/'+n,'font/woff2');
// recorte cuadrado de cada retrato: x, y, lado, brillo
const REC={aries:[40,190,640,1.7],tauro:[0,150,720,1.6],geminis:[0,60,720,1.7],cancer:[0,200,720,1.4],leo:[60,190,600,1.25],virgo:[130,230,460,1.4],libra:[20,230,680,1.6],escorpio:[60,330,600,1.7],sagitario:[90,220,500,1.4],capricornio:[60,150,600,1.7],acuario:[60,250,600,1.9],piscis:[60,330,640,1.3]};
const im={eclipse2:b('biblioteca/eclipse2.jpg','image/jpeg')};for(const k in REC)im[k]=b(`biblioteca/${k}-cara.jpg`,'image/jpeg');
const html=`<style>@font-face{font-family:Cin;font-weight:700;src:url(${F('cinzel-latin-700-normal.woff2')})}@font-face{font-family:Zod;src:url(${F('simbolos.woff2')})}body{margin:0}</style><canvas id=c></canvas>`;
const draw=async([im,REC,modo])=>{
 await Promise.all([document.fonts.load('700 50px Cin','HORÓSCOPO'),document.fonts.load('50px Zod','♈♌')]);
 const I={};for(const k in im){I[k]=new Image;I[k].src=im[k];await I[k].decode()}
 const C=document.getElementById('c'),B=modo=='banner',W=C.width=B?2560:800,H=C.height=B?1440:800,c=C.getContext('2d'),K=Object.keys(REC),Z=[...'♈♉♊♋♌♍♎♏♐♑♒♓'];
 c.imageSmoothingQuality='high';c.fillStyle='#050404';c.fillRect(0,0,W,H);let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const luz=(x,y,r,col)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,W,H)};
 const oro=(y,h)=>{const g=c.createLinearGradient(0,y-h,0,y+h*.2);g.addColorStop(0,'#fff0b8');g.addColorStop(.45,'#e0ad4a');g.addColorStop(1,'#8f5c17');return g};
 const med=(i,x,y,r)=>{const[a,e,l,br]=REC[K[i]];c.save();c.shadowColor='rgba(224,154,42,.55)';c.shadowBlur=r*.22;c.fillStyle='#0b0706';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.restore();
  c.save();c.beginPath();c.arc(x,y,r,0,7);c.clip();c.filter=`brightness(${br})`;c.drawImage(I[K[i]],a,e,l,l,x-r,y-r,2*r,2*r);c.restore();
  c.strokeStyle='#e0ad4a';c.lineWidth=Math.max(2.5,r*.045);c.beginPath();c.arc(x,y,r,0,7);c.stroke()};
 const eclipse=(x,y,r,a)=>{c.save();c.globalAlpha=a;for(const[q,o]of[[2.1,.28],[1.55,.5],[1.22,.9]]){const g=c.createRadialGradient(x,y,r*.96,x,y,r*q);g.addColorStop(0,`rgba(255,214,130,${o})`);g.addColorStop(.35,`rgba(224,140,40,${o*.35})`);g.addColorStop(1,'rgba(120,40,10,0)');c.fillStyle=g;c.fillRect(0,0,W,H)}
  c.fillStyle='#030202';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.shadowColor='#ffd98a';c.shadowBlur=r*.12;c.strokeStyle='#fff1c9';c.lineWidth=r*.016;c.stroke();c.restore()};
 const rueda=(x,y,r,a,t)=>{c.save();c.translate(x,y);c.globalAlpha=a;c.strokeStyle='#d9a441';for(const[q,l]of[[1,t*2],[.965,t*.7],[.8,t*1.2],[.785,t*.5]]){c.lineWidth=l;c.beginPath();c.arc(0,0,r*q,0,7);c.stroke()}
  for(let i=0;i<72;i++){const q=i*Math.PI/36,m=i%6==0;c.lineWidth=m?t*1.5:t*.6;c.beginPath();c.moveTo(Math.cos(q)*r*(m?.8:.94),Math.sin(q)*r*(m?.8:.94));c.lineTo(Math.cos(q)*r*.965,Math.sin(q)*r*.965);c.stroke()}
  c.textAlign='center';c.textBaseline='middle';c.font=r*.115+'px Zod';c.fillStyle='#f0c566';c.restore()};
 if(B){
  luz(1280,720,1300,'rgba(130,62,14,.36)');luz(150,720,900,'rgba(110,12,10,.32)');luz(2410,720,900,'rgba(110,12,10,.32)');
  rueda(1280,720,1020,.38,2.5);eclipse(1280,720,455,1);
  for(let i=0;i<300;i++){c.fillStyle='rgba(255,'+(170+rnd()*60|0)+',90,'+(rnd()*.5)+')';c.beginPath();c.arc(rnd()*W,rnd()*H,rnd()*2+.4,0,7);c.fill()}
  const px=[582,722],py=[582,720,858];for(let i=0;i<12;i++){const d=i<6?0:1,j=i%6,f=j/2|0,k=j%2;med(i,d?2560-px[1-k]:px[k],py[f],62)}
  c.textAlign='center';c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=30;c.letterSpacing='8px';c.font='700 112px Cin';c.fillStyle=oro(740,95);for(let i=0;i<2;i++)c.fillText('HORÓSCOPO',1284,744);
  c.letterSpacing='5px';c.font='700 38px Cin';c.fillStyle='#f3e6c6';c.fillText('LO QUE TE DICE TU SIGNO',1282,814);
  c.shadowBlur=0;c.strokeStyle='#d9a441';c.lineWidth=2;for(const y of[610,856]){c.beginPath();c.moveTo(1000,y);c.lineTo(1262,y);c.moveTo(1298,y);c.lineTo(1560,y);c.stroke();c.save();c.translate(1280,y);c.rotate(Math.PI/4);c.fillStyle='#f0c566';c.fillRect(-6,-6,12,12);c.restore()}
 }else{
  luz(400,400,520,'rgba(150,70,14,.5)');eclipse(400,400,165,1);for(let i=0;i<12;i++){const q=i*Math.PI/6-Math.PI/2;med(i,400+Math.cos(q)*312,400+Math.sin(q)*312,75)}}
};
(async()=>{const br=await chromium.launch(),p=await br.newPage();await p.setContent(html);
for(const m of['banner','perfil']){await p.evaluate(draw,[im,REC,m]);const d=await p.evaluate(()=>document.getElementById('c').toDataURL('image/png'));fs.writeFileSync(__dirname+'/'+m+'.png',Buffer.from(d.split(',')[1],'base64'))}await br.close()})();
