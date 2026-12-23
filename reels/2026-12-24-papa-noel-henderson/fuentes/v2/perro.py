# cuatro perros: malla por campos de distancia (cuerpo y cabeza aparte) -> perros.npz
from quad import *
from scipy.interpolate import splprep,splev
TAN=(.40,.185,.065);NEG=(.012,.012,.014);BLA=(.62,.59,.53);BEI=(.52,.385,.235)
def piernas(s,L):
    C=s.cone
    for p,r in L:
        for y in(1,-1):
            q=[(a,b*y,c) for a,b,c in p]
            for i in range(len(q)-1):C(q[i],q[i+1],r[i],r[i+1],.022,.86)
            e=q[-1];s.ell((e[0]+.022*r[-1]/.024,e[1],max(.018,e[2])),(.040*r[-1]/.024,.029*r[-1]/.024,.022*r[-1]/.024),.012)
def parado(h,L,d,w,tk,lr,nl,nr):
    s=SDF((-L*.75-.05,-w*1.2,-.01),(L*.75+nl+.1,w*1.2,h+nl+.12),.0085 if h>.3 else .0055);E=s.ell;y=w*.36
    E((L*.26,0,h-d*.53),(L*.25,w*.50,d*.53),.03);E((0,0,h-d*.45),(L*.32,w*.45,d*.45*tk),.05);E((-L*.31,0,h-d*.43),(L*.21,w*.47,d*.42),.05);E((L*.30,0,h-d*.20),(L*.14,w*.30,d*.24),.05)
    piernas(s,[([(L*.29,y,h-d*.55),(L*.22,y*1.05,h-d*1.02),(L*.26,y,(h-d)*.45),(L*.28,y,.022)],[lr*2.0,lr*1.35,lr*.95,lr*.90]),([(-L*.33,y,h-d*.42),(-L*.19,y*1.15,h-d*1.02),(-L*.50,y,(h-d)*.52+.02),(-L*.455,y,.022)],[lr*2.9,lr*1.9,lr*.98,lr*.90])])
    a=(L*.33,0,h-d*.30);b=(L*.33+nl*.52,0,h-d*.10+nl);s.cone(a,b,nr*1.35,nr,.06,.85);v,f=s.mesh();return taubin(v,f,5),f,A(b),A((-L*.50,0,h-d*.18))
def sentado(k):
    s=SDF((-.40*k,-.20*k,-.01),(.32*k,.20*k,.86*k),.0085);E=lambda c,r,q,o=0:s.ell(A(c)*k,A(r)*k,q,o)
    E((-.17,0,.16),(.155,.118,.145),.03);E((-.055,0,.29),(.175,.100,.135),.06,.85);E((.055,0,.42),(.165,.108,.125),.06,1.05)
    for y in(1,-1):E((-.075,y*.112,.145),(.150,.052,.110),.03,.25);s.cone(A((-.11,y*.125,.045))*k,A((.055,y*.130,.030))*k,.032*k,.024*k,.02);E((.080,y*.130,.024),(.042,.030,.024),.012)
    piernas(s,[([tuple(A(q)*k) for q in((.075,.078,.42),(.065,.082,.295),(.095,.074,.125),(.105,.072,.022))],[.060*k,.042*k,.028*k,.026*k])]);b=A((.125,0,.665))*k;s.cone(A((.06,0,.50))*k,b,.105*k,.074*k,.06,.88);v,f=s.mesh();return taubin(v,f,5),f,b,A((-.30,0,.07))*k
def cabeza(k,mz,mw,sk,stop=.0,jaw=0):
    """k escala, mz largo de hocico, mw ancho, sk ancho de craneo"""
    s=SDF((-.13*k,-.13*k,-.12*k),((.12+mz+.05)*k,.13*k,.15*k),.0048 if k>.7 else .0038);E=lambda c,r,q,o=0:s.ell(A(c)*k,A(r)*k,q,o)
    E((-.01,0,-.02),(.075,.066,.072),.03);E((.045,0,.040),(.088,sk,.062),.03);E((.085,0,.012),(.055,sk*.86,.048),.03);s.cone(A((.095,0,.012))*k,A((.10+mz,0,.0))*k,mw*1.25*k,mw*k,.022,1.05)
    s.cone(A((.08,0,-.018))*k,A((.085+mz*.95,0,-.022))*k,mw*.95*k,mw*.70*k,.012,.95)
    if jaw:
        for y in(1,-1):E((.115+mz*.55,y*mw*.75,-.018),(mz*.42,mw*.62,.030),.014)
    for y in(1,-1):E((.088,y*sk*.55,.062),(.030,.020,.014),.016);s.sub(A((.108,y*sk*.60,.048))*k,A((.014,.010,.011))*k,.008*k)
    v,f=s.mesh();return taubin(v,f,3),f
def oreja(p,k):
    """p: linea central en coords de cabeza (lado +Y), ancho; devuelve grilla"""
    P,w,nrm=p;t,_=splprep(A(P,float).T,s=0,k=2);u=np.linspace(0,1,12);c=A(splev(u,t)).T;T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);n=A(nrm,float);sd=np.cross(T,n);sd/=np.linalg.norm(sd,axis=1,keepdims=True);nn=np.cross(sd,T);q=np.linspace(-1,1,9);wd=w*np.sin(np.pi*np.clip(u*.80+.16,0,1))**.7;V=c[:,None]+(q[None]*wd[:,None])[...,None]*sd[:,None]-((q[None]**2)*wd[:,None]*.35)[...,None]*nn[:,None];return V*k
D={}
def rug(v,a):
    r=np.random.default_rng(4);o=np.zeros_like(v)
    for k in range(6):o+=np.sin(v@r.normal(size=(3,3)).T*(22+14*k)+r.random(3)*6.28)/(1+.5*k)
    return v+o*a
def pon(n,bd,hd,k,ears,colb,colh,hl,hh,nh,tail,tr,tl):
    v,f,j,tb=bd;hv,hf=hd;D.update({f'{n}_v':v,f'{n}_f':f,f'{n}_j':j,f'{n}_tb':tb,f'{n}_hv':hv,f'{n}_hf':hf,f'{n}_k':k,f'{n}_col':A([colb(p) for p in rug(v,.012*k)]),f'{n}_hcol':A([colh(p/k) for p in rug(hv,.0035*k)]),f'{n}_len':A([hl(p) for p in v]),f'{n}_hlen':A([hh(p/k) for p in hv]),f'{n}_nh':nh,f'{n}_tail':A(tail,float),f'{n}_tr':A(tr,float),f'{n}_tl':tl,f'{n}_n':vn(v,f),f'{n}_hn':vn(hv,hf)});G=oreja(ears,k);D[f'{n}_ear']=G
# RINGO border collie, sentado
b=sentado(1.0);R_col=lambda p:BLA if (p[0]>.10 and p[2]>.33 and abs(p[1])<.075) or (p[2]<.075 and p[0]>.02) or (.52<p[2]-.25*p[0]<.605) else NEG
pon('RINGO',b,cabeza(1.0,.095,.029,.066),1.0,([(.035,.050,.085),(.030,.078,.130),(.060,.092,.150),(.082,.094,.128)],.026,(1,.3,.2)),R_col,lambda p:BLA if (p[0]>.125 and p[2]<.030) or (abs(p[1])<.013+.03*max(0,p[0]-.10) and p[0]>.055) else NEG,lambda p:.012 if p[2]<.13 and p[0]>.03 else .050 if p[0]>.03 else .040,lambda p:.007 if p[0]>.08 else .024,46000,[(0,0,0),(-.10,.03,-.035),(-.22,.09,-.045),(-.32,.17,-.040)],[.020,.018,.013,.006],.075)
# WINSTON boxer canela, parado
b=parado(.58,.60,.27,.23,.80,.021,.20,.078)
pon('WINSTON',b,cabeza(1.12,.058,.044,.072,jaw=1),1.12,([(.030,.055,.082),(.040,.088,.078),(.060,.098,.040),(.070,.094,.010)],.030,(.4,1,.2)),lambda p:BLA if (p[0]>.27 and p[2]<.50) or p[2]<.05 else TAN,lambda p:(.030,.018,.012) if p[0]>.105 else TAN,lambda p:.010,lambda p:.006,15000,[(0,0,0),(-.08,0,.05),(-.16,0,.12),(-.22,0,.20)],[.017,.014,.010,.006],.012)
# PATTY salchicha, parada
b=parado(.225,.44,.135,.135,.86,.0135,.105,.040)
pon('PATTY',b,cabeza(.68,.105,.026,.058),.68,([(.030,.050,.070),(.035,.082,.058),(.040,.092,.005),(.045,.086,-.050)],.036,(.3,1,.1)),lambda p:TAN,lambda p:(.05,.03,.02) if p[0]>.185 else TAN,lambda p:.009,lambda p:.005,12000,[(0,0,0),(-.08,0,.015),(-.16,0,.05),(-.21,0,.10)],[.011,.009,.006,.003],.010)
# ELVIS galgo beige, parado
b=parado(.70,.66,.30,.185,.60,.0175,.205,.058)
pon('ELVIS',b,cabeza(1.0,.125,.024,.052),1.0,([(.010,.040,.082),(-.020,.062,.082),(-.055,.066,.062),(-.075,.058,.040)],.017,(.2,.6,1)),lambda p:BLA if p[0]>.30 and p[2]<.60 else BEI,lambda p:tuple(A(BEI)*(.55 if p[0]>.19 else 1.)),lambda p:.007,lambda p:.004,13000,[(0,0,0),(-.06,0,-.12),(-.10,0,-.27),(-.18,0,-.38)],[.013,.010,.007,.004],.010)
D['N']=np.array(['RINGO','WINSTON','PATTY','ELVIS']);np.savez(S+'perros.npz',**D);print('perros',[(n,len(D[n+'_v']),len(D[n+'_hv'])) for n in D['N']])
