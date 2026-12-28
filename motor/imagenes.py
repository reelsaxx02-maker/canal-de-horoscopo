import sys,os,time,json,openvino_genai as g,numpy as np
from PIL import Image
P=json.load(open('prompts.json'));os.makedirs('img',exist_ok=True)
STY=' Cinematic dark film still, near-black background, low-key chiaroscuro lighting, deep shadows, muted gold and blood red accents, drifting mist, fine detail, photorealistic, solemn ominous mood. No text.'
ks=list(P) if sys.argv[1]=='all' else sys.argv[1].split(',')
W,H,N=int(sys.argv[2]),int(sys.argv[3]),4
t=time.time();p=g.Text2ImagePipeline('k','CPU');print('carga %.0fs'%(time.time()-t),flush=True)
for k in ks:
    for sd in P[k].get('seeds',[1]):
        f=f'img/{k}_{sd}.png'
        if os.path.exists(f):continue
        t=time.time();im=p.generate(P[k]['p']+'.'+STY,width=W,height=H,num_inference_steps=N,guidance_scale=1.0,rng_seed=sd)
        Image.fromarray(np.array(im.data)[0]).save(f);print(k,sd,'%.0fs'%(time.time()-t),flush=True)
print('FIN')
