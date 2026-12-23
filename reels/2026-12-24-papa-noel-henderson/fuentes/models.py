import numpy as np,json,math,sys
from skimage.measure import marching_cubes
from concurrent.futures import ProcessPoolExecutor
A=lambda *v:np.array(v,'f4')
def cap(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=A(*a);b=A(*b);pa=P-a;ba=b-a;h=np.clip((pa@ba)/max(ba@ba,1e-9),0,1)
    return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def ell(P,c,r):
    q=(P-A(*c))/A(*r);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)*(.5+.5*np.clip(k,0,2)/1)
def box(P,c,h,r=.02,yaw=0):
    q=P-A(*c)
    if yaw:cy,sy=math.cos(yaw),math.sin(yaw);q=np.stack([q[...,0]*cy+q[...,2]*sy,q[...,1],-q[...,0]*sy+q[...,2]*cy],-1)
    q=np.abs(q)-A(*h)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
# parts: lista (fn(P)->d, color(P o fijo), grupo, k)  ; dentro del grupo union suave
def build(parts,lo,hi,vx,name):
    ax=[np.arange(l,h+vx,vx,'f4') for l,h in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    grp={};sh=G.shape[:3]
    for f,c,g,k in parts:
        d=f(G).astype('f4');grp[g]=d if g not in grp else smin(grp[g],d,k)
    D=np.min(np.stack(list(grp.values())),0)
    v,fa,n,_=marching_cubes(D,0,spacing=(vx,)*3,step_size=1);v=v+A(*lo)
    best=np.full(len(v),1e9);col=np.zeros((len(v),4))
    ws=0;cs=0
    for f,c,g,k in parts:
        d=f(v[None])[0];w=np.exp(-np.clip(d,-.01,1)*(60 if k>.03 else 400));cc=c(v) if callable(c) else np.tile(np.array(c,'f4'),(len(v),1))
        if cc.shape[1]==3:cc=np.concatenate([cc,np.zeros((len(cc),1))],1)
        ws=ws+w;cs=cs+w[:,None]*cc
    col=cs/ws[:,None]
    # normales por gradiente del campo
    gr=np.stack(np.gradient(D,vx),-1);i=np.clip(np.rint((v-A(*lo))/vx).astype(int),0,np.array(sh)-1)
    from scipy.ndimage import map_coordinates
    n=np.stack([map_coordinates(gr[...,j],((v-A(*lo))/vx).T,order=1) for j in range(3)],-1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    return dict(name=name,v=v.astype('f4'),n=n.astype('f4'),c=col.astype('f4'),f=fa.astype('u4'))
BR=(.19,.108,.058);DK=(.13,.085,.06);CR=(.38,.29,.20);HO=(.03,.025,.02);AN=(.55,.42,.27);RED=(.62,.03,.03);GOLD=(.95,.62,.18,1.);WH=(.80,.79,.76);SK=(.80,.50,.38);BK=(.025,.022,.022);WOOD=(.23,.10,.05)
def deer(ph,stand=False):
    p=[];a=lambda f,c,g=0,k=.1:p.append((f,c,g,k))
    bob=0 if stand else .05*math.sin(ph)
    def body(v):
        t=np.clip((v[:,1]-.86)/.22,0,1)[:,None];c=np.array(CR)*(1-t)*.8+np.array(BR)*t+np.array(BR)*0;return c
    a(lambda P:cap(P,(-.48,1.06,0),(.36,1.08,0),.215,.25),body);a(lambda P:ell(P,(-.02,1.0,0),(.5,.24,.225)),body)
    a(lambda P:cap(P,(.42,1.16,0),(.80,1.52+bob*.5,0),.175,.115),CR,0,.12)
    a(lambda P:cap(P,(.52,1.02,0),(.76,1.36,0),.09,.07),WH,0,.1)
    a(lambda P:cap(P,(.85,1.60+bob*.5,0),(1.15,1.49+bob*.5,0),.105,.062),BR,0,.06)
    b=bob*.5
    a(lambda P:cap(P,(-.68,1.14,0),(-.80,1.06,0),.06,.03),WH,0,.05)
    for s in(-1,1):
        a(lambda P,s=s:cap(P,(.80,1.68+b,s*.09),(.70,1.73+b,s*.22),.035,.015),BR,0,.03)
        L=[((.86,1.69,.05),(.72,1.88,.17)),((.72,1.88,.17),(.60,2.10,.29)),((.60,2.10,.29),(.68,2.34,.33)),((.72,1.88,.17),(.92,1.98,.20)),((.92,1.98,.2),(1.0,2.10,.18)),((.60,2.10,.29),(.44,2.24,.30)),((.64,2.22,.31),(.80,2.32,.30))]
        for q,r in L:a(lambda P,q=q,r=r,s=s:cap(P,(q[0],q[1]+b,q[2]*s),(r[0],r[1]+b,r[2]*s),.021,.014),AN,1,.02)
        a(lambda P,s=s:cap(P,(.99,1.60+b,s*.082),(.99,1.60+b,s*.084),.016),BK,3,.001)
        off=.35*s
        for hind in(0,1):
            if stand:th,kn=(.02,0) if not hind else (-.12,.28)
            else:
                f=ph+off+(2.6 if hind else 0);th=.95*math.sin(f)+(.05 if hind else .12);kn=(1.15*max(0,math.cos(f))**1.0+.15)
            x0,y0=(-.50,1.02) if hind else(.36,.98);l1,l2=(.44,.50) if hind else(.42,.47)
            x1=x0+l1*math.sin(th);y1=y0-l1*math.cos(th);t2=th-kn;x2=x1+l2*math.sin(t2);y2=y1-l2*math.cos(t2)
            z=s*.135
            a(lambda P,q=(x0,y0,z),r=(x1,y1,z*.95),h=hind:cap(P,q,r,.135 if h else .11,.055),BR,0,.09)
            a(lambda P,q=(x1,y1,z*.95),r=(x2,y2,z*.95):cap(P,q,r,.048,.03),DK,0,.03)
            t3=t2+(.25 if not stand else .4);a(lambda P,q=(x2,y2,z*.95),r=(x2+.07*math.sin(t3),y2-.07*math.cos(t3),z*.95):cap(P,q,r,.036,.046),HO,2,.01)
    # arnes: anillos rojos con cascabeles
    def ring(P,cx,cy,r,tilt=0):
        x=P[...,0]-cx-tilt*(P[...,1]-cy);rr=np.sqrt((P[...,1]-cy)**2+P[...,2]**2)-r;return np.sqrt(np.maximum(np.abs(x)-.035,0)**2+np.maximum(np.abs(rr)-.012,0)**2)-.008
    a(lambda P:ring(P,.30,1.06,.258),RED,4,.001);a(lambda P:ring(P,-.22,1.03,.245),RED,4,.001);a(lambda P:ring(P,.60,1.30,.165,-.9),RED,4,.001)
    for i in range(7):
        t=math.pi*(i/6);a(lambda P,t=t:cap(P,(.345,1.06-.275*math.sin(t)*1,.275*math.cos(t)),(.345,1.061-.275*math.sin(t),.275*math.cos(t)),.026),GOLD,5,.001)
    return p
def nose():return [(lambda P:cap(P,(1.215,1.475,0),(1.216,1.475,0),.062),(1,.05,.03),0,.01)]
def santa():
    p=[];a=lambda f,c,g=0,k=.08:p.append((f,c,g,k))
    a(lambda P:ell(P,(0,1.02,0),(.34,.40,.37)),RED);a(lambda P:cap(P,(0,1.2,-.2),(0,1.2,.2),.19),RED)
    a(lambda P:cap(P,(.05,.72,.15),(.55,.72,.17),.15,.13),RED);a(lambda P:cap(P,(.05,.72,-.15),(.55,.72,-.17),.15,.13),RED)
    for s in(-1,1):a(lambda P,s=s:cap(P,(.58,.70,s*.17),(.66,.42,s*.17),.12,.10),BK,1,.05);a(lambda P,s=s:cap(P,(.64,.36,s*.17),(.80,.34,s*.17),.10,.09),BK,1,.05)
    def tor(P,y,R,r):q=np.sqrt((P[...,0]/.92)**2+P[...,2]**2)-R;return np.sqrt(q**2+np.maximum(np.abs(P[...,1]-y)-.03,0)**2)-r
    a(lambda P:tor(P,.88,.355,.035),BK,2,.01);a(lambda P:box(P,(.338,.88,0),(.02,.05,.055),.012),GOLD,3,.001)
    a(lambda P:cap(P,(.33,.95,0),(.27,1.28,0),.045),WH,4,.03)
    a(lambda P:ell(P,(.05,1.52,0),(.165,.18,.16)),SK,5,.04);a(lambda P:cap(P,(.215,1.51,0),(.225,1.505,0),.034),(.85,.38,.30),5,.02)
    B=lambda *q:a(*q,6,.05)
    B(lambda P:ell(P,(.14,1.36,0),(.13,.17,.165)),WH);B(lambda P:cap(P,(.21,1.24,0),(.24,1.10,0),.10,.04),WH);B(lambda P:cap(P,(.20,1.455,.02),(.17,1.42,.12),.04,.022),WH);B(lambda P:cap(P,(.20,1.455,-.02),(.17,1.42,-.12),.04,.022),WH)
    for s in(-1,1):
        B(lambda P,s=s:cap(P,(.04,1.52,s*.155),(.06,1.38,s*.15),.05),WH);a(lambda P,s=s:cap(P,(.198,1.555,s*.06),(.2,1.555,s*.06),.022),BK,7,.001);a(lambda P,s=s:cap(P,(.19,1.60,s*.035),(.18,1.605,s*.09),.014),WH,7,.001)
    a(lambda P:np.sqrt((np.sqrt((P[...,0]-.04)**2+P[...,2]**2)-.150)**2+(P[...,1]-1.655+.12*(P[...,0]-.04))**2)-.052,WH,8,.01)
    a(lambda P:cap(P,(.03,1.68,0),(-.05,1.86,0),.150,.095),RED,9,.05);a(lambda P:cap(P,(-.05,1.86,0),(-.24,1.90,.03),.09,.05),RED,9,.05);a(lambda P:cap(P,(-.24,1.90,.03),(-.35,1.78,.05),.05,.03),RED,9,.05)
    a(lambda P:cap(P,(-.37,1.73,.05),(-.371,1.73,.05),.068),WH,10,.001)
    # brazo izq a las riendas
    a(lambda P:cap(P,(.02,1.24,.28),(.22,1.02,.36),.105,.09),RED,0,.05);a(lambda P:cap(P,(.22,1.02,.36),(.48,1.08,.24),.09,.075),RED,0,.05);a(lambda P:cap(P,(.47,1.08,.245),(.50,1.085,.235),.09),WH,11,.001);a(lambda P:cap(P,(.56,1.10,.21),(.60,1.11,.2),.065),BK,12,.001)
    return p
def arm():# pivote en hombro (0,0,0), apunta +y
    return [(lambda P:cap(P,(0,-.02,0),(0,.28,-.05),.11,.09),RED,0,.05),(lambda P:cap(P,(0,.28,-.05),(.03,.52,-.02),.09,.075),RED,0,.05),(lambda P:cap(P,(.03,.52,-.02),(.035,.55,-.02),.092),WH,1,.001),(lambda P:cap(P,(.04,.62,-.02),(.04,.69,-.02),.07,.06),BK,2,.03),(lambda P:cap(P,(.04,.62,.03),(.05,.68,.08),.03,.025),BK,2,.03)]
def spline(pts,n=14):
    pts=np.array(pts,'f4');o=[];Q=np.concatenate([[2*pts[0]-pts[1]],pts,[2*pts[-1]-pts[-2]]])
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(pts[-1]);return np.array(o)
def d2line(P,L,ix=(0,1)):
    x=P[...,ix[0]];y=P[...,ix[1]];d=np.full(x.shape,1e9,'f4')
    for a,b in zip(L[:-1],L[1:]):
        bx,by=b-a;h=np.clip(((x-a[0])*bx+(y-a[1])*by)/(bx*bx+by*by+1e-9),0,1);d=np.minimum(d,np.hypot(x-a[0]-h*bx,y-a[1]-h*by))
    return d
def inpoly(P,L):
    x=P[...,0];y=P[...,1];c=np.zeros(x.shape,bool)
    for a,b in zip(L,np.roll(L,-1,0)):
        if a[1]!=b[1]:c^=((a[1]>y)!=(b[1]>y))&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])
    return c
def sleigh():
    p=[];a=lambda f,c,g=0,k=.02:p.append((f,c,g,k))
    top=spline([(1.42,1.22),(1.30,1.00),(1.02,.86),(.5,.80),(0,.86),(-.45,1.06),(-.85,1.42),(-1.18,1.62),(-1.38,1.56)],8)
    bot=spline([(-1.38,1.56),(-1.30,1.2),(-1.18,.72),(-.95,.45),(-.4,.38),(.4,.38),(.95,.46),(1.25,.72),(1.42,1.22)],8)
    side=np.concatenate([top[:-1],bot[:-1]])
    dt=lambda P:np.where(inpoly(P,side),-1,1)*d2line(P,np.concatenate([side,side[:1]]))
    Zc=.60
    def side_(P):
        d=dt(P);dz=np.abs(np.abs(P[...,2])-Zc)-.03;return np.maximum(d,dz)
    a(side_,RED,0,.01)
    a(lambda P:np.maximum(d2line(P,bot)-.035,np.abs(P[...,2])-Zc),RED,0,.01)
    def trim(P):return np.minimum(np.hypot(d2line(P,top),np.abs(P[...,2])-Zc),9)-.045
    a(trim,GOLD,1,.001)
    a(lambda P:np.hypot(d2line(P,bot[8:-6]),np.abs(P[...,2])-Zc-.03)-.026,GOLD,1,.001)
    # voluta dorada en el costado
    vol=np.array([(-.15+(.20-.022*t)*math.cos(t),.63+(.20-.022*t)*math.sin(t)*.8) for t in np.linspace(0,8,40)]);vol2=np.array([(.45-(.17-.019*t)*math.cos(t),.60+(.17-.019*t)*math.sin(t)*.8) for t in np.linspace(0,8,40)])
    a(lambda P:np.hypot(np.minimum(d2line(P,vol),d2line(P,vol2)),np.abs(P[...,2])-Zc-.03)-.017,GOLD,1,.001)
    run=spline([(-1.45,.06),(-.6,.03),(.6,.03),(1.3,.08),(1.72,.30),(1.82,.62),(1.62,.78),(1.50,.62)],8)
    a(lambda P:np.hypot(d2line(P,run),np.abs(P[...,2])-.48)-.036,GOLD,2,.001)
    for x in(-.8,0,.8):
        for s in(-1,1):a(lambda P,x=x,s=s:cap(P,(x,.03,s*.48),(x*.9,.42,s*.40),.026),GOLD,2,.001)
    a(lambda P:box(P,(-.12,.60,0),(.26,.10,.54),.05),WOOD,3,.001);a(lambda P:box(P,(-.40,.95,0),(.06,.36,.54),.05),WOOD,3,.001)
    # bolsa y regalos
    SB=(.36,.22,.11)
    a(lambda P:ell(P,(-.84,1.22,-.02),(.33,.42,.46)),SB,4,.1);a(lambda P:cap(P,(-.86,1.52,0),(-.90,1.72,.02),.12,.16),SB,4,.1)
    a(lambda P:np.sqrt((np.sqrt((P[...,0]+.87)**2+P[...,2]**2)-.135)**2+(P[...,1]-1.60)**2)-.03,GOLD,5,.001)
    for c,h,col,y in[((-.62,1.48,.32),(.12,.12,.12),(.05,.33,.13),.4),((-.98,1.46,.38),(.11,.15,.11),(.06,.16,.45),.9),((-.60,1.47,-.36),(.13,.10,.13),(.75,.72,.68),.2),((-1.0,1.48,-.36),(.10,.13,.12),(.55,.05,.06),.7)]:
        a(lambda P,c=c,h=h,y=y:box(P,c,h,.012,y),col,6,.001)
        a(lambda P,c=c,h=h,y=y:box(P,c,(h[0]+.006,h[1]+.006,.022),.004,y),GOLD,7,.001);a(lambda P,c=c,h=h,y=y:box(P,c,(.022,h[1]+.006,h[2]+.006),.004,y),GOLD,7,.001)
        a(lambda P,c=c,h=h:cap(P,(c[0]-.04,c[1]+h[1]+.03,c[2]),(c[0]+.04,c[1]+h[1]+.03,c[2]),.03),GOLD,7,.001)
    return p
def job(j):
    k,i=j
    if k=='deer':return build(deer(2*math.pi*i/14),(-1.35,-.05,-.42),(1.5,2.5,.42),.019,f'deer{i}')
    if k=='stand':return build(deer(0,True),(-1.0,-.05,-.42),(1.35,2.5,.42),.019,'stand')
    if k=='nose':return build(nose(),(1.1,1.38,-.1),(1.32,1.58,.1),.012,'nose')
    if k=='santa':return build(santa(),(-.55,.2,-.55),(1.0,2.05,.55),.0125,'santa')
    if k=='arm':return build(arm(),(-.2,-.2,-.25),(.25,.82,.2),.0125,'arm')
    if k=='sleigh':return build(sleigh(),(-1.6,-.05,-.75),(1.95,2.3,.75),.016,'sleigh')
if __name__=='__main__':
    J=[('sleigh',0),('santa',0)]+[('deer',i) for i in range(14)]+[('stand',0),('nose',0),('arm',0)]
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(job,J))
    off=0;man={};bl=[]
    for r in R:
        e={}
        for k,a in(('v',r['v']),('n',(r['n']*127).round().astype('i1')),('c',(np.sqrt(r['c'].clip(0,1))*255).round().astype('u1')),('f',r['f'])):
            if k=='n':a=np.concatenate([a,np.zeros((len(a),1),'i1')],1)
            by=a.tobytes();e[k]=[off,a.size];bl.append(by);off+=len(by)
        man[r['name']]=e;print(r['name'],len(r['v']),len(r['f']))
    open('data/models.bin','wb').write(b''.join(bl));json.dump(man,open('data/models.json','w'));print(off/1e6,'MB')
