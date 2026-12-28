import json,subprocess,numpy as np
from numpy import sin,pi,exp
SR=44100;tl=json.load(open('tl.json'));W=tl['w'];D=tl['dur'];w=lambda i:W[i][1];e=lambda i:W[i][2];N=int(D*SR);rg=np.random.default_rng(3)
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
# golpes al cambiar de tema
add(boom(),.02,.9);add(bell(),.05,.4)
add(boom(34,3),w(4)-.25,.6);add(riser(1.6),w(20)-1.75,.45);add(thunder(),w(20)-.12,.75);add(thunder(3),w(20)+1.0,.4)
for i in(25,42,60,74):add(riser(.9),w(i)-1.2,.28);add(boom(),w(i)-.3,.8);add(bell(110 if i!=42 else 130.8),w(i)-.28,.33)
t=w(25);k=0
while t<w(42)-.5:add(tick(k%2),t,.32,0);t+=.5;k+=1
add(breath(),w(44)-.1,.28);add(boom(44,2),w(50),.35)
add(slam(),e(65)-.27,1.0);add(slam(),w(68)+.1,.22);add(riser(1.4),w(69)-1.5,.35);add(bell(220,5),w(69)-.1,.22)
add(riser(2.6),w(81)-2.75,.6);add(boom(30,4.5),w(81)-.12,1.15);add(bell(73.4,7),w(84),.5)
add(breath(1.2),w(92)-.5,.55);add(boom(),w(96)-.2,.55);add(bell(146.8),w(99)-.05,.35);add(boom(),w(103)-.05,.5)
add(boom(34,3),w(106)-.1,.4);add(boom(36,3),w(110)-.15,.6);add(thunder(3.6),w(113)+1.2,.4)
add(breath(1.4),w(120)-.3,.7);d=w(121)-w(120)-.4;add(riser(d+.3),w(120)+.05,.75);add(hooves(e(122)-w(121)+.05),w(121)-.08,.85,1);add(riser(1.3),w(121)-.08,.6)
add(boom(30,4),e(122)-.12,1.5);add(slam(),e(122)-.12,.8);add(bell(73.4,6),e(122)-.1,.6)
# latido: empieza con la prueba, con el eclipse y antes del final
for a,b,r,g in((w(16),w(25)-.6,1.05,.5),(w(44),w(59),1.25,.36),(w(74)+.6,w(81)-.3,.95,.55),(w(104),w(113),1.1,.5),(w(113),w(121)-.2,.82,.75)):
    t=a
    while t<b:add(beat(),t,g,1);t+=r
# fondo: re menor muy grave con batidos y coro lejano
t=np.arange(N)/SR;dr=np.zeros(N)
for f,g in((36.7,.5),(36.95,.4),(73.4,.32),(73.9,.24),(110.2,.12),(87.3,.1)):dr+=g*sin(2*pi*f*t+rg.uniform(0,6))*(.75+.25*sin(2*pi*t*rg.uniform(.04,.11)))
ch=np.zeros(N)
for f in(146.8,174.6,220.0,293.7):
    for q in range(3):v=f*(1+.0035*(q-1));ch+=sin(2*pi*v*t+1.6*sin(2*pi*4.6*t+q)*.12+q)*(.5+.5*sin(2*pi*t*(.03+.013*q)+f))
lv=np.interp(t,[0,3,w(20)-.2,w(20),w(25),w(42),w(49),w(50),w(60),w(74),w(81)-.2,w(81),w(88),w(104),w(113),w(120)-.2,w(120)+.2,w(121)-.1,w(121),e(122),D],[.2,.45,.5,1,.4,.55,.5,.12,.5,.7,1.1,1.3,.6,.5,.9,1,.1,.25,1.3,.5,.2])
wind=fil(rg.normal(0,.35,N),180,900)*(.55+.45*sin(2*pi*t*.07)*sin(2*pi*t*.19+1))
bed=dr*.5+ch*.028*lv+wind*.16*lv
fx=fx[:N];dry=dry[:N];wet=conv(fx,ir(3.4,3800));bus=fx*.62+wet*.55+dry+bed*.95*lv
v=np.frombuffer(subprocess.run('ffmpeg -v error -i voz.mp3 -af "highpass=f=70,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=160:makeup=2" -f s16le -ac 1 -ar 44100 -',shell=True,capture_output=True).stdout,np.int16)/32768
v=np.pad(v,(0,max(0,N-len(v))))[:N];v/=np.abs(v).max();vr=conv(v,ir(2.2,3000))
en=np.convolve(np.abs(v),np.ones(5000)/5000,'same');en=np.clip(en/.08,0,1);en=np.convolve(en,np.ones(7000)/7000,'same')
m=v*.92+vr*.13+np.tanh(bus*.8)*(.5-.2*en);m[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR));m=np.tanh(m*1.1)
subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 1 -i - -af "volume=6.5dB,alimiter=limit=0.84:level=false:attack=4:release=90" -ar 48000 -ac 2 mix.wav',shell=True,input=m.astype(np.float32).tobytes(),check=True)
