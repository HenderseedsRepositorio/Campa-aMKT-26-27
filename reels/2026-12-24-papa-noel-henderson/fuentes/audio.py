import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;D=19.0;N=int(SR*D);L=np.zeros(N+SR*4);Rr=np.zeros(N+SR*4);rev=np.zeros(N+SR*4);rg=np.random.default_rng(24)
f0=lambda m:440*2**((m-69)/12)
def put(x,t,g=1,pan=0,rv=.25):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:len(L)-i];a=(pan+1)*np.pi/4;L[i:i+len(x)]+=x*g*np.cos(a)*1.3;Rr[i:i+len(x)]+=x*g*np.sin(a)*1.3;rev[i:i+len(x)]+=x*g*rv
def T(d):return np.arange(int(d*SR))/SR
def cel(m,d=1.6,b=1):   # celesta / caja de musica
    t=T(d);f=f0(m);x=sum(a*np.sin(2*np.pi*f*k*t+p)*np.exp(-t*q) for k,a,q,p in((1,1,3.2,0),(2,.32*b,5,.3),(3.01,.20*b,8,.7),(4.02,.22*b,11,1),(8.1,.07*b,26,0)))
    x*=np.minimum(1,t/.002);x[-600:]*=np.linspace(1,0,600);return x
def pizz(m,d=.5):
    t=T(d);f=f0(m);x=sum(np.sin(2*np.pi*f*k*t)/k**1.3*np.exp(-t*(6+3*k)) for k in range(1,9));return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.05)
def strg(m,d,att=.25,rel=.5,cut=2600):
    t=T(d+rel);x=np.zeros(len(t))
    for det in(-.09,-.03,.04,.1):
        f=f0(m+det);v=1+.0025*np.sin(2*np.pi*5.1*t+rg.random()*6);ph=2*np.pi*np.cumsum(f*v)/SR+rg.random()*6
        for k in range(1,14):
            if f*k<7000:x+=np.sin(k*ph)/k
    x=sosfilt(butter(2,cut,fs=SR,output='sos'),x);e=np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d+rel-t)/rel));return x*e*.16
def horn(m,d):
    t=T(d+.15);f=f0(m);x=sum(np.sin(2*np.pi*f*k*t)*a for k,a in((1,1),(2,.55),(3,.3),(4,.13),(5,.06)));e=np.minimum(1,t/.05)*np.minimum(1,(d+.15-t)/.15);return x*e*(.75+.25*np.exp(-t*4))
JR=[(f,rg.random()*6,.6+rg.random()*.8) for f in(4180,4730,5290,5870,6410,7150,7930,8820,9600)]
def jing(g=1):    # cascabeles
    t=T(.32);x=np.zeros(len(t))
    for k in range(4):
        dt=int(SR*(rg.random()*.022+k*.008));y=sum(a*np.sin(2*np.pi*f*(1+.004*rg.standard_normal())*t+p)*np.exp(-t*(16+9*rg.random())) for f,p,a in JR);x[dt:]+=y[:len(x)-dt]*(.5+.5*rg.random())
    n=sosfilt(butter(2,5000,'high',fs=SR,output='sos'),rg.standard_normal(len(t)))*np.exp(-t*38);return (x*.05+n*.05)*g*np.minimum(1,t/.001)
def noise(d,lo,hi,env):
    x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.standard_normal(int(d*SR)));return x*env(np.linspace(0,1,len(x)))
B=(12.35-2.75)/7;q=B/4;t0=2.75
# --- viento y paso del trineo
put(noise(4.2,250,1400,lambda u:np.sin(np.pi*u)**1.5),0,.20,-.1);put(noise(7.6,300,2200,lambda u:np.sin(np.pi*np.minimum(1,u*1.1))**.8*(.7+.3*np.sin(u*30))),2.8,.10,.1)
put(noise(1.3,400,5200,lambda u:np.where(u<.62,(u/.62)**3,((1-u)/.38)**2)),2.0,.42);put(noise(.9,400,4800,lambda u:np.where(u<.6,(u/.6)**3,((1-u)/.4)**2)),9.62,.30)
put(noise(1.9,300,2600,lambda u:np.where(u<.8,(u/.8)**2.2,((1-u)/.2)**1.5)),10.7,.22,-.3)
# --- intro
for m,g in((48,.9),(55,.7),(64,.6),(67,.55),(74,.35)):put(strg(m,2.9,.7,.5,1800),0,.30*g,(m-60)/40,.5)
for i,m in enumerate((79,84,88,91)):put(cel(m,2.2),.15+i*q*1.0,.20,.3-.2*i,.6)
for i,m in enumerate((88,86,84)):put(cel(m,2),1.5+i*q,.15,-.2,.6)
for i in range(8):put(jing(),i*q,.16+.04*i,(-1)**i*.35,.2)
# --- Jingle Bells (J. Pierpont, 1857, dominio publico)
E,F,G,C5,Dd=76,77,79,84,74;C=72
mel=[[(0,E,1),(1,E,1),(2,E,2)],[(0,E,1),(1,E,1),(2,E,2)],[(0,E,1),(1,G,1),(2,C,1.5),(3.5,Dd,.5)],[(0,E,4)],[(0,F,1),(1,F,1),(2,F,1.5),(3.5,F,.5)],[(0,F,1),(1,E,1),(2,E,1.5),(3.5,E,.5)],[(0,G,1),(1,G,1),(2,F,1),(3,Dd,1)],[(0,C,4)]]
ch=[(48,(60,64,67)),(48,(60,64,67)),(45,(60,64,69)),(48,(60,64,67)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,65,67)),(48,(60,64,67))]
for b in range(7):
    tb=t0+b*B;bs,cs=ch[b]
    for p,m,d in mel[b]:
        put(cel(m+12,1.5),tb+p*q,.33,.15,.35);put(cel(m,1.5,.6),tb+p*q,.26,-.1,.3)
        if b>=3:put(horn(m-12,d*q*.92),tb+p*q,.115,-.25,.4)
        if b>=4:put(strg(m,d*q*.9,.05,.15,3500),tb+p*q,.24,.3,.4)
    for k in range(4):
        put(pizz(bs-12+(7 if k==2 and bs!=43 else 0) if k%2==0 else bs),tb+k*q,.44 if k%2==0 else 0,0,.12)
        if k%2:[put(pizz(m,.3),tb+k*q,.13,(-1)**j*.4,.25) for j,m in enumerate(cs)]
        put(jing(),tb+k*q,.40 if k%2==0 else .30,.3*(-1)**k,.15);put(jing(),tb+(k+.5)*q,.17,-.2,.15)
    for m in cs:put(strg(m,B,.12,.25,2200 if b<4 else 3000),tb,.12+.025*b,(m-64)/12,.4)
    t=T(.35);put(np.sin(2*np.pi*(52*t+22*(1-np.exp(-t*28))/28))*np.exp(-t*11),tb,.42 if b else .75,0,.05)
for i in range(14):put(cel(72+[0,2,4,5,7,9,11,12,14,16,17,19,21,23][i],1),t0+6*B+(B/14)*i+.02,.05+.006*i,-.6+.09*i,.5)
# --- aterriza: acorde + campanita + golpe suave
A=12.35;t=T(1.2);put(np.sin(2*np.pi*(46*t+30*(1-np.exp(-t*22))/22))*np.exp(-t*5),A,.95,0,.15);put(noise(.7,200,2500,lambda u:(1-u)**4),A,.24)
for m in(48,55,60,64,67,72,76):put(strg(m,1.5,.03,1.3,3200),A,.24,(m-60)/20,.5)
for i,m in enumerate((72,76,79,84,88,91,96)):put(cel(m,3),A+i*.035,.26,-.5+i*.16,.6)
for i in range(10):put(jing(),A+i*.075,.42*np.exp(-i*.22),(-1)**i*.5,.3)
# --- Noche de Paz (F. X. Gruber, 1818, dominio publico), caja de musica
b3=1.26;s0=13.75;u=b3/3
for t_,m in((0,79),(1.5,81),(2,79),(3,76),(6,79),(7.5,81),(8,79),(9,76)):put(cel(m,3),s0+t_*u,.40,.1,.6);put(cel(m+12,2.2,.5),s0+t_*u,.10,-.2,.6)
for k in range(4):
    tb=s0+k*b3
    for j,m in enumerate((60,67,72)):put(cel(m,2,.4),tb+j*u,.13,-.35+.3*j,.5)
for m,g in((36,.8),(48,1),(55,.8),(64,.7),(67,.6),(72,.4)):put(strg(m,4.1,.9,1.1,1700),s0-.3,.30*g,(m-58)/26,.5)
for i in range(4):put(jing(),s0+i*b3,.15,.3*(-1)**i,.4)
put(cel(84,2),s0+3*b3+.55,.20,0,.7);put(cel(88,2),s0+3*b3+.72,.15,.3,.7)
# --- sala
ir=rg.standard_normal((2,int(2.4*SR)))*np.exp(-np.arange(int(2.4*SR))/SR*2.6);ir=sosfilt(butter(1,[250,6000],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
o=np.stack([L+.55*fftconvolve(rev,ir[0])[:len(L)],Rr+.55*fftconvolve(rev,ir[1])[:len(L)]],1)[:N]
o/=np.abs(o).max()/1.5;o=np.tanh(o)*.9;fo=int(.7*SR);o[-fo:]*=np.linspace(1,0,fo)[:,None]**1.3
wavfile.write('mus_raw.wav',SR,(o*32000).astype('int16'))
