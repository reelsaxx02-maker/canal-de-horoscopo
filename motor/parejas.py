"""guiones/parejas/parejas.txt -> un guion por pareja en guiones/parejas/<a>-<b>.txt"""
import os
D=os.path.dirname(os.path.abspath(__file__))+'/../guiones/parejas/'
N=dict(aries='ARIES ♈ Aries',tauro='TAURO ♉ Tauro',geminis='GÉMINIS ♊ Géminis',cancer='CÁNCER ♋ Cáncer',leo='LEO ♌ Leo',virgo='VIRGO ♍ Virgo',libra='LIBRA ♎ Libra',escorpio='ESCORPIO ♏ Escorpio',sagitario='SAGITARIO ♐ Sagitario',capricornio='CAPRICORNIO ♑ Capricornio',acuario='ACUARIO ♒ Acuario',piscis='PISCIS ♓ Piscis')
U='cero uno dos tres cuatro cinco seis siete ocho nueve'.split();T={3:'treinta',4:'cuarenta',5:'cincuenta',6:'sesenta',7:'setenta',8:'ochenta',9:'noventa'}
num=lambda n:T[n//10]+(' y '+U[n%10] if n%10 else '')
I=[('hilo','manos','copas','rosa'),('manos','fuego','espejo','hilo'),('luna','hilo','puerta','copas'),('fuego','manos','bosque','rosa'),('amor','fuego','copas','manos'),('manos','luna','espejo','rosa')]
def main():
    for k,l in enumerate(x for x in open(D+'parejas.txt') if x.strip()):
        h,g,u,r,c,f=[x.strip() for x in l.split('::')];a,b,n=h.split();A,ga,na=N[a].split();B,gb,nb=N[b].split();i=I[(k*5+k//12)%6]
        ini=f"{a}-cara signo={A}+{ga} | *{na}.*\n"+(f"{b}-cara signo={B}+{gb} | Y *{nb}.*" if a!=b else f"{a}-perfil espejo signo={A}+{ga} | Y *{na}.*")
        fin=f.split(' / ');z=f"{b}-{'firme' if k%2 else 'accion'}"
        open(D+f'{a}-{b}.txt','w').write(f"""# {A} + {B}|{ga}{gb}||#8a1010|¿CUÁNTO PEGAN?
{ini}

{i[0]} latido | {g}

{i[1]} titulo=LO_QUE_LOS_UNE | {u}

{i[2]} titulo=LO_QUE_LOS_ROMPE | {r}

{i[3]} titulo=EL_SECRETO silencio | {c}

velas latido pct={n} | En el *amor...* / {{*{n} por ciento.*|{num(int(n))} por ciento.}}

{a}-ojo apaga | {fin[0]}
{z} corte final | {' / '.join(fin[1:])}
""")
if __name__=='__main__':main()
