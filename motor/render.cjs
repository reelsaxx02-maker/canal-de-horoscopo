const{chromium}=require('playwright'),fs=require('fs');const FPS=30,mode=process.argv[2],D=__dirname;
(async()=>{const tl=JSON.parse(fs.readFileSync('plan.json')),b64=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64'),imgs={};
const B=D+'/../biblioteca/';for(const p of tl.planos){let n=p.im,f=B+n+'.jpg';if(!fs.existsSync(f)){n=tl.id+'-'+p.im;f=B+n+'.jpg'}if(!fs.existsSync(f)){console.log('FALTA',p.im);process.exit(2)}p.im=n;imgs[n]=b64(f,'image/jpeg')}
const F=n=>b64((fs.existsSync(D+'/fuentes')?D+'/fuentes/':D+'/')+n,'font/woff2');
const html=`<style>@font-face{font-family:Cin;font-weight:700;src:url(${F('cinzel-latin-700-normal.woff2')})}@font-face{font-family:Cor;font-weight:700;src:url(${F('cormorant-garamond-latin-700-normal.woff2')})}@font-face{font-family:Zod;src:url(${F('simbolos.woff2')})}</style><canvas id=m width=1080 height=1920></canvas><script>${fs.readFileSync(D+'/cine.js')}</script>`;
const b=await chromium.launch(),mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(html);return[p,await p.evaluate(([a,b])=>init(a,b),[tl,imgs])]};
const[p0,sh]=await mk();let fr=[];const N=Math.round(tl.dur*FPS);if(mode=='prev')sh.forEach((t,i)=>{const e=sh[i+1]??tl.dur;fr.push(Math.round((t+(e-t)*.35)*FPS),Math.round((t+(e-t)*.85)*FPS))});else fr=[...Array(N).keys()];
const dir=mode=='prev'?'pv':'fr';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);let n=0;
const go=async p=>{while(n<fr.length){const i=n++;const d=await p.evaluate(t=>{draw(t);return M.toDataURL('image/jpeg',.94)},fr[i]/FPS);fs.writeFileSync(`${dir}/${String(mode=='prev'?i:fr[i]).padStart(5,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}};
const ps=[p0];for(let i=1;i<(+process.env.HILOS||4);i++)ps.push((await mk())[0]);await Promise.all(ps.map(go));await b.close();console.log('ok',fr.length,'planos',sh.length)})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)});
