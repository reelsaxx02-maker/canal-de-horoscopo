import json,subprocess,numpy as np
SR=44100
w=json.load(open('words.json'))
raw=np.frombuffer(subprocess.run('ffmpeg -v error -i voz.mp3 -f s16le -ac 1 -ar 44100 -',shell=True,capture_output=True).stdout,np.int16)/32768
gap={1:.35,11:.15,16:1.25,17:.25,24:.9,27:.8,33:.9,34:.25,41:.7,48:.8,57:.35,59:1.2,60:.2,65:.25,70:1.5,71:.2,74:.25,76:.55,81:1.0,85:.25,89:.35,92:.1,93:1.2,98:1.5}
out=[];pos=0;off=0;W=[]
for i,(a,s,e) in enumerate(w):
    W.append([a,s+off,e+off])
    if i in gap:
        c=(e+w[i+1][1])/2; lo,hi=int(max(e-.02,0)*SR),int(w[i+1][1]*SR)
        if hi-lo>900: # punto mas silencioso
            n=440;k=min(range(lo,hi-n,110),key=lambda q:np.abs(raw[q:q+n]).sum());c=(k+n/2)/SR
        q=int(c*SR);seg=raw[pos:q].copy();f=min(300,len(seg));seg[-f:]*=np.linspace(1,0,f);seg[:200]*=np.linspace(0,1,200)
        out+=[seg,np.zeros(int(gap[i]*SR))];pos=q;off+=int(gap[i]*SR)/SR
out.append(raw[pos:]);v=np.concatenate(out)
end=W[-1][2]+.12; v=v[:int(end*SR)]
np.save('voz.npy',v);json.dump({'w':W,'dur':end},open('tl.json','w'),ensure_ascii=False);print(end)
