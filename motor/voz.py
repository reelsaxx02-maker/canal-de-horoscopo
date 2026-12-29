"""Guiones -> voz + plan de planos. Uso: python voz.py <carpeta_salida> guion1.txt [guion2.txt ...]
Guion: '# TITULO|glifo|número|#color'; cada línea 'imagen opciones | sub / sub / sub'; línea vacía = pausa larga.
*palabra* va en oro; {lo que se ve|lo que se dice}."""
import sys,os,re,json,difflib,unicodedata,subprocess,numpy as np
D=os.path.dirname(os.path.abspath(__file__));SR=24000
REF="Aries. Escucha con atención. En dos mil veintisiete, Saturno camina sobre tu signo. No viene a castigarte... Viene a ponerte a prueba."
n0=lambda s:re.sub(r'[^a-z0-9ñ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','~')) if not unicodedata.combining(c)).replace('~','ñ'))
def leer(f):
    G={'id':os.path.splitext(os.path.basename(f))[0],'parr':[]};p=[]
    for l in open(f).read().split('\n')+['']:
        l=l.strip()
        if l.startswith('#'):
            a=l[1:].strip().split('|');G.update(titulo=a[0],glifo=a[1],num=a[2] if len(a)>2 else '',color=a[3] if len(a)>3 else '#8a1010',pie=a[4] if len(a)>4 else '2027');continue
        if not l:
            if p:G['parr'].append(p);p=[]
            continue
        a,b=l.split('|',1);o=a.split();op={}
        for x in o[1:]:
            k,_,v=x.partition('=');op[k]=v.replace('_',' ') if v else True
        subs=[]
        for s in re.split(r'\s/\s',b.strip()):
            v=re.sub(r'\{([^|}]*)\|([^}]*)\}',r'\1',s);d=re.sub(r'\{([^|}]*)\|([^}]*)\}',r'\2',s).replace('*','')
            subs.append({'ver':v.strip(),'dec':d.split()})
        p.append({'im':o[0],'op':op,'subs':subs})
    return G
def recorta(x):
    e=np.convolve(np.abs(x),np.ones(480)/480,'same');i=np.where(e>.008)[0];return x[max(0,i[0]-600):i[-1]+2600] if len(i) else x
def main():
    out=sys.argv[1];Gs=[leer(f) for f in sys.argv[2:]];Gs=[g for g in Gs if not os.path.exists(f'{out}/{g["id"]}/plan.json')]
    if not Gs:return
    import torch,soundfile as sf;from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(4);m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN_BASE','Qwen/Qwen3-TTS-12Hz-1.7B-Base'),device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa')
    pr=m.create_voice_clone_prompt(ref_audio=D+'/voz/narrador.mp3',ref_text=REF);from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
    def di(txt,sem):
        esp=[n0(t) for t in txt.split()];mejor=None
        for k in range(4):                       # repite si se come palabras o alarga
            torch.manual_seed(sem+k*101);w,sr=m.generate_voice_clone(text=txt,language='Spanish',voice_clone_prompt=pr,max_new_tokens=int(12*(len(esp)*.75+6)));x=recorta(np.asarray(w[0],np.float32))
            y=np.interp(np.arange(0,len(x),SR/16000),np.arange(len(x)),x).astype(np.float32)
            ws=[(n0(q.word),q.start,q.end) for s in W.transcribe(y,language='es',word_timestamps=True,beam_size=3)[0] for q in s.words]
            sm=difflib.SequenceMatcher(None,''.join(esp),''.join(a for a,_,_ in ws),autojunk=False);r=sm.ratio();lento=len(x)/SR/len(esp)
            pt=r-max(0,lento-.85)*.5
            if mejor is None or pt>mejor[0]:mejor=(pt,r,x,ws,esp)
            if r>.86 and lento<.95:break
        return mejor
    for g in Gs:
        d=f'{out}/{g["id"]}';os.makedirs(d,exist_ok=True);T=.12;A=[np.zeros(int(T*SR),np.float32)];pl=[];sb=[];inf=[]
        for i,p in enumerate(g['parr']):
            txt=' '.join(' '.join(s['dec']) for l in p for s in l['subs']);pt,r,x,ws,esp=di(txt,7+i);inf.append(round(r,2))
            # tiempo de cada palabra: anclas por letras coincidentes e interpolación
            ca=[(k,j) for k,e in enumerate(esp) for j in range(len(e))];cb=[]
            for a,s,e in ws:cb+=[s+(e-s)*j/max(1,len(a)) for j in range(len(a))]
            sm=difflib.SequenceMatcher(None,''.join(esp),''.join(a for a,_,_ in ws),autojunk=False);px=[0];py=[0.]
            for a,b,n in sm.get_matching_blocks():
                for q in range(n):
                    if n>=3 or r>.95:px.append(a+q+.001);py.append(cb[b+q])
            px.append(len(ca)+1);py.append(len(x)/SR-.1);py=list(np.maximum.accumulate(py));acc=np.cumsum([0]+[len(e) for e in esp]);t=lambda c:float(np.interp(c,px,py));k=0
            for l in p:
                k0=k
                for s in l['subs']:
                    n=len(s['dec']);sb.append([T+t(acc[k]),T+t(acc[min(k+n,len(esp))]-.5)+.12,s['ver']]);k+=n
                pl.append({'t0':T+t(acc[k0]),'t1':T+t(acc[k]-.5)+.12,'im':l['im'],**l['op']})
            A.append(x);T+=len(x)/SR;gap=.62 if i+1<len(g['parr']) else 0;A.append(np.zeros(int(gap*SR),np.float32));T+=int(gap*SR)/SR
        fin=pl[-1]['t1'];dur=max(T,fin)+1.7
        sf.write(d+'/voz.wav',np.concatenate(A+[np.zeros(int(2*SR),np.float32)]),SR)
        json.dump({k:g[k] for k in('id','titulo','glifo','num','color','pie')}|{'dur':dur,'fin':fin,'planos':pl,'subs':sb,'ajuste':inf},open(d+'/plan.json','w'),ensure_ascii=False,indent=0);print(g['id'],'%.1fs'%dur,'mín %.2f'%min(inf),inf,flush=True)
if __name__=='__main__':main()
