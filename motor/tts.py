import json,os,urllib.request,urllib.error,base64
A='https://api.elevenlabs.io'
def post(p,b):
    r=urllib.request.Request(A+p,json.dumps(b).encode(),{'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','dummy'),'Content-Type':'application/json'})
    try: return urllib.request.urlopen(r,timeout=100).read()
    except urllib.error.HTTPError as e: return b'ERR '+e.read()[:400]
T=open('guion.txt').read().strip()
def voz():
    r=post('/v1/text-to-speech/U9TSK9KHMlMU2qkeXlQP/with-timestamps?output_format=mp3_44100_128',{'text':T,'model_id':'eleven_multilingual_v2','language_code':'es','seed':7,'voice_settings':{'stability':.4,'similarity_boost':.8,'style':.35,'speed':1.1}})
    if r[:3]==b'ERR': return print(r)
    d=json.loads(r);open('voz.mp3','wb').write(base64.b64decode(d['audio_base64']));al=d['alignment'];w=[];c=''
    for ch,s,e in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
        if ch.isspace():
            if c:w.append([c,st,en]);c=''
        else:
            if not c: st=s
            c+=ch;en=e
    if c:w.append([c,st,en])
    json.dump(w,open('words.json','w'),ensure_ascii=False);print(len(w),w[-1]);print(' '.join(f'{i}:{a}@{s:.2f}' for i,(a,s,e) in enumerate(w)))
voz()
