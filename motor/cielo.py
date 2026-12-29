"""Cielo real de un día. Uso: python cielo.py AAAA-MM-DD   (requiere: pip install ephem). Calcula a las 12:00 UTC."""
import ephem,math,sys
Z='Aries Tauro Géminis Cáncer Leo Virgo Libra Escorpio Sagitario Capricornio Acuario Piscis'.split()
B=dict(Sol=ephem.Sun,Luna=ephem.Moon,Mercurio=ephem.Mercury,Venus=ephem.Venus,Marte=ephem.Mars,Júpiter=ephem.Jupiter,Saturno=ephem.Saturn,Urano=ephem.Uranus,Neptuno=ephem.Neptune,Plutón=ephem.Pluto)
CASA={1:'tú, tu cuerpo, tu imagen',2:'dinero propio, valor',3:'conversaciones, mensajes, hermanos',4:'casa, familia, raíces',5:'romance, placer, creatividad',6:'trabajo diario, orden, hábitos',7:'pareja, socios, acuerdos',8:'secretos, confianza, dinero compartido',9:'viajes, estudios, fe',10:'carrera, meta, reputación',11:'amigos, grupos, planes',12:'descanso, soledad, lo oculto'}
ASP={0:'conjunción (se unen)',60:'sextil (ayuda)',90:'cuadratura (tensión)',120:'trígono (fluye)',180:'oposición (enfrentados)'}
def lon(n,d):
    b=B[n]();b.compute(d,epoch=d);return math.degrees(ephem.Ecliptic(ephem.Equatorial(b.g_ra,b.g_dec,epoch=d),epoch=d).lon)%360
def main(f):
    d=ephem.Date(f.replace('-','/')+' 12:00');L={n:lon(n,d) for n in B}
    print('CIELO DEL',f)
    for n in B:
        r=((lon(n,d+.5)-lon(n,d-.5)+180)%360-180)<0
        a,b=int(lon(n,d-.5)//30),int(lon(n,d+.5)//30);print(f'- {n}: {Z[int(L[n]//30)]} {L[n]%30:.0f}°'+(' RETRÓGRADO' if r else '')+(f' (hoy pasa de {Z[a]} a {Z[b]})' if a!=b else ''))
    f0=(L['Luna']-L['Sol'])%360;print('- Fase de la Luna:',['nueva','creciente','cuarto creciente','gibosa creciente','llena','gibosa menguante','cuarto menguante','menguante'][int((f0+22.5)//45)%8],f'({(1-math.cos(math.radians(f0)))*50:.0f}% iluminada)')
    print('ASPECTOS DEL DÍA (los más exactos mandan)');N=list(B);o=[]
    for i,a in enumerate(N):
        for b in N[i+1:]:
            s=abs((L[a]-L[b]+180)%360-180)
            for g,t in ASP.items():
                if abs(s-g)<(6 if a=='Luna' else 2.5):o.append((abs(s-g),f'- {a} y {b}: {t}, a {abs(s-g):.1f}°'))
    print('\n'.join(x for _,x in sorted(o)[:9]));print('QUÉ TOCA EN CADA SIGNO')
    for i,z in enumerate(Z):
        h=lambda n:int((L[n]//30-i)%12)+1;print(f'- {z}: Luna en casa {h("Luna")} ({CASA[h("Luna")]}); '+'; '.join(f'{n} casa {h(n)}' for n in('Sol','Mercurio','Venus','Marte')))
if __name__=='__main__':main(sys.argv[1])
