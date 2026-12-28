import json,numpy as np,subprocess
from numpy import sin,pi,exp
SR=44100;tl=json.load(open('tl.json'));W=tl['w'];D=tl['dur'];w=lambda i:W[i][1];e=lambda i:W[i][2];N=int(D*SR);rg=np.random.default_rng(4)
T=lambda d:np.arange(int(d*SR))/SR
def ph(f):return 2*pi*np.cumsum(f)/SR
def lp(x,k):
    k=max(1,int(k));return np.convolve(x,np.ones(k)/k,'same')
def noise(d):return rg.uniform(-1,1,int(d*SR))
def whoosh(d=.4):t=T(d);n=noise(d);return (lp(n,6)-lp(n,60))*np.sin(pi*t/d)**2*1.6
def pum(d=.9):t=T(d);return sin(ph(40+150*exp(-t*18)))*exp(-t*6)*1.1+lp(noise(d),14)*exp(-t*22)*1.8+.25*(sin(2*pi*523*t)+sin(2*pi*787*t)+.6*sin(2*pi*1327*t))*exp(-t*5)
def boing(d=.6):t=T(d);return sin(ph(190+130*sin(2*pi*11*t)*exp(-t*3)+120*t))*exp(-t*5)*.7
def pop(f=500):t=T(.12);return sin(ph(f+f*2*t/.12))*exp(-t*28)
def bell(f=1318,d=1):t=T(d);return (sin(2*pi*f*t)+.5*sin(2*pi*f*2.01*t)+.25*sin(2*pi*f*3.02*t))*exp(-t*5)*.5
def spark(d=1):
    o=np.zeros(int(d*SR)+SR)
    for i in range(9):b=bell(1200*2**([0,4,7,11,12,16,19,23,24][i]/12),.5)*.35;p=int(i*.055*SR);o[p:p+len(b)]+=b
    return o
def coin():a=bell(988,.12);b=bell(1319,.7);return np.concatenate([a,b])
def screech(d=.5):t=T(d);return sin(ph(1500-700*t+90*sin(2*pi*38*t)))*np.sin(pi*t/d)*.35+whoosh(d)*.3
def steps(d,r=9):
    o=np.zeros(int(d*SR)+SR)
    for i in range(int(d*r)):b=pop(170+40*(i%2))*.8;p=int(i/r*SR);o[p:p+len(b)]+=b
    return o[:int(d*SR)]
def whistle(d=.45):t=T(d);return sin(ph(2300+120*sin(2*pi*30*t)))*np.minimum(1,(d-t)*20)*np.minimum(1,t*60)*.35
def crash():
    o=np.zeros(int(1.9*SR))
    for i in range(16):
        b=lp(noise(.16),8+i%5*6)*exp(-T(.16)*24)*1.6;p=int((.42+rg.uniform(0,.55))*SR);o[p:p+len(b)]+=b
    b=pum();p=int(.55*SR);o[p:p+len(b)]+=b;return o
def fire(d=.9):t=T(d);n=noise(d);return lp(n,22)*np.minimum(1,t*9)*exp(-t*2)*2+(rg.random(len(t))>.9992)*exp(-t*2)*.8
def tick():return pop(1500)*.5
def snore(d=1):t=T(d);return lp(noise(d),30)*(.5+.5*sin(2*pi*26*t))*np.sin(pi*t/d)*2.2
def inflate(d=1.3):t=T(d);return sin(ph(240+520*(t/d)**2+25*sin(2*pi*24*t)))*np.minimum(1,t*12)*np.minimum(1,(d-t)*14)*.3
def fart(d=1.35):t=T(d);f=ph(210+170*sin(2*pi*2.2*t)-60*t);return (np.sign(sin(f))*.35+lp(noise(d),10)*.35)*(.7+.3*sin(2*pi*33*t))*np.minimum(1,(d-t)*5)*.6
fx=np.zeros(N+3*SR)
def add(x,t,g=1.):p=max(0,int(t*SR));fx[p:p+len(x)]+=x*g
add(steps(w(1),11),0,.6);add(screech(),w(1)+.05,.7);add(whoosh(),w(2)-.05,.4);add(whoosh(.35),w(6)-.1,.6);add(pum(),w(6)+.35,.55);add(boing(),w(9),.35)
add(whistle(),w(13)-.1,.35);add(steps(.8,12),w(15),.5);add(pum(1.1),e(16)+.02,1.);add(spark(),e(16)+.5,.3)
for i in(17,34,60,71,82):add(whoosh(.45),w(i)-.15,.75);add(bell(784),w(i)+.12,.35)
add(spark(),w(20),.4);add(steps(1.2,14),w(24),.6);add(whoosh(),w(24)-.3,.4)
k=0;t=w(25)
while t<w(28)-.1:add(tick(),t,.7);t+=.2
add(coin(),w(33)-.05,.6);add(pop(700),w(31),.4);add(spark(),w(33)+.1,.35)
add(whoosh(.5),w(35),.4);add(pop(),w(36),.6);add(spark(),w(39),.55);add(pop(),w(42),.5);add(inflate(1.2),w(45)+.1,.35);add(bell(1047),e(48)+.15,.5);add(boing(),w(49),.25)
add(pop(300),w(55)+.4,.8);add(bell(1568),w(57),.4);add(steps(1,18),w(58),.55);add(boing(),w(59),.4)
add(bell(1760,.9),w(63),.7);add(pop(),w(65),.3)
for i in range(8):add(tick(),w(69)+i*.07,.7)
add(crash(),e(70)+.06,.8);add(boing(),e(70)+1.05,.4)
add(fire(),w(72)+.1,.8);add(steps(w(76)-w(75),10),w(75),.6);add(snore(.9),w(76)+.05,.6);add(fire(1.2),w(78),.5);add(pum(),e(81)+.05,.8)
add(whoosh(.3),w(84),.5);add(spark(),w(85),.45);add(whoosh(.3),w(88),.5);add(spark(),w(89),.4);add(inflate(1.45),w(93)+.15,.6);add(fart(),e(98)+.08,.75);add(pop(900),w(99),.5);add(steps(.45,11),D-.45,.6)
fx=fx[:N]
# musica propia: pizzicato travieso en la menor
bpm=126;b=60/bpm;mu=np.zeros(N+2*SR);nt=lambda m:440*2**((m-69)/12)
def pl(f,d=.32,h=.5):t=T(d);return (sin(2*pi*f*t)+h*sin(4*pi*f*t)+h*.5*sin(6*pi*f*t))*exp(-t*13)*np.minimum(1,t*400)
ch=[(45,[57,60,64]),(50,[57,62,65]),(52,[56,59,64]),(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(52,[56,59,62]),(45,[57,60,64])]
mel=[76,0,72,69,0,71,72,0, 74,0,77,74,0,72,69,0, 71,0,68,71,0,74,71,0, 72,71,69,0,64,0,69,0, 72,0,77,76,0,72,69,0, 76,0,79,76,0,72,67,0, 74,0,71,68,0,71,74,0, 72,0,69,0,81,0,0,0]
def ad(x,t,g):
    p=int(t*SR)
    if p<N:mu[p:p+len(x)]+=x*g
bar=0
while bar*4*b<D:
    root,c=ch[bar%8];t0=bar*4*b
    for q in range(4):
        ad(pl(nt(root if q%2==0 else root+7),.4,.3),t0+q*b,.5)
        for m in c:ad(pl(nt(m)),t0+(q+.5)*b,.13)
        ad(lp(noise(.05),2)*exp(-T(.05)*90),t0+(q+.5)*b,.16)
        if q%2==0:tt=T(.2);ad(sin(ph(48+90*exp(-tt*35)))*exp(-tt*16),t0+q*b,.5)
    for i in range(8):
        m=mel[(bar%8)*8+i]
        if m:ad(pl(nt(m),.4,.35),t0+i*b/2,.24)
    bar+=1
mu=mu[:N]
v=np.load('voz.npy');v=np.pad(v,(0,max(0,N-len(v))))[:N];v/=np.abs(v).max()
env=lp(np.abs(v),4000);env=np.clip(env/.12,0,1);env=lp(env,6000)
fx=np.tanh(fx*.9)
m=v*.95+fx*(.42-.14*env)+mu*(.34-.17*env);f=300;m[:f]*=np.linspace(0,1,f);m[-f:]*=np.linspace(1,0,f)
m=np.tanh(m*1.15)*.95
subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 1 -i - -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 -ac 2 mix.wav',shell=True,input=m.astype(np.float32).tobytes(),check=True)
