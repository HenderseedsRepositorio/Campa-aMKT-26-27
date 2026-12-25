s=open('audio2.py').read()
def corta(a,b,nuevo):
    global s;i=s.index(a);j=s.index(b);s=s[:i]+nuevo+s[j:]
s=s.replace("Jingle Bells\" (1857) y \"Noche de Paz\" (1818), dominio publico","Jingle Bells\" (1857) y \"Deck the Halls\" (tradicional galesa), dominio publico. Alegre de punta a punta")
corta("# --- intro:","# --- Jingle Bells, estribillo","""# --- intro: la estrofa de Jingle Bells, ya con ritmo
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
""")
corta("for m in(36,48,55,60,64,67,72,76,79):put(strg(m,1.9","# --- sala","""for m in(36,48,55,60,64,67,72,76,79):put(strg(m,.8,.03,.6,3400),A,.17,(m-60)/22,.5)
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
""")
s=s.replace("fo=int(.8*SR)","fo=int(.45*SR)").replace("mus2_raw.wav","mus3_raw.wav").replace("grillo(6.0,4350,.040","grillo(6.0,4350,.018").replace("grillo(6.0,4720,.030","grillo(6.0,4720,.014")
open('audio3.py','w').write(s)
