"""Qué se publica y cuándo (hora de Nueva York). Uso: python3 publicar/calendario.py [días]
Imprime en JSON los vídeos que tocan desde ahora hasta dentro de [días] (2 por defecto), ya con texto, título de YouTube y enlace."""
import json,os,random,sys
from datetime import date,datetime,timedelta
from zoneinfo import ZoneInfo
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));Z=ZoneInfo('America/New_York')
URL='https://raw.githubusercontent.com/reelsaxx02-maker/canal-de-horoscopo/main/'
S=dict(aries='Aries',tauro='Tauro',geminis='Géminis',cancer='Cáncer',leo='Leo',virgo='Virgo',libra='Libra',escorpio='Escorpio',sagitario='Sagitario',capricornio='Capricornio',acuario='Acuario',piscis='Piscis')
M='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
INICIO=date(2026,12,30)
GANCHO=dict(aries='Saturno camina sobre tu signo',tauro='hay alguien detrás de tu puerta',geminis='uno de los dos está mintiendo',cancer='llevas demasiado tiempo aguantando',leo='el Sol se apaga en tu signo',virgo='lo que esperas ya viene en camino',libra='alguien va a ponerte a elegir',escorpio='lo que ocultas ya no cabe',sagitario='tu flecha ya está en el aire',capricornio='has subido solo, y se nota',acuario='ya no eres quien eras',piscis='lo más pesado ya pasó')
CIERRE=['Etiqueta a esa persona.','¿Conoces una pareja así?','Envíaselo a quien tú sabes.','¿Acertó con ustedes?']

def parejas():
    """Orden fijo; una pareja no comparte signo con la anterior si se puede evitar."""
    ya=['escorpio-piscis','aries-sagitario','cancer-acuario','tauro-capricornio']
    q=sorted(d for d in os.listdir(R+'/videos/parejas') if d not in ya);random.Random(12).shuffle(q)
    while q:
        u=set(ya[-1].split('-'));p=next((x for x in q if not u&set(x.split('-'))),q[0]);q.remove(p);ya.append(p)
    return ya
def p_pareja(k):
    i=k;a,b=k.split('-');A,B=S[a],S[b]
    t=f'{A} y {B}: ¿cuánto pegan en el amor?'
    c=CIERRE[sum(map(ord,i))%4]
    h=f'#{a} #{b} #compatibilidad #amor #zodiaco' if a!=b else f'#{a} #compatibilidad #amor #zodiaco #signos'
    return dict(tipo='pareja',archivo=f'videos/parejas/{k}/{k}.mp4',titulo=t,texto=f'{t} Lo que los une, lo que los rompe y su secreto. {c}\n\n{h}')
def p_signo(s):
    f='signos/aries-2027/aries-2027.mp4' if s=='aries' else f'videos/2027/{s}/{s}.mp4'
    return dict(tipo='signo',archivo=f,titulo=f'{S[s]} 2027: {GANCHO[s]}',texto=f'{S[s]} en 2027: {GANCHO[s]}. Fortuna, amor y la fecha que debes marcar. Envíaselo a un {S[s]}.\n\n#{s} #horoscopo2027 #zodiaco #signos #astrologia')
def p_diario(d):
    e=f'{d.day} de {M[d.month-1]}'
    return dict(tipo='diario',archivo=f'videos/diario/{d}/{d}.mp4',titulo=f'Horóscopo de hoy, {e}: los 12 signos',texto=f'Horóscopo de hoy, {e}. Los 12 signos. Busca el tuyo y escucha hasta el final. ¿Qué signo eres?\n\n#horoscopo #horoscopodehoy #signos #zodiaco #astrologia')
def reserva():
    """videos/reserva/<nombre>/ficha.json con titulo, texto y signo: vídeos nuevos, en orden de creación (nombre AAAA-MM-DD-n-tema)."""
    D=R+'/videos/reserva';o=[]
    for n in sorted(os.listdir(D)) if os.path.isdir(D) else []:
        if os.path.exists(f'{D}/{n}/ficha.json') and os.path.exists(f'{D}/{n}/{n}.mp4'):o.append(dict(tipo='reserva',archivo=f'videos/reserva/{n}/{n}.mp4',**json.load(open(f'{D}/{n}/ficha.json'))))
    return o
def portada(x):
    """Ruta de la portada de un vídeo del calendario."""
    return 'portadas/'+dict(signo='signos',pareja='parejas',diario='diario',reserva='reserva')[x['tipo']]+'/'+os.path.basename(x['archivo'])[:-4]+'.jpg'
def datos_portadas(filtro=''):
    o=[]
    for s in S:o.append(dict(tipo='signo',a=s,A=S[s].upper(),sello='2027',gancho=GANCHO[s][0].upper()+GANCHO[s][1:]+'.',salida=portada(p_signo(s))))
    for k in parejas():
        a,b=k.split('-');o.append(dict(tipo='pareja',a=a,b=b,A=S[a].upper(),B=S[b].upper(),salida=portada(p_pareja(k))))
    for f in sorted(os.listdir(R+'/guiones/diario')):
        d=date.fromisoformat(f[:-4]);o.append(dict(tipo='diario',dia=str(d.day),mes=M[d.month-1].upper(),salida=portada(p_diario(d))))
    for x in reserva():
        if x.get('signo'):o.append(dict(tipo='reserva',a=x['signo'],A=S[x['signo']].upper(),gancho=x['titulo'].split(':')[-1].strip(),salida=portada(x)))
    return [x for x in o if filtro in x['salida']]
HORAS=(7,9,11,14,16,18,21)
def orden(d):
    """Los 12 signos empezando cada día por uno distinto (en 12 días todos han sido el primero)."""
    k=list(S);i=d.toordinal()*5%12;return k[i:]+k[:i]
REG=R+'/publicar/programado.json'
def fijos():
    """Lo ya repartido: {hora: archivo}. Lo escribe este programa; así un vídeo nuevo no mueve ni repite lo anterior."""
    return json.load(open(REG)) if os.path.exists(REG) else {}
def ficha(a):
    n=os.path.basename(a)[:-4]
    if '/parejas/' in a:return p_pareja(n)
    if '/diario/' in a:return p_diario(date.fromisoformat(n))
    if '/reserva/' in a:return next(x for x in reserva() if x['archivo']==a)
    return p_signo(n.split('-')[0])
def calendario(hasta):
    """REGLAS DEL DUEÑO: 7 al día, el horóscopo del día (7:00) y otros 6. Primero los 12 signos, de uno en uno (dos días);
    cuando están los 12, un día de parejas (6); y se vuelve a empezar.
    La fecha que se ve en el vídeo es la del día en que se publica: el diario solo sale en su propia fecha.
    Los de los signos 2027 dicen el año: solo salen en enero de 2027. Parejas y reserva no llevan fecha.
    Si a un signo no le queda vídeo nuevo, sale una pareja con ese signo; si no quedan parejas, se repite uno suyo de hace 5 días o más o lo más antiguo."""
    Y=fijos();u=set(Y.values());libre=lambda L:[x for x in L if x['archivo'] not in u]
    P=libre(p_pareja(x) for x in parejas());G={s:libre([p_signo(s)]) for s in S};V={s:libre(x for x in reserva() if x['signo']==s) for s in S};o=[];d=INICIO
    def ultimos():
        """Última vez que sale cada vídeo sin fecha antes de la hora k."""
        return {a:q for q,a in sorted(list(Y.items())+[(z['hora'],z['archivo']) for z in o]) if ('/parejas/' in a or '/reserva/' in a) and q<k}
    def toca(s):
        if G[s] and (d.year,d.month)==(2027,1):return G[s].pop()
        if V[s]:return V[s].pop(0)
        for x in P:
            if s in os.path.basename(x['archivo'])[:-4].split('-'):P.remove(x);return x
        if P:return P.pop(0)
        uso=ultimos()
        L=[a for a in uso if '/reserva/' in a and ficha(a)['signo']==s and datetime.fromisoformat(k)-datetime.fromisoformat(uso[a])>=timedelta(5)]
        if L:return dict(ficha(min(L,key=uso.get)),repetido=True)
        return pareja()
    def pareja():
        if P:return P.pop(0)
        uso=ultimos();return dict(ficha(min(uso,key=uso.get)),repetido=True)
    while d<=hasta:
        c=(d-date(2027,1,1)).days%3;B=list(S)[6*(c==1):][:6]  # 0: Aries a Virgo; 1: Libra a Piscis; 2: parejas
        T=[s for s in orden(d) if s in B]
        for h in HORAS:
            k=datetime(d.year,d.month,d.day,h,tzinfo=Z).isoformat()
            if k in Y:x=ficha(Y[k])
            elif d<date(2027,1,1):continue
            elif h==7:
                x=p_diario(d)
                # si a 10 horas de salir no está hecho, su hueco es para uno sin fecha
                if datetime.fromisoformat(k)-datetime.now(Z)<timedelta(hours=10) and not os.path.exists(f"{R}/{x['archivo']}"):x=toca(orden(d)[0])
            else:x=pareja() if c==2 else toca(T[HORAS.index(h)-1])
            o.append(dict(hora=k,**x))
        d+=timedelta(1)
    return o
def reparte(n):
    """Lo que toca desde ahora hasta dentro de n días. Si n<=3 lo deja apuntado en programado.json."""
    a=datetime.now(Z);r=[x for x in calendario((a+timedelta(n)).date()) if a+timedelta(minutes=10)<datetime.fromisoformat(x['hora'])<=a+timedelta(n)]
    for x in r:x['url']=URL+x['archivo'];x['portada']=portada(x);x['existe']=os.path.exists(f"{R}/{x['archivo']}")
    if n<=3:
        Y=fijos();Y.update({x['hora']:x['archivo'] for x in r if x['existe']});json.dump(dict(sorted(Y.items())),open(REG,'w'),indent=0)
    return r
if __name__=='__main__':
    if sys.argv[1:2]==['portadas']:print(json.dumps(datos_portadas(sys.argv[2] if len(sys.argv)>2 else ''),ensure_ascii=False));sys.exit()
    if sys.argv[1:2]==['orden']:print(*orden(date.fromisoformat(sys.argv[2])));sys.exit()
    n=float(sys.argv[1]) if len(sys.argv)>1 else 2;a=datetime.now(Z);r=reparte(n)
    libres=sum(1 for x in calendario(a.date()+timedelta(60)) if x['tipo']!='diario' and not x.get('repetido') and datetime.fromisoformat(x['hora'])>a)
    print(json.dumps(dict(ahora=a.isoformat(timespec='seconds'),dias_de_reserva=round(libres/6,1),publicaciones=r),ensure_ascii=False,indent=1))
