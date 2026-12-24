# musica y sonidos del reel v2 (39,6 s). Todo sintetizado: "Jingle Bells" (1857) y "Deck the Halls" (tradicional galesa), dominio publico. Alegre de punta a punta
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
grillo(6.0,4350,.018,-.6,C_['c']-.2,1);grillo(6.0,4720,.014,.6,C_['c']+.1,2);grillo(C_['fin']-C_['e']+.05,4350,.036,-.6,C_['e'],3);grillo(C_['fin']-C_['e']+.05,4650,.028,.6,C_['e']+.2,4)
# --- intro: la estrofa de Jingle Bells, ya con ritmo
def campana(m,g,ti,p=0):
    f=440*2**((m-69)/12);t=T(3.2);x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((.5,.35,.9),(1,1,1.3),(1.19,.45,1.9),(1.5,.35,2.2),(2,.6,2.6),(2.74,.3,3.6),(4.07,.16,5.)));put(x*np.minimum(1,t/.002),ti,g,p,.6)
def ritmo(tb,B,bs,cs,f=1.):
    q=B/4
    for k in range(4):
        put(pizz(bs-12+(7 if k==2 and bs%12 not in(7,2) else 0)),tb+k*q,.44*f if k%2==0 else 0,0,.12)
        if k%2:[put(pizz(m,.28),tb+k*q,.13*f,(-1)**j*.4,.25) for j,m in enumerate(cs)]
        put(jing(),tb+k*q,(.42 if k%2==0 else .32)*f,.3*(-1)**k,.15);put(jing(),tb+(k+.5)*q,.20*f,-.2,.15)
    t=T(.35);put(np.sin(2*np.pi*(52*t+22*(1-np.exp(-t*28))/28))*np.exp(-t*11),tb,.36*f,0,.05)
B1=t0/4;q1=B1/4
for b,(M,bs,cs) in enumerate((([(0,67,1),(1,76,1),(2,74,1),(3,72,1)],48,(60,64,67)),([(0,67,3),(3,67,.5),(3.5,67,.5)],48,(60,64,67)),([(0,67,1),(1,76,1),(2,74,1),(3,72,1)],48,(60,64,67)),([(0,69,2),(2,71,1),(3,74,1)],43,(59,62,67)))):
    ritmo(b*B1,B1,bs,cs,.62+.12*b)
    for p,m,d in M:put(cel(m+12,1.5),b*B1+p*q1,.30,.15,.35);put(cel(m,1.5,.6),b*B1+p*q1,.26,-.1,.3)
    for m in cs:put(strg(m,B1,.10,.25,2300),b*B1,.10+.02*b,(m-64)/12,.4)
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
for m in(36,48,55,60,64,67,72,76,79):put(strg(m,.8,.03,.6,3400),A,.17,(m-60)/22,.5)
campana(72,.20,A);campana(79,.12,A,.3)
# --- 12 compases mas, sin bajar: Deck the Halls (4) y estribillo final un tono arriba (8)
B2=1.196;q2=B2/4
dk=[([(0,79,1.5),(1.5,77,.5),(2,76,1),(3,74,1)],48,(60,64,67)),([(0,72,1),(1,74,1),(2,76,1),(3,72,1)],48,(60,64,67)),([(0,74,.5),(.5,76,.5),(1,77,.5),(1.5,74,.5),(2,76,1.5),(3.5,74,.5)],43,(59,62,67)),([(0,72,1),(1,71,1),(2,72,1),(3,76,1)],48,(60,64,67))]
fin=[(mel[8+i],ch[8+i][0],ch[8+i][1]) for i in range(8)]
for b,(M,bs,cs) in enumerate(dk+fin):
    tr=2 if b>=4 else 0;tb=A+b*B2;last=b==11;g=1.0+.02*b
    if last:
        for i,m in enumerate((74,78,81,86,90,93,98)):put(cel(m,3),tb+i*.03,.28,-.5+i*.16,.6)
        for m in(38,50,57,62,66,69,74,78,81):put(strg(m,1.0,.02,.55,3800),tb,.26,(m-60)/22,.5)
        for m in(62,69,74):put(horn(m-12,1.0),tb,.12,-.25,.5)
        campana(74,.30,tb);campana(81,.18,tb,.3);t=T(1.4);put(np.sin(2*np.pi*(46*t+30*(1-np.exp(-t*22))/22))*np.exp(-t*4.6),tb,.75,0,.15)
        for i in range(14):put(jing(),tb+i*.075,.46*np.exp(-i*.14),(-1)**i*.5,.3)
        continue
    ritmo(tb,B2,bs+tr,[c+tr for c in cs],g)
    for p,m,d in M:
        m+=tr;put(cel(m+12,1.5),tb+p*q2,.31*g,.15,.35);put(cel(m,1.5,.6),tb+p*q2,.25*g,-.1,.3);put(horn(m-12,d*q2*.92),tb+p*q2,.12,-.25,.45);put(strg(m,d*q2*.95,.05,.2,3800),tb+p*q2,.27,.3,.45);put(strg(m+12,d*q2*.95,.07,.2,4400),tb+p*q2,.10,-.35,.5)
    for m in cs:put(strg(m+tr,B2,.10,.2,3300),tb,.24,(m-64)/12,.4)
    put(strg(bs+tr-12,B2,.08,.2,1500),tb,.30,0,.25)
    if b>=4:campana((74,74,78,74,79,78,76,81)[b-4]-(0),.15,tb,.2)
put(noise(B2,3000,11000,lambda u:u**2.4),A+3*B2,.09,0,.3);put(noise(B2,3000,11000,lambda u:u**2.4),A+10*B2,.10,0,.3)
# --- sala
n=int(2.8*SR);ir=rg.standard_normal((2,n))*np.exp(-np.arange(n)/SR*2.2);ir=np.concatenate([np.zeros((2,int(.018*SR))),ir],1);ir=sosfilt(butter(1,[240,6500],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
o=np.stack([L+.55*fftconvolve(rev,ir[0])[:len(L)],Rr+.55*fftconvolve(rev,ir[1])[:len(L)]],1)[:N];o=sosfilt(butter(2,32,'high',fs=SR,output='sos'),o,axis=0)
o/=np.percentile(np.abs(o),99.97)/1.15;o=np.tanh(o)*.92;fo=int(.45*SR);o[-fo:]*=np.linspace(1,0,fo)[:,None]**1.3
wavfile.write('mus3_raw.wav',SR,(o*32000).astype('int16'));ed=[0]+[C_[k] for k in('b','d','e','A','stop','c')]+[C_['fin']]
for a,b in zip(ed[:-1],ed[1:]):x=o[int(a*SR):int(b*SR)];print(f'{a:5.2f}-{b:5.2f}  rms {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f} dB  pico {np.abs(x).max():.2f}')
