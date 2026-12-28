const{chromium}=require('playwright'),fs=require('fs');const FPS=30,mode=process.argv[2];
(async()=>{const tl=JSON.parse(fs.readFileSync('tl.json')),N=Math.round(tl.dur*FPS),font=fs.readFileSync(__dirname+'/fuentes/nunito-latin-900-normal.woff2').toString('base64');
const html=`<style>@font-face{font-family:Nun;font-weight:900;src:url(data:font/woff2;base64,${font})}</style><canvas id=m width=1080 height=1920></canvas><script>${fs.readFileSync(__dirname+'/eng.js')}\n${fs.readFileSync('scenes.js')}</script>`;
let fr;const b=await chromium.launch();const mkp=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(html);const s=await p.evaluate(x=>init(x),tl);return[p,s]};
const[p0,sh]=await mkp();fs.writeFileSync('shots.json',JSON.stringify(sh));
if(mode=='prev'){fr=[];sh.forEach((t,i)=>{const e=i+1<sh.length?sh[i+1]:tl.dur;fr.push(Math.round((t+(e-t)*.35)*FPS),Math.round((t+(e-t)*.85)*FPS))})}else fr=[...Array(N).keys()];
const dir=mode=='prev'?'pv':'fr';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);let n=0;
const go=async p=>{while(n<fr.length){const i=n++;const d=await p.evaluate(t=>{draw(t);return M.toDataURL('image/jpeg',.93)},fr[i]/FPS);fs.writeFileSync(`${dir}/${String(mode=='prev'?i:fr[i]).padStart(5,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}};
const ps=[p0];for(let i=1;i<4;i++)ps.push((await mkp())[0]);await Promise.all(ps.map(go));await b.close();console.log('ok',fr.length,'planos',sh.length)})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)});
