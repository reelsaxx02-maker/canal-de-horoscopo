// Portadas 1080x1920. Entrada: JSON por stdin, de `python3 publicar/calendario.py portadas [filtro]`.
// Regla del dueño: nombre y símbolo del signo; ni animales ni personas.
// Todo lo importante queda entre y=240 y y=1680: lo que se ve en la cuadrícula del perfil.
const{chromium}=require('playwright'),fs=require('fs'),path=require('path'),R=__dirname+'/..';
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(R+'/motor/fuentes/'+n).toString('base64');
const T=JSON.parse(fs.readFileSync(0));
const html=`<style>@font-face{font-family:Cin;font-weight:700;src:url(${F('cinzel-latin-700-normal.woff2')})}@font-face{font-family:Cor;font-weight:700;src:url(${F('cormorant-garamond-latin-700-normal.woff2')})}@font-face{font-family:Zod;src:url(${F('simbolos.woff2')})}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas>`;
const pinta=async t=>{
 await Promise.all([document.fonts.load('700 50px Cin','ARIES É'),document.fonts.load('700 50px Cor','aé'),document.fonts.load('50px Zod','♈♌')]);
 const C=document.getElementById('c'),c=C.getContext('2d'),W=1080,H=1920,K=['aries','tauro','geminis','cancer','leo','virgo','libra','escorpio','sagitario','capricornio','acuario','piscis'],Z=[...'♈♉♊♋♌♍♎♏♐♑♒♓'];
 // color de cada signo: el mismo que dice su vídeo de 2027 ("Tu color, el...")
 const Q={aries:'190,22,18',tauro:'28,128,62',geminis:'214,160,14',cancer:'132,150,170',leo:'222,120,14',virgo:'150,128,92',libra:'44,92,176',escorpio:'128,10,38',sagitario:'104,44,168',capricornio:'74,80,90',acuario:'16,118,220',piscis:'14,150,142'},col=k=>Q[k];
 c.reset();c.fillStyle='#050404';c.fillRect(0,0,W,H);let sd=11;for(const x of t.salida)sd=(sd*31+x.charCodeAt(0))%2147483647;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const oro=(y,h)=>{const g=c.createLinearGradient(0,y-h,0,y+h*.15);g.addColorStop(0,'#fff3c4');g.addColorStop(.45,'#e8b54e');g.addColorStop(1,'#96601a');return g};
 const luz=(x,y,r,q)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,q);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,W,H)};
 const fondo=(k,y0,y1,cy)=>{c.save();c.beginPath();c.rect(0,y0,W,y1-y0);c.clip();c.fillStyle=`rgb(${Q[k]})`;c.fillRect(0,y0,W,y1-y0);const g=c.createRadialGradient(540,cy,200,540,cy,(y1-y0)*.72+260);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.55,'rgba(0,0,0,.28)');g.addColorStop(1,'rgba(0,0,0,.72)');c.fillStyle=g;c.fillRect(0,y0,W,y1-y0);c.restore()};
 const disco=(x,y,r)=>{c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=60;c.fillStyle='#0a0708';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.restore()};
 const CR='#fff4d6';
 const polvo=()=>{for(let i=0;i<420;i++){const a=rnd();c.fillStyle=`rgba(255,${170+rnd()*60|0},100,${a*a*.8})`;c.beginPath();c.arc(rnd()*W,rnd()*H,rnd()*2.4+.4,0,7);c.fill()}};
 const txt=(s,y,max,ancho,f='Cin',q)=>{c.textAlign='center';c.textBaseline='alphabetic';let z=max;do{c.font=`700 ${z}px ${f}`;z-=2}while(c.measureText(s).width>ancho);c.save();c.shadowColor='rgba(0,0,0,.95)';c.shadowBlur=36;c.fillStyle=q||oro(y,z*.75);for(let i=0;i<2;i++)c.fillText(s,W/2,y);c.restore()};
 const raya=y=>{c.strokeStyle='#d9a441';c.lineWidth=3;c.beginPath();c.moveTo(210,y);c.lineTo(510,y);c.moveTo(570,y);c.lineTo(870,y);c.stroke();c.save();c.translate(540,y);c.rotate(Math.PI/4);c.fillStyle='#f0c566';c.fillRect(-9,-9,18,18);c.restore()};
 const parte=(s,f,z,ancho)=>{c.font=`700 ${z}px ${f}`;const o=[''];for(const p of s.split(' ')){const q=(o.at(-1)+' '+p).trim();if(c.measureText(q).width>ancho)o.push(p);else o[o.length-1]=q}
  if(o.length==2){const w=s.split(' ');let m=1e9,b=o;for(let i=1;i<w.length;i++){const l=[w.slice(0,i).join(' '),w.slice(i).join(' ')],d=Math.max(...l.map(x=>c.measureText(x).width));if(d<m){m=d;b=l}}return b}return o};
 // símbolo centrado por su dibujo real, con brillo
 const glifo=(k,x,y,alto,brillo)=>{const g=Z[K.indexOf(k)];c.textAlign='left';c.textBaseline='alphabetic';c.font='400px Zod';let m=c.measureText(g);const h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,z=400*alto/Math.max(h,w);
  c.font=z+'px Zod';m=c.measureText(g);const X=x-(m.actualBoundingBoxRight-m.actualBoundingBoxLeft)/2,Y=y+(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2;
  c.save();c.lineJoin='round';if(brillo){c.shadowColor=`rgba(${brillo},1)`;c.shadowBlur=alto*.22;c.fillStyle='#e8b54e';c.fillText(g,X,Y);c.fillText(g,X,Y);c.shadowColor='#ffcf70';c.shadowBlur=alto*.06}
  const q=c.createLinearGradient(0,y-alto/2,0,y+alto/2);q.addColorStop(0,'#fff6d2');q.addColorStop(.5,'#ecb950');q.addColorStop(1,'#a0661b');c.fillStyle=q;c.strokeStyle=q;c.lineWidth=alto*.018;c.fillText(g,X,Y);c.stroke&&c.strokeText(g,X,Y);c.restore()};
 const rueda=(x,y,r,signos)=>{c.save();c.translate(x,y);c.strokeStyle='#d9a441';for(const[q,l,a]of[[1,5,1],[.97,1.5,.8],[.8,3,.9],[.78,1.2,.6]]){c.globalAlpha=a;c.lineWidth=l;c.beginPath();c.arc(0,0,r*q,0,7);c.stroke()}
  c.globalAlpha=.75;for(let i=0;i<72;i++){const q=(i+3)*Math.PI/36,m=i%6==0,d=m?.8:.94;c.lineWidth=m?2.5:1.2;c.beginPath();c.moveTo(Math.cos(q)*r*d,Math.sin(q)*r*d);c.lineTo(Math.cos(q)*r*.97,Math.sin(q)*r*.97);c.stroke()}c.restore();
  if(signos)K.forEach((k,i)=>{const w=i*Math.PI/6-Math.PI/2;c.save();c.globalAlpha=.6;glifo(k,x+Math.cos(w)*r*.87,y+Math.sin(w)*r*.87,r*.09);c.restore()})};
 if(t.tipo=='diario'){
  const x=540,y=900,r=235;luz(x,y,950,'rgba(150,64,14,.5)');polvo();
  for(const[q,o]of[[2.1,.28],[1.55,.5],[1.22,.9]]){const g=c.createRadialGradient(x,y,r*.96,x,y,r*q);g.addColorStop(0,`rgba(255,214,130,${o})`);g.addColorStop(.35,`rgba(224,140,40,${o*.35})`);g.addColorStop(1,'rgba(120,40,10,0)');c.fillStyle=g;c.fillRect(0,0,W,H)}
  c.fillStyle='#030202';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.strokeStyle='#fff1c9';c.lineWidth=4;c.stroke();
  K.forEach((k,i)=>{const w=i*Math.PI/6-Math.PI/2,X=x+Math.cos(w)*400,Y=y+Math.sin(w)*400,m=90;c.save();c.shadowColor=`rgba(${col(k)},1)`;c.shadowBlur=34;c.fillStyle=`rgb(${Q[k]})`;c.beginPath();c.arc(X,Y,m,0,7);c.fill();c.fillStyle='rgba(0,0,0,.3)';c.fill();c.restore();c.strokeStyle='#e0ad4a';c.lineWidth=4;c.beginPath();c.arc(X,Y,m,0,7);c.stroke();c.save();c.shadowColor='#000';c.shadowBlur=14;glifo(k,X,Y,94);c.restore()});
  txt(t.dia,960,240,330);txt(t.mes,1040,62,350);txt('HORÓSCOPO',345,140,940);txt('DE HOY',1545,120,900);txt('LOS 12 SIGNOS',1640,66,900,'Cin','#f6ead0');
 }else if(t.b){
  fondo(t.a,0,960,500);fondo(t.b,960,1920,1420);const g=c.createLinearGradient(0,690,0,1230);g.addColorStop(0,'rgba(5,4,4,0)');g.addColorStop(.3,'rgba(5,4,4,.8)');g.addColorStop(.7,'rgba(5,4,4,.8)');g.addColorStop(1,'rgba(5,4,4,0)');c.fillStyle=g;c.fillRect(0,690,W,540);polvo();
  for(const[k,y]of[[t.a,500],[t.b,1420]]){disco(540,y,262);rueda(540,y,262);glifo(k,540,y,280,col(k))}
  txt(t.A,880,135,900,'Cin',CR);txt('+',955,84,200,'Cin','#ff4a35');txt(t.B,1065,135,900,'Cin',CR);
  txt('¿CUÁNTO PEGAN?',208,70,900,'Cin','#f6ead0');txt('EN EL AMOR',1765,60,900,'Cin','#f6ead0');
 }else{
  fondo(t.a,0,1920,740);polvo();disco(540,740,430);rueda(540,740,430,true);glifo(t.a,540,740,430,col(t.a));
  txt(t.A,1360,210,940,'Cin',CR);if(t.sello)txt(t.sello,270,96,900,'Cin','#f6ead0');raya(1412);
  let z=80,l;do{l=parte(t.gancho,'Cor',z,900);z-=4}while(l.length>2&&z>44);l.forEach((s,i)=>txt(s,1510+i*(z+12),z+4,940,'Cor','#f8efdc'));
 }};
(async()=>{const br=await chromium.launch(),p=await br.newPage();await p.setContent(html);
for(const t of T){await p.evaluate(pinta,t);const d=await p.evaluate(()=>document.getElementById('c').toDataURL('image/jpeg',.9)),f=R+'/'+t.salida;fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'))}
await br.close();console.log(T.length+' portadas')})();
