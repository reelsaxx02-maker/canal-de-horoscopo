import json,subprocess,numpy as np
from numpy import sin,pi,exp
SR=44100;pl=json.load(open('plan.json'));P=pl['planos'];D=pl['dur'];FIN=pl['fin'];N=int(D*SR);rg=np.random.default_rng(sum(map(ord,pl['id'])))
T=lambda d:np.arange(int(d*SR))/SR
ph=lambda f:2*pi*np.cumsum(f)/SR
def fil(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4));return np.fft.irfft(X*g,len(x))
def conv(x,ir):n=len(x)+len(ir);m=1<<int(np.ceil(np.log2(n)));return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:len(x)]
def ir(d,hi):t=T(d);r=fil(rg.normal(0,1,len(t)),90,hi)*exp(-t*6.5/d);return r/np.sqrt((r**2).sum())
nz=lambda d:rg.normal(0,.35,int(d*SR))
def env(n,a,b):x=np.arange(n)/SR;return np.minimum(1,x/a)*np.minimum(1,(n/SR-x)/b)
fx=np.zeros(N+8*SR);dry=np.zeros(N+8*SR)
def add(x,t,g=1,d=0):
    p=max(0,int(t*SR));q=min(len(x),len(fx)-p);(dry if d else fx)[p:p+q]+=x[:q]*g
def boom(f=38,d=2.6):t=T(d);return sin(ph(f+55*exp(-t*14)))*exp(-t*2.1)+fil(nz(d),30,220)*exp(-t*9)*1.6
def beat():
    t=T(.5);h=lambda k:sin(ph(46+40*exp(-t*30)))*exp(-t*13)*k;o=np.zeros(int(.8*SR));o[:len(t)]+=h(1);p=int(.27*SR);o[p:p+len(t)]+=h(.7);return o
def riser(d):t=T(d);u=t/d;return (fil(nz(d),300,4200)*u**3*.9+.22*sin(ph(90+260*u**2))*u**2)*np.minimum(1,(d-t)*60)
def tick(k):t=T(.06);return (fil(nz(.06),1800,7000)*3+sin(2*pi*(2100 if k else 1700)*t)*.4)*exp(-t*95)
def bell(f=146.8,d=6):
    t=T(d);return sum(a*sin(2*pi*f*r*t)*exp(-t*q) for r,a,q in((.5,.5,.5),(1,.7,.8),(1.19,.5,1.1),(1.5,.3,1.5),(2,.5,1.6),(2.74,.25,2.4),(4.1,.12,3.8)))*np.minimum(1,t*300)*.5
def thunder(d=4.2):t=T(d);r=np.interp(t,np.linspace(0,d,26),rg.uniform(.25,1,26));return fil(nz(d),25,320)*r*exp(-t*.95)*3.2+fil(nz(d),500,3800)*exp(-t*11)*1.3
def slam():t=T(1.6);return boom(52,1.6)*1.1+fil(nz(1.6),90,1500)*exp(-t*20)*3+fil(nz(1.6),1400,4200)*exp(-t*14)*.3
def breath(d=1.5):t=T(d);return fil(nz(d),250,1500)*np.sin(pi*t/d)**2*(1+.3*sin(2*pi*21*t))
def hooves(d):
    o=np.zeros(int(d*SR)+SR);t=0
    while t<d:
        for k,g in((0,1),(.085,.7),(.17,.9)):
            x=T(.2);s=(sin(ph(70+90*exp(-x*50)))*exp(-x*24)+fil(nz(.2),100,1200)*exp(-x*45))*g*(.35+.65*t/d);p=int((t+k)*SR);o[p:p+len(s)]+=s
        t+=.36-.1*t/d
    return o
# efectos según las marcas del guion
nx=lambda i:P[i+1]['t0'] if i+1<len(P) else FIN
add(boom(),.02,.9);add(bell(),.05,.4);kt=[0];kl=[.22];nt=0
def lat(a,b,r,g):
    t=a
    while t<b:add(beat(),t,g,1);t+=r
def niv(t,v):kt.append(max(t,kt[-1]+.02));kl.append(v)
for i,p in enumerate(P):
    t=p['t0'];d=nx(i)-t;im=p['im'].split('-')[-1];v=.5
    if p.get('trueno'):add(thunder(),t-.05,.72);add(thunder(3),t+1.1,.32);v=.95
    if p.get('corte') and not p.get('final'):add(riser(1.5),t-1.55,.42)
    if p.get('titulo') and not p.get('sub'):add(riser(.9),t-1.1,.28);add(boom(),t-.15,.8);add(bell([110,130.8,98,123.5][nt%4]),t-.13,.32);nt+=1
    if p.get('sub'):add(boom(34,3),t-.1,.7);add(bell(98),t-.05,.3);v=.75
    if p.get('golpe'):add(riser(2.2),t-2.3,.55);add(boom(30,4.5),t-.05,1.1);add(bell(73.4,7),t+.1,.45);v=1.2
    if p.get('numero'):add(boom(),t,.5);add(bell(),t+min(d*.5,1.1),.34)
    if p.get('color'):add(boom(),t+min(d*.45,.9),.5)
    if p.get('pct'):add(riser(min(d*.5,1.6)),t,.4);add(boom(34,3),t+min(d*.5,1.6),.9);add(bell(146.8),t+min(d*.5,1.6),.4);v=.8
    if p.get('signo'):add(boom(40,2),t-.1,.6);add(bell([110,130.8,146.8,98][i%4],4),t-.08,.22)
    if im=='reloj':
        q=t;k=0
        while q<t+d:add(tick(k%2),q,.34);q+=.5;k+=1
    if im=='puerta':add(slam(),p['t1']-.25,.75)
    if im in('luna','lejos'):add(breath(2.2),t-.2,.2)
    if p.get('silencio'):v=.1
    if p.get('latido'):lat(t,t+d-.1,1.0,.52);v=max(v,.75)
    if p.get('apaga'):lat(t,t+d-.4,.8,.7);add(breath(1.4),t-.1,.6);v=.12;add(riser(max(.8,d*.8)),t+d*.2,.6)
    if p.get('final'):add(boom(36,3),t-.08,1.1);add(hooves(max(.5,FIN-t)),t-.06,.6,1);add(riser(max(.6,FIN-t)),t,.6);v=1.3
    niv(t-.15,v)
add(boom(30,4),FIN+.05,1.4);add(slam(),FIN+.05,.6);add(bell(73.4,6),FIN+.07,.55);niv(FIN,.5);niv(D,.15)
# fondo: re menor muy grave con batidos y coro lejano
t=np.arange(N)/SR;dr=np.zeros(N)
for f,g in((36.7,.5),(36.95,.4),(73.4,.32),(73.9,.24),(110.2,.12),(87.3,.1)):dr+=g*sin(2*pi*f*t+rg.uniform(0,6))*(.75+.25*sin(2*pi*t*rg.uniform(.04,.11)))
ch=np.zeros(N)
for f in(146.8,174.6,220.0,293.7):
    for q in range(3):v=f*(1+.0035*(q-1));ch+=sin(2*pi*v*t+1.6*sin(2*pi*4.6*t+q)*.12+q)*(.5+.5*sin(2*pi*t*(.03+.013*q)+f))
lv=np.interp(t,kt,kl);lv=np.convolve(np.pad(lv,2205,'edge'),np.ones(4411)/4411,'valid')
wind=fil(rg.normal(0,.35,N),180,900)*(.55+.45*sin(2*pi*t*.07)*sin(2*pi*t*.19+1))
bed=dr*.5+ch*.028*lv+wind*.16*lv
fx=fx[:N];dry=dry[:N];wet=conv(fx,ir(3.4,3800));bus=fx*.62+wet*.55+dry+bed*.95*lv
v=np.frombuffer(subprocess.run('ffmpeg -v error -i voz.wav -af "highpass=f=70,equalizer=f=140:t=q:w=1:g=2,deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=8:release=160:makeup=2" -f s16le -ac 1 -ar 44100 -',shell=True,capture_output=True).stdout,np.int16)/32768
v=np.pad(v,(0,max(0,N-len(v))))[:N];v/=np.abs(v).max();vr=conv(v,ir(2.2,3000))
en=np.convolve(np.abs(v),np.ones(5000)/5000,'same');en=np.clip(en/.08,0,1);en=np.convolve(en,np.ones(7000)/7000,'same')
m=v*.92+vr*.13+np.tanh(bus*.8)*(.5-.2*en);m[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR));m=np.tanh(m*1.1)
subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 1 -i - -af "volume=6dB,alimiter=limit=0.84:level=false:attack=4:release=90" -ar 48000 -ac 2 mix.wav',shell=True,input=m.astype(np.float32).tobytes(),check=True)
