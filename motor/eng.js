const W=1080,H=1920,INK='#17131f';let c,CAM=[540,880,1];
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,ez=u=>{u=cl(u);return u*u*(3-2*u)},out=u=>1-Math.pow(1-cl(u),3);
const back=u=>{u=cl(u);const k=1.9;return 1+(k+1)*Math.pow(u-1,3)+k*Math.pow(u-1,2)};
const S=Math.sin,PI=Math.PI;const rnd=s=>{let x=S(s*127.1+3.7)*43758.5453;return x-Math.floor(x)};
function P(f,fill,lw=11,st=INK){c.beginPath();f();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}}
const el=(x,y,rx,ry=rx,r=0)=>c.ellipse(x,y,rx,ry,r,0,7);
const rr=(x,y,w,h,r)=>c.roundRect(x,y,w,h,r);
const poly=(...p)=>{c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.closePath()};
const G=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
const R=(x,y,r,...s)=>{const g=c.createRadialGradient(x,y,0,x,y,r);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
function at(x,y,s,r,f){c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(...s);else c.scale(s,s);f();c.restore()}
function txt(s,x,y,sz,fill='#fff',lw=0,st=INK,al='center'){c.font=`900 ${sz}px Nun`;c.textAlign=al;c.textBaseline='middle';if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin='round';c.strokeText(s,x,y)}c.fillStyle=fill;c.fillText(s,x,y)}
function star(x,y,r,fill,lw=6,n=5,k=.45,rot=0){P(()=>{for(let i=0;i<n*2;i++){const a=rot-PI/2+i*PI/n,q=i%2?r*k:r;c[i?'lineTo':'moveTo'](x+Math.cos(a)*q,y+S(a)*q)}c.closePath()},fill,lw)}
function heart(x,y,s,fill,lw=7){at(x,y,s,0,()=>P(()=>{c.moveTo(0,30);c.bezierCurveTo(-55,-5,-30,-48,0,-20);c.bezierCurveTo(30,-48,55,-5,0,30);c.closePath()},fill,lw/s))}
function boom(s,x,y,u,col='#ffd23f',sz=130,rot=-.1){if(u<0||u>1)return;c.font=`900 ${sz}px Nun`;const hw=c.measureText(s).width/2*1.06+sz*.2,L=CAM[0]-530/CAM[2]+hw,Rr=CAM[0]+530/CAM[2]-hw;x=L>Rr?CAM[0]:cl(x,L,Rr);y=Math.max(y,CAM[1]-740/CAM[2]+sz*.6);at(x,y,back(u*5)*(1+.05*S(u*40)),rot,()=>{c.globalAlpha=cl((1-u)*5);txt(s,6,10,sz,INK,38);txt(s,0,0,sz,col,26)});c.globalAlpha=1}
function puff(x,y,r,a=1){c.save();c.globalAlpha*=a;P(()=>{el(x,y,r);},'#fff',7);P(()=>el(x+r*.9,y+r*.25,r*.7),'#f3efff',7);P(()=>el(x-r*.8,y+r*.3,r*.65),'#f3efff',7);c.fillStyle='#fff';c.beginPath();el(x,y+r*.1,r*.85);c.fill();c.restore()}
function burst(x,y,r,u){if(u<0||u>1)return;c.save();c.globalAlpha=1-u;star(x,y,r*(.5+u),'#ffb52e',9,11,.6,u);star(x,y,r*(.3+u*.6),'#fff6c9',0,11,.6,-u);c.restore()}
function confetti(x,y,t,n=60,sp=1){if(t<0)return;for(let i=0;i<n;i++){const a=-PI/2+(rnd(i)-.5)*2.6,v=(700+900*rnd(i+50))*sp;const px=x+Math.cos(a)*v*t*.7,py=y+S(a)*v*t+900*t*t;at(px,py,1,t*9*(rnd(i+9)-.5)+i,()=>P(()=>c.rect(-11,-7,22,14),['#ffd23f','#ff5d5d','#59d0ff','#b77bff','#7be08a'][i%5],3))}}
// ---- cara
function eye(k,x,o){const L=o.look||[0,0],s=x<0?-1:1;
 if(k=='dot')P(()=>el(x+L[0]*10,L[1]*10,15,24),INK,0),P(()=>el(x+L[0]*10+4,L[1]*10-9,5),'#fff',0);
 else if(k=='wide'){P(()=>el(x,0,36,39),'#fff',9);P(()=>el(x+L[0]*13,L[1]*13,13),INK,0)}
 else if(k=='happy')P(()=>c.arc(x,12,27,PI*1.1,PI*1.9),null,11);
 else if(k=='closed')P(()=>c.arc(x,-8,27,PI*.12,PI*.88),null,11);
 else if(k=='half'){P(()=>c.arc(x,0,30,0,PI),'#fff',9);P(()=>{c.moveTo(x-34,0);c.lineTo(x+34,0)},null,11);P(()=>c.arc(x+L[0]*8,1,12,0,PI),INK,0)}
 else if(k=='x')P(()=>{c.moveTo(x-s*22,-18);c.lineTo(x+s*-(-16),0);c.lineTo(x-s*22,18)},null,11);
 else if(k=='star')star(x,0,42*(1+.08*S(o.t*18)),'#ffd23f',8);
 else if(k=='heart')heart(x,6,1.05*(1+.1*S(o.t*14)),'#ff4d6d',8);
 else if(k=='spin')P(()=>{for(let a=0;a<15;a+=.3){const r=2+a*2.1;c.lineTo(x+Math.cos(a+o.t*9)*r,S(a+o.t*9)*r)}},null,7)}
function mouth(k,t){
 if(k=='smile')P(()=>c.arc(0,-14,34,PI*.15,PI*.85),null,11);
 else if(k=='smirk')P(()=>{c.moveTo(-26,4);c.quadraticCurveTo(10,18,34,-10)},null,11);
 else if(k=='sad')P(()=>c.arc(0,26,30,PI*1.18,PI*1.82),null,11);
 else if(k=='flat')P(()=>{c.moveTo(-26,2);c.lineTo(26,2)},null,11);
 else if(k=='o')P(()=>el(0,6,17,24),'#5c1220',9);
 else if(k=='wavy')P(()=>{for(let i=-36;i<=36;i+=4)c.lineTo(i,4+7*S(i*.26+t*12))},null,10);
 else if(k=='grit'){P(()=>rr(-42,-14,84,36,14),'#fff',10);P(()=>{for(let i=-21;i<=21;i+=21){c.moveTo(i,-12);c.lineTo(i,20)}c.moveTo(-38,4);c.lineTo(38,4)},null,5)}
 else if(k=='open'||k=='shout'){const h=k=='open'?46:64+6*S(t*40);c.save();P(()=>{c.moveTo(-42,-14);c.quadraticCurveTo(0,-24,42,-14);c.quadraticCurveTo(42,h,0,h);c.quadraticCurveTo(-42,h,-42,-14)},'#5c1220',10);c.clip();P(()=>el(0,h,30,24),'#ff7a86',0);P(()=>c.rect(-32,-22,64,14),'#fff',0);c.restore()}
 else if(k=='puff')P(()=>el(0,4,9),INK,0)}
function face(o){const F=o.f;at(F.dx||0,8+(F.dy||0),1,0,()=>{
 const e=F.eyes||'dot',b=S(o.t*2.1+(o.x||0))>.985&&e=='dot'&&F.brow==null?'closed':e;
 at(-48,-10,1,0,()=>eye(F.eyeL||b,0,{...F,t:o.t}));at(48,-10,1,0,()=>{c.scale(-1,1);eye(b,0,{...F,look:[-(F.look||[0,0])[0],(F.look||[0,0])[1]],t:o.t})});
 const br=F.brow;if(br!=null)for(const s of[-1,1])P(()=>{c.moveTo(s*78,-66-br*14);c.lineTo(s*24,-62+br*14)},null,13);
 if(F.blush)for(const s of[-1,1])P(()=>el(s*88,30,20,12),'rgba(255,110,130,.5)',0);
 at(0,56,1,0,()=>mouth(F.mouth||'smile',o.t))})}
// ---- cuernos y pelo
function horn(s){const N=64,p=[];for(let i=0;i<=N;i++){const u=i/N,a=-2.5+u*8.3,rr=mix(92,15,Math.pow(u,.85));p.push([s*(142+Math.cos(a)*rr*.92),-34+S(a)*rr,mix(33,8,u)])}
 P(()=>el(s*142,-34,62),'#8d5418',0);
 for(let k=N;k>=0;k--){const[x,y,r]=p[k];P(()=>el(x,y,r+7),INK,0);for(let q=Math.min(N,k+5);q>=k;q--){const[a,b,h]=p[q];P(()=>el(a,b,h),R(a-h*.3,b-h*.45,h*1.8,'#ffe3a3','#d08d35'),0)}}
 for(let k=3;k<N-6;k+=5){const[x,y,r]=p[k],q=p[k+1],dx=q[0]-x,dy=q[1]-y,l=Math.hypot(dx,dy)||1;P(()=>{c.moveTo(x-dy/l*r*.85,y+dx/l*r*.85);c.quadraticCurveTo(x-dx/l*9,y-dy/l*9,x+dy/l*r*.85,y-dx/l*r*.85)},null,5,'#9a5f1f')}}
function flameHair(t,k=1){const f=(x,h,w)=>{const d=S(t*9+x)*7*k;c.quadraticCurveTo(x-w*.8,-120-h*.6,x+d,-128-h*k);c.quadraticCurveTo(x+w*.6,-150,x+w,-112)};
 P(()=>{c.moveTo(-92,-92);f(-62,46,38);f(-18,84,42);f(32,66,40);f(74,34,26);c.quadraticCurveTo(20,-70,-92,-92)},G(0,-230,0,-80,k>1.2?'#ffe14d':'#ff9a3d','#e8352e'),10)}
const ariesSym=(x,y,s,col,lw=11)=>at(x,y,s,0,()=>P(()=>{c.moveTo(0,42);c.lineTo(0,-6);c.bezierCurveTo(-2,-52,-52,-50,-42,-8);c.moveTo(0,-6);c.bezierCurveTo(2,-52,52,-50,42,-8)},null,lw,col));
// ---- personaje
const DEF={aries:{body:['#f0483e','#b9232c'],shoe:'#ffc93c'},sat:{body:['#3b56b8','#22306f'],shoe:'#2a2440'},libra:{body:['#38c6b4','#1d8378'],shoe:'#ff8fb1'}};
function guy(o){o={k:'aries',s:1,lean:0,sq:1,f:{},t:0,...o};const D=DEF[o.k],t=o.t,br=1+.012*S(t*5+o.x);
 if(!o.noShadow){c.fillStyle='rgba(20,8,40,.28)';c.beginPath();el(o.x,o.gy??o.y,120*o.s,22*o.s);c.fill()}
 at(o.x,o.y,[o.s*(2-o.sq)*(o.flip?-1:1),o.s*o.sq],o.rot||0,()=>{
  if(o.pivot)c.translate(0,0);
  // piernas
  const run=o.run,hipY=-150;for(const s of[-1,1]){let fx=s*38,fy=0,kx=s*36,ky=-75;if(run!=null){const a=run+(s>0?PI:0);fx=Math.cos(a)*105;fy=-Math.max(0,S(a))*85;kx=fx*.45+34;ky=-92-Math.max(0,S(a))*26}
   if(o.sit){fx=s*42+72;fy=-6;kx=s*40+78;ky=-120}
   if(o.legs){[fx,fy]=o.legs[s>0?1:0];kx=(fx+s*30)/2+10;ky=(fy+hipY)/2}
   P(()=>{c.moveTo(s*28,hipY-10);c.quadraticCurveTo(kx,ky,fx,fy-14)},null,19);P(()=>{c.moveTo(fx-22,fy);c.quadraticCurveTo(fx-24,fy-34,fx+4,fy-32);c.quadraticCurveTo(fx+46,fy-24,fx+44,fy);c.closePath()},D.shoe,9)}
  at(0,hipY,1,o.lean,()=>{c.translate(0,150);
   const arm=s=>{const h=(s<0?o.hl:o.hr)||[s*112,-205+5*S(t*4+s)];const x0=s*52,y0=-318,mx=(x0+h[0])/2+s*22,my=(y0+h[1])/2+26;P(()=>{c.moveTo(x0,y0);c.quadraticCurveTo(mx,my,h[0],h[1])},null,19);P(()=>el(h[0],h[1],19),INK,0)};
   if(o.back)o.back();if(o.armBack)arm(-1);
   P(()=>{c.moveTo(-60,-350);c.bezierCurveTo(-98,-250,-90,-140,-52,-140);c.lineTo(52,-140);c.bezierCurveTo(90,-140,98,-250,60,-350);c.closePath()},G(-90,-340,90,-140,...D.body),12);
   c.save();c.clip();P(()=>el(74,-230,40,130),'rgba(20,0,40,.2)',0);
   if(o.k=='aries'){P(()=>c.rect(-110,-172,220,40),'#ffc93c',8);ariesSym(0,-238,.85,'#ffd95e',13)}
   if(o.k=='sat'){P(()=>c.rect(-110,-190,220,22),'#ffc93c',7);star(-38,-262,22,'#ffd23f',6);P(()=>{c.moveTo(0,-350);c.lineTo(0,-140)},null,6);for(const q of[-290,-240])P(()=>el(16,q,6),'#ffd23f',4)}
   if(o.k=='libra'){P(()=>c.rect(-110,-205,220,16),'#ffe28a',6);at(0,-255,.62,0,()=>P(()=>{c.moveTo(-46,28);c.lineTo(46,28);c.moveTo(-46,6);c.lineTo(-18,6);c.arc(0,-14,28,PI*.75,PI*2.25);c.lineTo(46,6)},null,13,'#fff'))}
   c.restore();
   if(o.k=='libra')P(()=>{c.moveTo(-66,-190);c.lineTo(-108,-118);c.quadraticCurveTo(0,-96,108,-118);c.lineTo(66,-190)},G(0,-190,0,-100,'#2fb3a3','#1d8378'),11);
   const hd=o.head||0,hb=o.hs||1;at(0,-468+(o.hy||0),[hb,hb*br],hd,()=>{
    if(o.k=='aries'){horn(-1);horn(1)}
    if(o.k=='sat')at(0,86,1,-.12,()=>{P(()=>c.ellipse(0,0,214,36,0,PI,2*PI),null,44);P(()=>c.ellipse(0,0,214,36,0,PI,2*PI),null,25,'#e6a95a')});
    if(o.k=='libra')P(()=>{c.moveTo(-140,90);c.bezierCurveTo(-190,-190,190,-190,140,90);c.closePath()},'#5a2f66',12);
    const F=o.f,tint=F.tint||'#fff';
    const base=o.k=='sat'?['#ffedc0','#ecb765']:[tint,F.tint2||'#d9d5ea'];
    P(()=>el(0,0,132*(F.puff||1),128),R(-40,-50,250,base[0],base[0],base[1]),13);
    if(o.k=='sat'){c.save();c.beginPath();el(0,0,126,122);c.clip();P(()=>c.rect(-150,-92,300,20),'rgba(200,120,50,.28)',0);P(()=>c.rect(-150,88,300,18),'rgba(200,120,50,.28)',0);c.restore()}
    if(o.k=='libra'){P(()=>{c.moveTo(-130,-20);c.bezierCurveTo(-120,-160,120,-160,130,-20);c.bezierCurveTo(90,-80,10,-60,-40,-92);c.bezierCurveTo(-60,-60,-110,-50,-130,-20)},'#6d3a7c',11);P(()=>{poly(70,-118,132,-160,126,-88)},'#ff8fb1',8);P(()=>{poly(70,-118,12,-164,20,-88)},'#ff8fb1',8);P(()=>el(70,-120,15),'#ff5f8f',7)}
    if(F.tears)for(const s of[-1,1])for(let i=0;i<3;i++){const u=(t*1.6+i/3)%1;P(()=>el(s*(70+u*70),20+u*u*150,9,13),'#7fd4ff',5)}
    face({...o,f:F});
    if(o.k=='aries')flameHair(t,F.fire||1);
    if(o.k=='sat'){at(0,86,1,-.12,()=>{P(()=>c.ellipse(0,0,214,36,0,.02,PI-.02),null,44);P(()=>c.ellipse(0,0,214,36,0,0,PI),null,25,'#f7c777')});at(0,-108,1,0,()=>{P(()=>{c.moveTo(-104,0);c.quadraticCurveTo(-130,-74,0,-84);c.quadraticCurveTo(130,-74,104,0);c.closePath()},'#2b3f96',11);P(()=>rr(-112,-12,224,28,14),'#1a2352',10);star(0,-42,22,'#ffd23f',6)})}
    if(F.sweat)for(let i=0;i<2;i++){const u=(t*1.3+i*.5)%1;P(()=>{c.moveTo(118+i*20,-90+u*90);c.quadraticCurveTo(100+i*20,-50+u*90,118+i*20,-46+u*90);c.quadraticCurveTo(136+i*20,-50+u*90,118+i*20,-90+u*90)},'#7fd4ff',5)}
    if(F.steam)for(const s of[-1,1])for(let i=0;i<3;i++){const u=(t*1.9+i/3)%1;puff(s*(150+u*120),-20-u*70,14+u*24,1-u)}
    if(o.headFront)o.headFront()});
   if(!o.armBack)arm(-1);arm(1);if(o.front)o.front()})})}
function crowd(y,n,t,seed,sc=.5,x0=-260,x1=1340){for(let i=0;i<n;i++){const x=mix(x0,x1,(i+.5)/n)+(rnd(seed+i)-.5)*30,h=9*Math.abs(S(t*6+i*1.7));at(x,y-h,sc,0,()=>{P(()=>rr(-62,70,124,190,50),['#7a5bd0','#4f9ed8','#d8619c','#e0a03c','#54b68a'][(i+seed)%5],13);P(()=>el(0,0,88),R(-20,-30,150,'#fff','#fff','#cdc6e6'),13);P(()=>c.arc(0,-6,90,PI*1.02,PI*1.98),['#4a2f22','#d9913c','#2d2745','#a13c3c'][(i*3+seed)%4],12);for(const s of[-1,1])P(()=>el(s*30,8,9,14),INK,0);P(()=>c.arc(0,30,20,.2,PI-.2),(i+seed)%3?null:'#5c1220',8)})}}
// ---- fondos
const BG={};const X0=-420,Y0=-420,BW=1920,BH=2760;
function mk(name,f){const k=document.createElement('canvas');k.width=BW;k.height=BH;c=k.getContext('2d');c.translate(-X0,-Y0);f();
 const im=c.getImageData(0,0,BW,BH),d=im.data;let s=9;for(let i=0;i<d.length;i+=4){s=(s*16807)%2147483647;const n=((s&255)-128)*.075;d[i]+=n;d[i+1]+=n;d[i+2]+=n}c.putImageData(im,0,0);BG[name]=k}
function stars(n,y1,seed=1,col='#fff'){for(let i=0;i<n;i++){c.globalAlpha=.4+.6*rnd(i+seed*7);star(mix(X0,X0+BW,rnd(i*3+seed)),mix(Y0,y1,rnd(i*5+seed)),3+8*rnd(i+seed*2),col,0,4,.3)}c.globalAlpha=1}
function building(x,y,w,h,col,win,seed){P(()=>c.rect(x,y-h,w,h),G(x,0,x+w,0,col[0],col[1]),10);P(()=>c.rect(x-14,y-h-20,w+28,34),col[0],10);const nx=Math.floor(w/80);for(let r=0;r<Math.floor((h-60)/110);r++)for(let i=0;i<nx;i++){const wx=x+(i+.5)*w/nx-24,wy=y-h+50+r*110;P(()=>rr(wx,wy,48,66,[24,24,4,4]),rnd(seed+r*9+i)>.42?win:'#3b2b66',7);P(()=>{c.moveTo(wx+24,wy);c.lineTo(wx+24,wy+66)},null,4)}}
function bgs(){
mk('city',()=>{P(()=>c.rect(X0,Y0,BW,BH),G(0,-300,0,1050,'#3a2a86','#8a4fb5','#ff9e7d'),0);stars(130,700);P(()=>el(830,330,150),R(790,280,220,'#fff8d8','#ffe29a'),10);for(const[x,y,r]of[[780,290,26],[880,380,36],[840,250,16]])P(()=>el(x,y,r),'rgba(214,160,80,.45)',0);
 const co=[[70,250],[170,190],[270,235],[350,330],[300,420]];P(()=>co.forEach(p=>c.lineTo(...p)),null,4,'rgba(255,240,190,.7)');co.forEach(p=>star(p[0],p[1],17,'#ffe9a0',0,4,.35));
 [[-400,520],[-190,690],[40,560],[590,610],[780,500],[1010,720],[1230,560]].forEach(([x,h],i)=>building(x,1130,190,h,i%2?['#7650b8','#573a98']:['#5a49ad','#40328a'],'#ffd76a',i*31));
 P(()=>c.rect(X0,1120,BW,1300),G(0,1120,0,1800,'#b98ad6','#7c55ad'),11);for(let i=0;i<9;i++)P(()=>{c.moveTo(X0,1120+i*i*13+20*i);c.lineTo(X0+BW,1120+i*i*13+20*i)},null,4,'rgba(60,25,100,.35)');for(let i=-9;i<=9;i++)P(()=>{c.moveTo(540+i*95,1120);c.lineTo(540+i*330,2300)},null,4,'rgba(60,25,100,.35)');
 at(540,1450,[1,.32],0,()=>{star(0,0,420,'rgba(255,214,110,.75)',9,8,.5);P(()=>el(0,0,470),null,14,'rgba(255,214,110,.75)')});
 P(()=>{c.moveTo(X0,150);c.quadraticCurveTo(200,330,560,170);c.quadraticCurveTo(950,330,1500,120)},null,7);for(let i=0;i<22;i++){const u=i/22,x=X0+BW*u,y=150+110*Math.abs(S(u*PI*2.2))+5;P(()=>poly(x,y,x+54,y+4,x+27,y+66),['#ff6b6b','#ffd23f','#59d0ff','#7be08a'][i%4],6)}});
mk('shop',()=>{P(()=>c.rect(X0,Y0,BW,BH),G(0,0,0,1100,'#7b3f2c','#b8693a'),0);for(let i=0;i<13;i++)P(()=>rr(X0+i*150,Y0,138,1540,8),G(X0+i*150,0,X0+i*150+138,0,'#a95c36','#8f4a2e'),6);
 for(const sx of[-330,820])for(let r=0;r<4;r++){const y=330+r*205;P(()=>rr(sx,y,470,30,6),'#6a321f',9);for(let i=0;i<5;i++){const x=sx+50+i*92,k=(i+r*2)%5;if(k==0)P(()=>rr(x-32,y-88,64,88,8),'#59b0d8',8),P(()=>c.rect(x-32,y-58,64,14),'#ffd23f',5);if(k==1)star(x,y-46,44,'#ffd23f',8);if(k==2)P(()=>{c.moveTo(x-20,y-90);c.lineTo(x+20,y-90);c.lineTo(x+36,y);c.lineTo(x-36,y);c.closePath()},'#c86bd0',8);if(k==3)P(()=>el(x,y-40,36),R(x-12,y-54,60,'#ffc0c0','#e8525a'),8),P(()=>rr(x-14,y-86,28,16,4),'#ffd23f',6);if(k==4)P(()=>poly(x,y-92,x+38,y-48,x,y,x-38,y-48),'#7be0d0',8)}}
 P(()=>rr(200,360,680,760,[340,340,0,0]),G(0,360,0,1120,'#4b2a6e','#7a4395'),13);for(let i=0;i<26;i++)star(250+580*rnd(i),420+600*rnd(i+40),5+9*rnd(i+8),'#ffe9a0',0,4,.3);
 P(()=>c.rect(X0,1110,BW,1300),'#f1d9a8',11);for(let r=0;r<9;r++)for(let i=-14;i<14;i++)if((r+i)&1){const a=q=>1110+q*q*11+q*34,y=a(r),y2=a(r+1),f=q=>1+(q-1110)/520;P(()=>poly(540+i*110*f(y),y,540+(i+1)*110*f(y),y,540+(i+1)*110*f(y2),y2,540+i*110*f(y2),y2),'#c98a4d',0)}
 P(()=>c.rect(X0,1090,BW,26),'#5b2a1b',9)});
mk('park',()=>{P(()=>c.rect(X0,Y0,BW,BH),G(0,-300,0,1050,'#6b3fa0','#f0709a','#ffd0a0'),0);stars(50,300,4);P(()=>el(230,840,150),R(230,840,170,'#fff6c8','#ffcf6b'),0);
 for(const[x,y,s]of[[60,470,1],[960,610,1.2],[420,360,.7]])at(x,y,s,0,()=>{P(()=>{el(0,0,70,42);},'#ffd9e4',0);P(()=>el(70,14,56,32),'#ffd9e4',0);P(()=>el(-66,14,52,30),'#ffe6ee',0)});
 P(()=>{c.moveTo(X0,1000);c.bezierCurveTo(0,760,300,960,560,900);c.bezierCurveTo(900,780,1100,900,1500,840);c.lineTo(1500,1300);c.lineTo(X0,1300)},'#a0579b',10);P(()=>{c.moveTo(X0,1080);c.bezierCurveTo(100,930,400,1090,700,1010);c.bezierCurveTo(1000,930,1200,1040,1500,980);c.lineTo(1500,1400);c.lineTo(X0,1400)},'#6fae6a',10);
 for(const[x,y,s]of[[-160,1110,1.2],[70,1090,.85],[1010,1090,1],[1220,1120,1.3]])at(x,y,s,0,()=>{P(()=>rr(-20,-150,40,170,8),'#7a4a34',10);P(()=>{el(0,-240,120,130)},R(-40,-290,210,'#ff9fc0','#d8548c'),11);for(let i=0;i<9;i++)heart(-70+140*rnd(i+x),-320+150*rnd(i+3),.35,'#ffd4e2',0)});
 P(()=>c.rect(X0,1130,BW,1300),G(0,1130,0,1800,'#8fca7a','#4f9560'),10);P(()=>{c.moveTo(430,1130);c.lineTo(650,1130);c.bezierCurveTo(760,1350,1100,1700,1400,2340);c.lineTo(-320,2340);c.bezierCurveTo(-20,1700,320,1350,430,1130)},G(0,1130,0,1900,'#ffe0b8','#e8ab88'),10);
 for(let i=0;i<46;i++){const y=1170+rnd(i)*800,x=mix(X0,X0+BW,rnd(i+70));if(Math.abs(x-540)>(y-1000)*.95){star(x,y,13,['#fff','#ffd23f','#ff8fb1'][i%3],5,5,.6)}}
 for(const x of[215,865])at(x,1190,1,0,()=>{P(()=>rr(-9,-430,18,430,5),'#3a2b4a',8);P(()=>el(0,-460,120),'rgba(255,240,170,.25)',0);heart(0,-458,1.35,'#ffe58a',10)})});
mk('office',()=>{P(()=>c.rect(X0,Y0,BW,BH),G(0,0,0,1100,'#1f5c74','#2f8a8f'),0);for(let i=0;i<22;i++)P(()=>c.rect(X0+i*90,Y0,40,1540),'rgba(255,255,255,.035)',0);
 P(()=>rr(120,330,520,540,12),G(0,330,0,870,'#241d55','#6a4a9c'),13);for(let i=0;i<8;i++){P(()=>c.rect(130+i*63,870-120-190*rnd(i+3),60,130+190*rnd(i+3)),'#2d2560',5);for(let j=0;j<3;j++)P(()=>c.rect(144+i*63,790+j*24-60,12,12),'#ffd76a',0)}P(()=>el(520,440,44),'#fff2b8',7);P(()=>{c.moveTo(380,330);c.lineTo(380,870);c.moveTo(120,600);c.lineTo(640,600)},null,11);P(()=>rr(95,862,570,34,6),'#e9dcc0',9);
 P(()=>rr(730,350,470,360,10),'#d79a5c',13);for(let i=0;i<9;i++)at(790+(i%3)*150,410+Math.floor(i/3)*108,1,(rnd(i)-.5)*.25,()=>{P(()=>c.rect(-46,-36,92,76),['#ffe27a','#ff9fb0','#9fe0ff'][i%3],6);for(let j=0;j<3;j++)P(()=>{c.moveTo(-30,-14+j*17);c.lineTo(28-10*j,-14+j*17)},null,4,'rgba(30,20,50,.55)')});
 for(let r=0;r<2;r++){P(()=>rr(760,860+r*130,520,20,4),'#5b3a2a',8);for(let i=0;i<9;i++)P(()=>c.rect(780+i*50,770+r*130+8*rnd(i+r),42,90-8*rnd(i+r)),['#e8525a','#ffc93c','#59b0d8','#7bc47f'][(i+r)%4],7)}
 P(()=>c.rect(X0,1110,BW,1300),G(0,1110,0,1900,'#8a6bb0','#4d3a7c'),11);for(let i=-9;i<=9;i++)P(()=>{c.moveTo(540+i*105,1110);c.lineTo(540+i*300,2300)},null,4,'rgba(30,10,60,.3)');P(()=>c.rect(X0,1085,BW,30),'#17455a',9)});
mk('room',()=>{P(()=>c.rect(X0,Y0,BW,BH),'#d9693f',0);for(let r=0;r<30;r++)for(let i=0;i<17;i++)P(()=>rr(X0+i*120+(r&1)*60-60,Y0+r*54,112,46,5),['#e0764a','#d5633a','#e8875a'][Math.floor(rnd(r*17+i)*3)],3,'#a8432a');
 P(()=>rr(690,330,400,460,[200,200,0,0]),G(0,330,0,790,'#46b4e8','#c9efff'),14);P(()=>{el(800,640,60,34);el(860,620,70,44)},'#fff',0);P(()=>{c.moveTo(890,330);c.lineTo(890,790);c.moveTo(690,580);c.lineTo(1090,580)},null,11);
 P(()=>rr(-20,380,330,420,10),'#2b2350',13);ariesSym(145,560,2.3,'#ffd23f',15);txt('ARIES',145,735,72,'#ffd23f');P(()=>rr(380,470,240,50,6),'#7a3a26',9);[0,1,2].forEach(i=>{at(430+i*70,470,1,0,()=>{P(()=>{c.moveTo(-22,-80);c.lineTo(22,-80);c.quadraticCurveTo(20,-30,0,-26);c.quadraticCurveTo(-20,-30,-22,-80)},'#ffd23f',7);P(()=>c.rect(-16,-22,32,22),'#8d5418',6)})});
 P(()=>c.rect(X0,1110,BW,1300),G(0,1110,0,1900,'#c98d5a','#8a5638'),11);for(let i=0;i<8;i++)P(()=>{c.moveTo(X0,1110+i*i*14+26*i);c.lineTo(X0+BW,1110+i*i*14+26*i)},null,4,'rgba(80,30,10,.35)');at(540,1440,[1,.3],0,()=>{P(()=>el(0,0,520),'#6a3aa0',13);P(()=>el(0,0,430),'#ffd23f',9);P(()=>el(0,0,390),'#8450bd',9)});P(()=>c.rect(X0,1085,BW,30),'#7a3a26',9)});
mk('stage',()=>{P(()=>c.rect(X0,Y0,BW,BH),G(0,0,0,1100,'#1c1450','#4a2a8a'),0);stars(150,1100,8,'#ffe9b0');
 at(540,610,1,0,()=>{P(()=>el(0,0,470),R(0,0,470,'#6a3fc0','#35207c'),16);P(()=>el(0,0,452),null,12,'#ffcf5a');P(()=>el(0,0,340),null,10,'#ffcf5a');for(let i=0;i<12;i++){const a=i*PI/6;P(()=>{c.moveTo(Math.cos(a)*340,S(a)*340);c.lineTo(Math.cos(a)*452,S(a)*452)},null,8,'#ffcf5a');const b=a+PI/12-PI/2-PI/12;at(Math.cos(b+PI/12*0+PI/12)*396,S(b+PI/12)*396,1,0,()=>{i==0?ariesSym(0,0,.8,'#fff',13):star(0,0,24,'#ffe9a0',0,[4,5,6,8][i%4],.4)})}star(0,0,300,'rgba(255,207,90,.22)',0,12,.5)});
 for(const s of[0,1])for(let i=0;i<6;i++){const x=s?1330-i*62:-250+i*62;P(()=>{c.moveTo(x-48,Y0);c.lineTo(x+48,Y0);c.quadraticCurveTo(x+34,700,x+44,1160);c.lineTo(x-44,1160);c.quadraticCurveTo(x-30,700,x-48,Y0)},G(x-48,0,x+48,0,'#7d1f55','#d0407c','#7d1f55'),7)}
 P(()=>c.rect(X0,1130,BW,1300),G(0,1130,0,1900,'#9a5fd0','#4c2a85'),12);for(let i=-9;i<=9;i++)P(()=>{c.moveTo(540+i*105,1130);c.lineTo(540+i*300,2300)},null,4,'rgba(30,5,70,.35)');at(540,1430,[1,.28],0,()=>P(()=>el(0,0,480),'rgba(255,240,170,.35)',0))})}
