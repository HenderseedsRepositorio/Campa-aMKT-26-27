from post import *
import cv2
OW,OH=1080,1920
def load(p):
    e=rexr(p);q=next(v for k,v in e.items() if k.endswith('Combined')).astype('f4');z=next(v for k,v in e.items() if k.endswith('Depth.Z')).astype('f4');return q[...,:3],q[...,3],z
def up(a,W=OW,H=OH,i=cv2.INTER_CUBIC):return cv2.resize(a,(W,H),interpolation=i) if a.shape[:2]!=(H,W) else a
def proj(c,P,W=OW,H=OH):
    d=np.asarray(P,float)-c['o'];z=d@c['f'];zz=np.maximum(z,1e-3);x=(d@c['r'])/zz/(c['t']*W/H);y=(d@c['u'])/zz/c['t'];return (x+1)/2*W-.5,(1-y)/2*H-.5,z
def splat(im,x,y,col,sg):
    """suma gausianas subpixel de energia col (radiancia*px2)"""
    H,W=im.shape[:2];sg=np.broadcast_to(np.asarray(sg,float),x.shape);R=np.ceil(sg*3.2).astype(int).clip(1,40)
    for r in np.unique(R):
        k=R==r;X,Y,C,Sg=x[k],y[k],col[k],sg[k];ix,iy=np.round(X).astype(int),np.round(Y).astype(int);g=np.arange(-r,r+1);n=len(X)
        for s0 in range(0,n,20000):
            sl=slice(s0,s0+20000);wx=np.exp(-((ix[sl,None]+g-X[sl,None])**2)/(2*Sg[sl,None]**2));wy=np.exp(-((iy[sl,None]+g-Y[sl,None])**2)/(2*Sg[sl,None]**2));w=wy[:,:,None]*wx[:,None,:]/(2*np.pi*Sg[sl,None,None]**2);xx=(ix[sl,None,None]+g[None,None,:]).repeat(2*r+1,1);yy=(iy[sl,None,None]+g[None,:,None]).repeat(2*r+1,2);m=(xx>=0)&(xx<W)&(yy>=0)&(yy<H);ii=(yy*W+xx)[m]
            for ch in range(3):im[...,ch]+=np.bincount(ii,(w*C[sl,ch][:,None,None])[m],W*H).reshape(H,W).astype('f4')
    return im
def bloom(a,k=((5,.050),(16,.030),(50,.016),(150,.008)),umb=None):
    b=np.minimum(a,60.) if umb is None else np.clip(a-umb,0,60.);o=a.copy()
    for s,w in k:
        f=max(1,int(s/4));q=cv2.resize(b,(b.shape[1]//f,b.shape[0]//f),interpolation=cv2.INTER_AREA) if f>1 else b;q=cv2.GaussianBlur(q,(0,0),s/f);o+=w*(cv2.resize(q,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR) if f>1 else q)
    return o
# --- luna (mares y crateres aproximados, orientada como se ve al salir desde el hemisferio sur)
_moon=None
def moontex(n=512):
    global _moon
    if _moon is not None:return _moon
    r=np.random.default_rng(7);y,x=np.mgrid[1:-1:n*1j,-1:1:n*1j];nz=lambda s:(lambda q:(q-q.mean())/q.std())(gf(r.standard_normal((n,n)),s));wx,wy=x+.035*nz(14)+.018*nz(6),y+.035*nz(14)+.018*nz(6)
    M=[(-.30,.52,.30,.26,1),(.27,.45,.18,.16,1),(.42,.14,.24,.17,1.05),(.80,.28,.085,.105,1),(.68,-.06,.13,.20,.9),(.52,-.26,.11,.11,.85),(-.15,-.36,.20,.17,.8),(-.62,-.40,.13,.13,.95),(-.70,.18,.24,.42,.85),(-.42,.06,.26,.18,.75),(0,.82,.42,.05,.55),(.02,.10,.12,.09,.55),(-.36,-.22,.18,.14,.75)]
    m=np.zeros((n,n))
    for a,b,p,q,k in M:d=np.hypot((wx-a)/p,(wy-b)/q);m=np.maximum(m,k*(1-np.clip((d-.72)/.5,0,1)))
    m=gf(m,2);t=1-.52*m+.030*nz(3)+.022*nz(1.2)+.02*nz(9)*(1-m)
    for a,b,s,k,ry_ in((-.12,-.68,.030,.30,1.),(-.34,.17,.026,.20,.32),(-.61,.14,.016,.17,.22),(-.70,.40,.012,.25,.10),(.42,-.02,.012,.12,.05),(.05,-.52,.03,-.05,0),(.60,.62,.02,.12,.12)):
        d=np.hypot(x-a,y-b);an=np.arctan2(y-b,x-a);t+=k*np.exp(-(d/s)**2)
        if ry_:q=np.interp(an,np.linspace(-np.pi,np.pi,73),np.r_[(lambda v:np.r_[v,v[:1]])(r.random(72)**4)]);t+=.22*q*np.exp(-d/(ry_*.55))*(d>s*.8)
    for _ in range(420):
        a,b=r.uniform(-1,1,2);s=.006+.016*r.random()**3
        if a*a+b*b>.94:continue
        i0,i1=int((1-b-3*s)/2*n),int((1-b+3*s)/2*n)+1;j0,j1=int((a-3*s+1)/2*n),int((a+3*s+1)/2*n)+1;i0,j0=max(i0,0),max(j0,0);sl=(slice(i0,i1),slice(j0,j1));d=np.hypot(x[sl]-a,y[sl]-b)/s;t[sl]+=.10*(np.exp(-((d-1)/.25)**2)*.7-np.exp(-(d/.8)**2)*.5)
    rr=np.hypot(x,y);t*=np.clip(1-.16*rr**6,0,1);_moon=np.stack([t*1.0,t*.955,t*.865],-1).astype('f4').clip(0,2);return _moon
def moon(c,W,H,az,el,diam,rad=1.7,rot=126):
    """(radiancia, alfa) del disco; az antihorario desde +X, grados"""
    a,e=math.radians(az),math.radians(el);m=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]);r=np.cross(m,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,m);d=rays(c,W,H);k=2/math.radians(diam);dz=d@m;X,Y=(d@r)*k,(d@u)*k;ro=math.radians(rot);x=X*math.cos(ro)+Y*math.sin(ro);y=-X*math.sin(ro)+Y*math.cos(ro);rr=np.hypot(X,Y);px=2*c['t']/H*k;al=np.clip((1-rr)/px+.5,0,1)*(dz>0);t=moontex();n=len(t);o=cv2.remap(t,((x+1)/2*(n-1)).astype('f4'),((1-y)/2*(n-1)).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return o*rad,al.astype('f4'),m
def stars(c,W,H,n=2600,seed=5,k=1.,emin=8,emax=30):
    r=np.random.default_rng(seed);v=r.normal(size=(n,3));v/=np.linalg.norm(v,axis=1,keepdims=True);v[:,2]=abs(v[:,2]);x,y,z=proj(c,c['o']+v*1e5,W,H);el=np.degrees(np.arcsin(v[:,2]));b=(r.pareto(1.6,n)+.25).clip(0,9)*np.clip((el-emin)/(emax-emin),0,1);q=(z>0)&(x>-5)&(x<W+5)&(y>-5)&(y<H+5);im=np.zeros((H,W,3),'f4');t=r.random(n)[:,None];col=(1-t)*np.array([.80,.88,1.])+t*np.array([1.,.93,.80]);return splat(im,x[q],y[q],(col*b[:,None]*k)[q],np.full(q.sum(),.85))
# --- luces de navidad del pueblo
def bulbs(seed=8):
    P=np.load(S+'pueblo.npz');r=np.random.default_rng(seed);O=[]
    pal=np.array([(1,.62,.26),(1,.62,.26),(1,.12,.06),(.10,.85,.20),(.14,.32,1.),(1,.72,.10)])
    def add(p,mode,I=1.,b=.045):
        n=len(p);c=np.tile(pal[0],(n,1)) if mode==0 else np.tile(np.array([.75,.86,1.]),(n,1)) if mode==1 else pal[1+np.arange(n)%5];O.append(np.c_[p,c*I,np.full(n,b),r.random(n)*6.28,np.full(n,1. if mode==2 else .35)])
    for a in P['eav']:
        l=np.hypot(a[2]-a[0],a[3]-a[1]);n=int(l/.42);u=np.linspace(0,1,n);d=np.array([a[3]-a[1],a[0]-a[2]])/l*.10;h=a[5];p=np.c_[a[0]+(a[2]-a[0])*u+d[0],a[1]+(a[3]-a[1])*u+d[1],a[4]-.10*abs(np.sin(u*n*.42*2.1))];add(p,0 if h<.5 else 1 if h<.66 else 2,.9)
    T=P['tree'];pz=(T[:,0]>-534)&(T[:,0]<-287)&(T[:,1]>299)&(T[:,1]<540);ch=np.where(pz&(r.random(len(T))<.34))[0];ot=np.where(~pz&(T[:,2]>3.2)&(T[:,2]<8)&(r.random(len(T))<.035))[0]
    for i in np.r_[ch,ot]:
        x,y,h=T[i];n=int(np.clip(h*h*1.5,40,230)) if pz[i] else int(np.clip(h*h*1.3,30,100));w=np.cumsum(r.normal(size=n))*.10;k=np.arange(n)/n;ph=r.random(4)*6.28;z=.30+.62*k+.035*np.sin(k*40+ph[0])+r.normal(size=n)*.012;a=k*n*.30*(1+.15*np.sin(k*9+ph[1]))+w*.3;R=.37*np.sqrt(np.clip(1-((z-.62)/.38)**2,.03,1))*(1+.16*np.sin(a*3+ph[2])+.12*np.sin(z*31+ph[3])+r.normal(size=n)*.05);add(np.c_[x+np.cos(a)*R*h,y+np.sin(a)*R*h,z*h-.01*h],0 if r.random()<.62 else 2,.75)
    # arbol grande de la plaza
    Q_=np.load(S+'nav_luces.npz');q_,k_=Q_['p'].astype(float),Q_['k'];add(q_[k_==0],0,.62,.050);add(q_[k_>0],2,1.25,.075)
    # guirnaldas de lado a lado en las calles de la plaza
    for (a,b) in(((-534,299),(-287,299)),((-287,299),(-287,540)),((-287,540),(-534,540)),((-534,540),(-534,299)),((-287,540),(-100,734)),((-287,299),(-60,40)),((-534,299),(-640,185))):
        a,b=np.array(a,float),np.array(b,float);l=np.linalg.norm(b-a);d=(b-a)/l;nn=np.array([d[1],-d[0]])
        for s in np.arange(14,l-8,24.):
            q=a+d*s;w=7.2;u=np.linspace(-1,1,36);add(np.c_[q[0]+nn[0]*u*w,q[1]+nn[1]*u*w,6.6-1.1*(1-u*u)],0,1.1)
    return np.concatenate(O).astype('f4')
ARB=(-405.,417.,15.)
_B=None;_L=None
def luces_pueblo(im,c,z,t,k=1.,lamp=1.,dmax=900,Lz=5000.):
    """suma focos (navidad + faroles) con test de profundidad. z a resolucion de salida"""
    global _B,_L
    if _B is None:
        _B=bulbs();P=np.load(S+'pueblo.npz')['lamp'];q=np.c_[P[:,0]+np.cos(P[:,2])*1.7,P[:,1]+np.sin(P[:,2])*1.7,np.full(len(P),7.10)];w=(P[:,3]>=1.1)[:,None];_L=np.c_[q,np.where(w,np.array([[.86,.92,1.]]),np.array([[1.,.60,.24]]))]
    H,W=im.shape[:2]
    def go(p,col,size,I,smin,soft):
        x,y,d=proj(c,p,W,H);q=(d>.6)&(d<dmax*6)&(x>-3)&(x<W+3)&(y>-3)&(y<H+3);x,y,d,co,sz=x[q],y[q],d[q],col[q],size[q];xi,yi=np.clip(np.round(x).astype(int),0,W-1),np.clip(np.round(y).astype(int),0,H-1);v=z[yi,xi]>d-soft;x,y,d,co,sz=x[v],y[v],d[v],co[v],sz[v];pr=sz/d*H/(2*c['t']);sg=np.maximum(pr*.55,smin);E=I*np.pi*np.maximum(pr,.02)**2*np.exp(-d/Lz);splat(im,x,y,co*E[:,None],sg)
    b=_B;tw=1-b[:,8]*(.5+.5*np.sin(b[:,7]*7+t*(2.2+1.7*np.sin(b[:,7]))));go(b[:,:3],b[:,3:6]*tw[:,None],b[:,6],55*k,.62,.55)
    if lamp:go(_L[:,:3],_L[:,3:6],np.full(len(_L),.20),26*lamp,.8,.9)
    return im
def luces_autos(im,c,z,F,k=1.):
    H,W=im.shape[:2];x,y,d=proj(c,F[:,:3],W,H);v=c['o'][None,:2]-F[:,:2];v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-9;fr=np.clip((v*F[:,7:9]).sum(1),0,1)**1.5;q=(d>1)&(x>0)&(x<W-1)&(y>0)&(y<H-1)&(fr>.02);xi,yi=np.clip(x.astype(int),0,W-1),np.clip(y.astype(int),0,H-1);q&=z[yi,xi]>d-1.2;pr=F[:,6]/np.maximum(d,1)*H/(2*c['t']);return splat(im,x[q],y[q],(F[:,3:6]*(130*k*fr*np.pi*pr**2)[:,None])[q],np.maximum(pr*.6,.8)[q])
def baja(n,d,e0=.35,e1=3.4):
    """desvanece la capa de nubes contra el horizonte (evita el corte recto)"""
    a,b=math.sin(math.radians(e0)),math.sin(math.radians(e1));w=np.clip((d[...,2]-a)/(b-a),0,1);w=(w*w*(3-2*w))[...,None];return np.concatenate([n[...,:3]*w,1-(1-n[...,3:])*w],2).astype('f4')
# --- estela de chispas
def chispas(im,c,z,t,pos,R,n=1500,rate=420,life=2.3,k=1.,seed=3,t0=-9,rear=(-1.2,0,.35)):
    """pos(t)->posicion del trineo; particulas doradas que quedan flotando"""
    r=np.random.default_rng(seed);i0=int((t-life-t0)*rate);i1=int((t-t0)*rate);i=np.arange(i0,i1);h=lambda a:(np.sin(i*12.9898+a*78.233)*43758.5453)%1;tb=t0+(i+h(1))/rate;age=t-tb;L=life*(.35+.65*h(2));q=(age>0)&(age<L);tb,age,L=tb[q],age[q],L[q];H_=lambda a:h(a)[q];p=np.array([pos(x) for x in tb]);lp=np.c_[rear[0]-1.6*H_(3),(H_(4)-.5)*1.7,rear[2]+(H_(5)-.5)*.8];p=p+lp@R.T;v=np.c_[H_(6)-.5,H_(7)-.5,H_(8)-.62]*1.1;p=p+v*age[:,None]*np.array([1,1,.9])+.22*np.c_[np.sin(age*3+H_(9)*6),np.cos(age*2.6+H_(10)*6),np.sin(age*2.2+H_(11)*6)]*np.minimum(age,1)[:,None];H,W=im.shape[:2];x,y,d=proj(c,p,W,H);v=(d>.4)&(x>-20)&(x<W+20)&(y>-20)&(y<H+20);xi,yi=np.clip(np.round(x).astype(int),0,W-1),np.clip(np.round(y).astype(int),0,H-1);v&=z[yi,xi]>d-.1;u=age/L;I=(1-u)**1.4*np.minimum(age*12,1)*(.35+.65*np.sin(H_(12)*50+age*22)**2)*(.3+1.7*H_(13)**3);sz=.011+.016*H_(14)**3;pr=sz/np.maximum(d,.4)*H/(2*c['t']);sg=np.clip(pr*.6,.60,9);co=np.array([1.,.62,.22])*(1-.35*H_(15)[:,None])+np.array([.30,.30,.30])*H_(15)[:,None];E=120*k*I*np.pi*np.maximum(pr,.02)**2;return splat(im,x[v],y[v],(co*E[:,None])[v],sg[v])
def haze(rgb,a,z,d,sunrot,L=5200.,k=1.,st=1.,h0=.035):
    q=d.copy();q[...,2]=h0;q/=np.linalg.norm(q,axis=2,keepdims=True);hz=sky(q[::8,::8],sunrot,st);hz=cv2.resize(hz.astype('f4'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR);f=(1-np.exp(-np.minimum(z,1e6)/L))*k;f=np.where(a>.01,f,0)[...,None];return rgb*(1-f)+hz*a[...,None]*f
# --- terminacion
_g=None
def final(lin,exp=.35,grano=.012,vin=.20,seed=0,sat=1.08,cont=.30,look='AgX - Medium High Contrast'):
    o=view(lin,exp,look);H,W=o.shape[:2];y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j];v=1-vin*np.clip((x*x*.8+y*y*.9)-.35,0,2)[...,None];l=(o@np.array([.2126,.7152,.0722]))[...,None];o=(l+(o-l)*sat)*v;o=o-.012;o=o+cont*(o-.40)*np.clip(o,0,1)*(1-np.clip(o,0,1))*2.2
    if grano:r=np.random.default_rng(seed);g=r.standard_normal((H,W)).astype('f4');g=cv2.GaussianBlur(g,(0,0),.75);g/=g.std();lu=np.clip(o.mean(2),0,1);o=o+(g*grano*(.35+1.3*np.sqrt(lu)*(1-lu)))[...,None]
    return (o.clip(0,1)*255+.5).astype('u1')
