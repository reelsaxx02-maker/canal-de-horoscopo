"""Rellena la cola de Buffer sin Claude. Lo lanza GitHub varias veces al día (.github/workflows/publicar.yml).
Clave: variable BUFFER_API_KEY (secreto del repositorio). Uso: python3 publicar/robot.py [ensayo]"""
import base64,json,os,subprocess,sys,tempfile,urllib.request,urllib.error
from datetime import datetime,timedelta,timezone
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import calendario as c
ORG='6b1ee98c77cc36a7485d6f58'
# Solo estos canales: los del horóscopo. Nunca los de otros proyectos del dueño.
CANALES={'6b354566ff36e1dda245e868':'tiktok','6b35462aff36e1dda245f0ef':'facebook','6b3546e6ff36e1dda2460b49':'youtube'}
TOPE=10;ENSAYO=sys.argv[1:]==['ensayo'];log=[]
def di(*a):
    t=' '.join(map(str,a));print(t);log.append(t)
def pide(url,datos,cab):
    r=urllib.request.Request(url,datos,{'Authorization':'Bearer '+os.environ['BUFFER_API_KEY'],'User-Agent':'calendario/1.0',**cab})
    try:return json.load(urllib.request.urlopen(r,timeout=300))
    except urllib.error.HTTPError as e:raise RuntimeError(f'{e.code} {e.read()[:300].decode(errors="replace")}')
def gql(q,v={}):
    r=pide('https://api.buffer.com',json.dumps(dict(query=q,variables=v)).encode(),{'Content-Type':'application/json'})
    if r.get('errors'):raise RuntimeError(json.dumps(r['errors'],ensure_ascii=False)[:400])
    return r['data']
utc=lambda s:datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(timezone.utc)
def ocupadas(canal,ahora):
    """Horas ya usadas en un canal y cuántas publicaciones esperan."""
    q='query P($i:PostsInput!){posts(input:$i,first:50){edges{node{dueAt status}}}}'
    f=dict(channelIds=[canal],status=['scheduled','sending','sent'],dueAt=dict(start=(ahora-timedelta(hours=6)).strftime('%Y-%m-%dT%H:%M:%SZ')))
    n=[e['node'] for e in gql(q,dict(i=dict(organizationId=ORG,filter=f)))['posts']['edges']]
    return {utc(x['dueAt']) for x in n if x['dueAt']},sum(x['status']=='scheduled' for x in n)
def sube(x,cache={}):
    a=x['archivo']
    if a in cache:return cache[a]
    s=os.path.join(tempfile.mkdtemp(),os.path.basename(a));por=f"{c.R}/{c.portada(x)}"
    if os.path.exists(por):subprocess.run([c.R+'/publicar/preparar.sh',f'{c.R}/{a}',por,s],check=True)
    else:s=f'{c.R}/{a}'
    b=open(s,'rb').read();e=lambda t:base64.b64encode(t.encode()).decode()
    r=pide('https://uploads.buffer.com/uploads',b,{'Tus-Resumable':'1.0.0','Content-Type':'application/offset+octet-stream','Upload-Length':str(len(b)),'Upload-Metadata':f'filename {e(os.path.basename(a))},organizationId {e(ORG)}'})
    cache[a]=r['id'];return r['id']
def publica(canal,x):
    red=CANALES[canal];m=dict(tiktok=dict(isAiGenerated=True),facebook=dict(type='reel'),youtube=dict(type='short',title=x['titulo'][:95],categoryId='24',privacy='public',madeForKids=False,isAiGenerated=True))[red]
    i=dict(channelId=canal,text=x['texto'],schedulingType='automatic',mode='customScheduled',dueAt=utc(x['hora']).strftime('%Y-%m-%dT%H:%M:%S.000Z'),assets=[dict(video=dict(id=sube(x)))],metadata={red:m})
    r=gql('mutation C($i:CreatePostInput!){createPost(input:$i){__typename ... on PostActionSuccess{post{id}} ... on MutationError{message}}}',dict(i=i))['createPost']
    if 'post' not in r:raise RuntimeError(r.get('message') or r['__typename'])
def main():
    ahora=datetime.now(timezone.utc);toca=[x for x in c.reparte(2.5) if x['archivo'] and x['existe']]
    vivos={n['id'] for n in gql('query K($o:OrganizationId!){channels(input:{organizationId:$o}){id}}',dict(o=ORG))['channels']};mal=0
    for canal,red in CANALES.items():
        if canal not in vivos:di(red,'no está conectado');mal+=red!='youtube';continue
        try:ya,cola=ocupadas(canal,ahora)
        except Exception as e:di(red,'no se pudo leer:',e);mal+=1;continue
        n=0;fallos=0
        for x in toca:
            if utc(x['hora']) in ya:continue
            if cola>=TOPE:break
            if ENSAYO:di('ensayo',red,x['hora'],x['archivo']);cola+=1;continue
            try:publica(canal,x);cola+=1;n+=1
            except Exception as e:
                fallos+=1;di(red,x['hora'][:16],'falló:',e)
                if fallos>1 or red=='youtube':break
        di(red,f'añadidos {n}, en espera {cola}');mal+=fallos>0 and red!='youtube'
    open(c.R+'/publicar/ultimo.txt','w').write(ahora.astimezone(c.Z).strftime('%Y-%m-%d %H:%M Nueva York\n')+'\n'.join(log)+'\n')
    return mal
if __name__=='__main__':sys.exit(1 if main() else 0)
