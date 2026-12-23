# musica y sonidos del reel v2 (39,6 s). Todo sintetizado: "Jingle Bells" (1857) y "Noche de Paz" (1818), dominio publico
import re
src=open('/tmp/claude-0/s/039252651263/scratchpad/audio.py').read();src=src[:src.index("B=(12.35-2.75)/7")].replace("D=19.0","D=39.58");exec(src)
import sys
C_=dict(b=4.82,c=31.57,d=7.82,e=22.49,A=24.69,stop=26.71,fin=39.54)   # c = galpon, ahora al final
if len(sys.argv)>1:C_.update({k:float(v) for k,v in (q.split('=') for q in sys.argv[1].split(','))})
t0=C_['b'];A=C_['A'];B=(A-t0)/16;q=B/4;print('compas',round(B,3),'negra/min',round(60/q))
sm=lambda u,a,b:np.clip((u-a)/(b-a),0,1)
# --- aire: viento de altura, pasadas en cada corte
put(noise(5.0,220,1300,lambda u:np.sin(np.pi*u)**1.4),0,.20,-.15);put(noise(16.8,280,2100,lambda u:np.sin(np.pi*np.minimum(1,u*1.05)).clip(0)**.7*(.7+.3*np.sin(u*37))),t0,.085,.15)
for t,g,p in((C_['b'],.42,.0),(C_['c'],.30,-.2),(C_['d'],.28,.2),(C_['e'],.32,.0)):put(noise(1.25,380,5200,lambda u:np.where(u<.62,(u/.62)**3,((1-u)/.38).clip(0)**2)),t-.78,g,p)
# --- maquinas trillando (motor + aire) mientras se ven
t=T(4.2);e=np.sin(np.pi*np.clip(t/4.2,0,1))**.8;x=sum(np.sin(2*np.pi*f*t+rg.random()*6+.6*np.sin(2*np.pi*3.1*t))/(1+i*.7) for i,f in enumerate((58,87,116,174,232)));put(x*e,t0-.35,.055,.15,.05);put(noise(4.2,120,900,lambda u:np.sin(np.pi*u)**.8*(.8+.2*np.sin(u*260))),t0-.35,.10,.15,.05)
# --- grillos: noche de verano (galpon y plaza)
def grillo(d,f,g,p,ti,s):
    r=np.random.default_rng(s);t=T(d);x=np.zeros(len(t));k=0.
    while k<d-.3:
        for j in range(3):i=int((k+j*.034)*SR);n=int(.021*SR);y=np.sin(2*np.pi*f*np.arange(n)/SR)*np.hanning(n);x[i:i+n]+=y[:len(x[i:i+n])]
        k+=.36+.10*r.random()
    e=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8);put(x*e,ti,g,p,.35)
grillo(6.0,4350,.040,-.6,C_['c']-.2,1);grillo(6.0,4720,.030,.6,C_['c']+.1,2);grillo(C_['fin']-C_['e']+.05,4350,.036,-.6,C_['e'],3);grillo(C_['fin']-C_['e']+.05,4650,.028,.6,C_['e']+.2,4)
# --- intro: celesta que pregunta, cuerdas, cascabeles que se acercan
for m,g in((48,.9),(55,.7),(64,.6),(67,.55),(74,.35)):put(strg(m,t0-.25,.7,.55,1800),0,.32*g,(m-60)/40,.5)
for i,(d,m) in enumerate(((.10,79),(.50,84),(.90,88),(1.30,91),(2.05,88),(2.45,86),(2.85,84),(3.25,86),(3.65,88),(4.05,91))):put(cel(m,2.3),d,.21,.3-.09*i,.65);put(cel(m+12,1.6,.4),d,.05,-.3+.09*i,.65)
for i in range(16):put(jing(),.2+i*.286,.10+.022*i,(-1)**i*.35,.25)
# --- Jingle Bells, estribillo entero: 16 compases hasta el aterrizaje
E,F,G,C5,Dd,C,A5=76,77,79,84,74,72,81
m1=[[(0,E,1),(1,E,1),(2,E,2)],[(0,E,1),(1,E,1),(2,E,2)],[(0,E,1),(1,G,1),(2,C,1.5),(3.5,Dd,.5)],[(0,E,4)],[(0,F,1),(1,F,1),(2,F,1.5),(3.5,F,.5)],[(0,F,1),(1,E,1),(2,E,1.5),(3.5,E,.5)]]
mel=m1+[[(0,E,1),(1,Dd,1),(2,Dd,1),(3,E,1)],[(0,Dd,2),(2,G,2)]]+m1+[[(0,G,1),(1,G,1),(2,F,1),(3,Dd,1)],[(0,C,4)]]
c1=[(48,(60,64,67)),(48,(60,64,67)),(45,(60,64,69)),(48,(60,64,67)),(41,(60,65,69)),(48,(60,64,67))];ch=c1+[(50,(60,62,66)),(43,(59,62,67))]+c1+[(43,(59,62,65,67)),(48,(60,64,67))]
for b in range(16):
    tb=t0+b*B;bs,cs=ch[b];full=b>=8;gg=.80+.02*b
    for p,m,d in mel[b]:
        if b==15 and p==0:d=2.5
        put(cel(m+12,1.5),tb+p*q,.30*gg,.15,.35);put(cel(m,1.5,.6),tb+p*q,.25*gg,-.1,.3)
        if b>=4:put(horn(m-12,d*q*.92),tb+p*q,.085+.006*b if full else .075,-.25,.45)
        if full:put(strg(m,d*q*.95,.05,.2,3600),tb+p*q,.25,.3,.45);put(strg(m+12,d*q*.95,.07,.2,4200),tb+p*q,.085,-.35,.5)
    for k in range(4):
        put(pizz(bs-12+(7 if k==2 and bs not in(43,50) else 0)),tb+k*q,.42 if k%2==0 else 0,0,.12)
        if k%2:[put(pizz(m,.28),tb+k*q,.12,(-1)**j*.4,.25) for j,m in enumerate(cs)]
        put(jing(),tb+k*q,.36 if k%2==0 else .27,.3*(-1)**k,.15)
        if b>=4:put(jing(),tb+(k+.5)*q,.13,-.2,.15)
    for m in cs:put(strg(m,B,.12,.25,2300 if b<8 else 3200),tb,.11+.012*b,(m-64)/12,.4)
    if full:put(strg(bs-12,B,.08,.2,1500),tb,.30,0,.25)
    t=T(.35);put(np.sin(2*np.pi*(52*t+22*(1-np.exp(-t*28))/28))*np.exp(-t*11),tb,.62 if b==0 else .34 if b%2==0 or full else 0,0,.05)
for i in range(16):put(cel(72+[0,2,4,5,7,9,11,12,14,16,17,19,21,23,24,26][i],1),t0+15*B+(B/16)*i+.02,.045+.006*i,-.6+.08*i,.5)
put(noise(B,3000,11000,lambda u:u**2.4),t0+15*B,.10,0,.3)
# --- toca el pasto: golpe, acorde y frenada
t=T(1.4);put(np.sin(2*np.pi*(46*t+30*(1-np.exp(-t*22))/22))*np.exp(-t*4.6),A,1.0,0,.15);put(noise(.7,200,2500,lambda u:(1-u)**4),A,.26);put(noise(C_['stop']-A+.2,500,4200,lambda u:np.minimum(1,u*14)*(1-u)**1.6*(.75+.25*np.sin(u*90))),A,.15,-.1,.1)
for m in(36,48,55,60,64,67,72,76,79):put(strg(m,1.9,.03,1.5,3400),A,.23,(m-60)/22,.55)
for m in(60,67,72):put(horn(m-12,1.5),A,.10,-.25,.5)
for i,m in enumerate((72,76,79,84,88,91,96)):put(cel(m,3),A+i*.035,.26,-.5+i*.16,.6)
for i in range(16):put(jing(),A+i*.085,.44*np.exp(-i*.16),(-1)**i*.5,.3)
# --- Noche de Paz en caja de musica, hasta el final
b3=2.70;s0=C_['stop']+.05;u=b3/3
for t_,m in((0,79),(1.5,81),(2,79),(3,76),(6,79),(7.5,81),(8,79),(9,76)):put(cel(m,3),s0+t_*u,.42,.1,.6);put(cel(m+12,2.2,.5),s0+t_*u,.11,-.2,.6)
for k in range(4):
    tb=s0+k*b3
    for j,m in enumerate((60,67,72)):put(cel(m,2,.4),tb+j*u,.13,-.35+.3*j,.5)
for m,g in((36,.8),(48,1),(55,.8),(64,.7),(67,.6),(72,.4),(76,.25)):put(strg(m,C_['fin']-s0-.9,.9,1.2,1800),s0-.3,.32*g,(m-58)/26,.55)
for i in range(4):put(jing(),s0+i*b3,.15,.3*(-1)**i,.4)
for i,m in enumerate((84,88,91,96)):put(cel(m,2.4),s0+4*b3-.05+i*.11,.19-.02*i,-.3+.2*i,.7)
# --- sala
n=int(2.8*SR);ir=rg.standard_normal((2,n))*np.exp(-np.arange(n)/SR*2.2);ir=np.concatenate([np.zeros((2,int(.018*SR))),ir],1);ir=sosfilt(butter(1,[240,6500],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
o=np.stack([L+.55*fftconvolve(rev,ir[0])[:len(L)],Rr+.55*fftconvolve(rev,ir[1])[:len(L)]],1)[:N];o=sosfilt(butter(2,32,'high',fs=SR,output='sos'),o,axis=0)
o/=np.percentile(np.abs(o),99.97)/1.15;o=np.tanh(o)*.92;fo=int(.8*SR);o[-fo:]*=np.linspace(1,0,fo)[:,None]**1.3
wavfile.write('mus2_raw.wav',SR,(o*32000).astype('int16'));ed=[0]+[C_[k] for k in('b','d','e','A','stop','c')]+[C_['fin']]
for a,b in zip(ed[:-1],ed[1:]):x=o[int(a*SR):int(b*SR)];print(f'{a:5.2f}-{b:5.2f}  rms {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f} dB  pico {np.abs(x).max():.2f}')
