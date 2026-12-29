"""Imágenes con FLUX.2 klein 4B en CPU. Uso: python imagenes.py <carpeta_modelo> clave1,clave2,...
Lee biblioteca/prompts.json y deja biblioteca/<clave>.jpg. Salta las que ya existen."""
import sys,os,time,json,openvino_genai as g,numpy as np
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__))+'/../biblioteca/';P=json.load(open(B+'prompts.json'))
STY=' Cinematic dark film still, near-black background, low-key chiaroscuro lighting, deep shadows, muted gold and blood red accents, drifting mist, fine detail, photorealistic, solemn ominous mood. No text.'
ks=[k for k in (P if sys.argv[2]=='todas' else sys.argv[2].split(',')) if not os.path.exists(B+k+'.jpg')]
if ks:
    p=g.Text2ImagePipeline(sys.argv[1],'CPU')
    for k in ks:
        t=time.time();im=p.generate(P[k]['p']+'.'+STY,width=720,height=1280,num_inference_steps=4,guidance_scale=1.0,rng_seed=P[k].get('s',1));Image.fromarray(np.array(im.data)[0]).save(B+k+'.jpg',quality=94);print(k,'%.0fs'%(time.time()-t),flush=True)
