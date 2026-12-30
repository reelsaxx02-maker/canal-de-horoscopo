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
    """videos/reserva/<nombre>/ficha.json con titulo y texto: vídeos nuevos, en orden de creación (nombre AAAA-MM-DD-n-tema)."""
    D=R+'/videos/reserva';o=[]
    for n in sorted(os.listdir(D)) if os.path.isdir(D) else []:
        if os.path.exists(f'{D}/{n}/ficha.json'):o.append(dict(tipo='reserva',archivo=f'videos/reserva/{n}/{n}.mp4',**json.load(open(f'{D}/{n}/ficha.json'))))
    return o
def calendario(hasta):
    P=[p_pareja(x) for x in parejas()];G=[p_signo(x) for x in S];V=reserva();o=[];d=INICIO
    while d<=hasta:
        for h in (7,11,14,18,21):
            if d==INICIO and h in(7,11):continue
            if h==7 or(d==INICIO and h==14):x=p_diario(d)
            elif h==18 and G:x=G.pop(0)
            elif P:x=P.pop(0)
            elif V:x=V.pop(0)
            else:x=dict(tipo='FALTA',archivo='',titulo='',texto='')
            o.append(dict(hora=datetime(d.year,d.month,d.day,h,tzinfo=Z).isoformat(),**x))
        d+=timedelta(1)
    return o
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 2;a=datetime.now(Z)
    r=[x for x in calendario((a+timedelta(n)).date()) if a+timedelta(minutes=5)<datetime.fromisoformat(x['hora'])<=a+timedelta(n)]
    for x in r:
        if x['archivo']:x['url']=URL+x['archivo'];x['existe']=os.path.exists(f"{R}/{x['archivo']}")
    libres=sum(1 for x in calendario(a.date()+timedelta(60)) if x['tipo'] in('pareja','signo','reserva') and datetime.fromisoformat(x['hora'])>a)
    print(json.dumps(dict(ahora=a.isoformat(timespec='seconds'),dias_de_reserva=round(libres/4,1),publicaciones=r),ensure_ascii=False,indent=1))
