from comp import *
import geo2 as G
SUN=-150;ROT=150;sd=(math.cos(math.radians(SUN)),math.sin(math.radians(SUN)),.075)
LZ=(*sd,1.10,.42,.15,.105,.135,.27,.034,.036,.070,.27,.18,.17,15000,.085,.10,.17)
CP=[(1100,1800,.36,.020,2300,330,.60,9000,1.25)]
MOON=(36.5,10.6,5.4)
def nub2(F,W,H,tag='s2'):nubes(tag,LZ,CP,[(W,H,cam(*G.cam2(f)),(5200+6*f/24,1900,0),None,ROOT+f'nub/{tag}_{f}.bin') for f in F],(.012,22,42000))
def _fbm(n,seed):
    r=np.random.default_rng(seed);o=np.zeros((n,n),'f4');a=1.
    for k in(4,8,16,32,64):o+=a*cv2.resize(r.standard_normal((k,k)).astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC);a*=.58
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j];q=np.exp(-(x*x+y*y)*3.1)*np.clip(1-(x*x+y*y),0,1);o=(o-o.mean())/o.std();return (q*np.clip(.62+.42*o,0,1.6)).astype('f4')
_T=None
def polvo2(im,c,z,t,k=1.):
    """polvo y granza: nubes blandas en 3D detras de la cola y adelante del cabezal, alumbradas por los faros"""
    global _T
    if _T is None:_T=[_fbm(160,s) for s in range(8)]
    r=np.random.default_rng(5);H,W=im.shape[:2];P=[];wind=np.array([-.55,.95,.0])*.8
    for m in(0,1):
        for src,(loc,rate,life,r0,gr,al,up_) in enumerate((((-4.7,0,1.25),5.0,7.5,.75,1.05,.20,.30),((4.4,0,.8),7.0,2.8,.55,.95,.16,.42))):
            i0=int((t+20-life)*rate)-1;i1=int((t+20)*rate)
            for i in range(i0,i1+1):
                q=np.random.default_rng(i*7+m*100003+src*1009);j=q.random(8);tb=i/rate-20+j[0]/rate;u=t-tb
                if u<=0 or u>life:continue
                p0,_=G.maq(m,tb);y=(j[1]-.5)*(2.4 if src==0 else 8.6);b=p0+np.r_[G.UH*(loc[0]+(j[2]-.5)*1.2)+G.LH*y,loc[2]];b=b+wind*u*(.6+.5*j[3])+np.array([0,0,up_*(u**.8)*(.6+.8*j[4])]);b[:2]+=-G.UH*(1.6*(1-math.exp(-1.4*u)) if src==0 else 0);rad=r0+gr*u**.75*(.75+.5*j[5]);a=al*(1-u/life)**1.4*min(1,u*3);pm,_=G.maq(m,t);rel=b-pm;fu=rel[:2]@G.UH;lf=rel[:2]@G.LH
                fr=np.clip((fu-1.5)/3,0,1);dl=math.hypot(fu-3.0,lf*.8,);li=fr*5.5/(1+(dl/3.2)**2);dr=math.hypot(fu+4.6,lf);li+=(1-fr)*.95/(1+(dr/2.6)**2);P.append((b,rad,a,li,int(j[6]*8),int(j[7]*4)))
    X=np.array([p[0] for p in P]);x,y,d=proj(c,X,W,H);f=H/(2*c['t']);z=cv2.medianBlur(np.minimum(z,1e5).astype('f4'),5)
    for i in np.argsort(-d):
        b,rad,a,li,ti,ro=P[i]
        if d[i]<3:continue
        s=rad*1.9/d[i]*f;n=int(2*s)
        if n<3 or x[i]<-s or x[i]>W+s or y[i]<-s or y[i]>H+s:continue
        T=np.rot90(_T[ti],ro);T=cv2.resize(T,(n,n),interpolation=cv2.INTER_AREA if n<160 else cv2.INTER_LINEAR);x0,y0=int(x[i]-n/2),int(y[i]-n/2);a0,b0=max(0,x0),max(0,y0);a1,b1=min(W,x0+n),min(H,y0+n)
        if a1<=a0 or b1<=b0:continue
        T=T[b0-y0:b1-y0,a0-x0:a1-x0];zz=z[b0:b1,a0:a1];so=np.clip((zz-d[i]+rad*.8)/(1.6*rad),0,1);al=(T*a*k*so)[...,None].clip(0,.95);col=np.array([.205,.158,.140])*1.12+np.array([1.,.76,.44])*li*.78;im[b0:b1,a0:a1]=im[b0:b1,a0:a1]*(1-al)+col.astype('f4')*al
    return im
def haces(im,c,z,t,k=1.):
    """haz de los faros en el aire con polvo + destellos de balizas"""
    X=[];C=[];Sg=[];H,W=im.shape[:2];f=H/(2*c['t'])
    for m in(0,1):
        p,_=G.maq(m,t)
        for y in(.75,-.75):
            for u in np.linspace(.4,13,34):b=p+np.r_[G.UH*(3.05+u)+G.LH*(y*(1+u*.28)),3.85-u*.255];X.append(b);C.append(np.array([1.,.80,.50])*1.30*k/(1+(u/2.6)**1.6));Sg.append(.10+.150*u)
    X=np.array(X);C=np.array(C);Sg=np.array(Sg);x,y,d=proj(c,X,W,H);xi,yi=np.clip(x.astype(int),0,W-1),np.clip(y.astype(int),0,H-1);q=(x>-60)&(x<W+60)&(y>-60)&(y<H+60);s=Sg/d*f;h,w=H//2,W//2;g=np.zeros((h,w,3),'f4');E=C*(.40*(s/2)**2*.30)[:,None]*2*np.pi*.10;splat(g,x[q]/2,y[q]/2,E[q],np.minimum(s[q]/2,12.5));im+=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
    L=[]
    for m,(k_,_,_) in enumerate(G.MAQ):
        p,_=G.maq(m,t);w3=lambda a,b,h:p+np.r_[G.UH*a+G.LH*b,h]
        if k_=='c':L+=[(w3(1.35,.78,4.12),(1,.42,.05),.17*max(0,math.sin(t*9+m*2))**3*3),(w3(-4.52,.37,2.75),(1,.90,.72),.12*2.2),(w3(-4.52,-.37,2.75),(1,.90,.72),.12*2.2),(w3(-4.55,1.3,2.08),(1,.05,.03),.10),(w3(-4.55,-1.3,2.08),(1,.05,.03),.10)]+[(w3(2.98,y,3.90),(1,.90,.70),.11) for y in(-.92,-.62,-.32,.32,.62,.92)]
        else:L+=[(w3(-.9,.7,3.28),(1,.42,.05),.15*max(0,math.sin(t*8+1))**3*3)]
    p=np.array([l[0] for l in L]);x,y,d=proj(c,p,W,H);xi,yi=np.clip(x.astype(int),0,W-1),np.clip(y.astype(int),0,H-1);q=(x>0)&(x<W)&(y>0)&(y<H)&(z[yi,xi]>d-1.);pr=.09/d*f;E=np.array([np.array(l[1])*l[2] for l in L])*(60*np.pi*pr**2)[:,None]*6;return splat(im,x[q],y[q],E[q],np.maximum(pr*.7,.9)[q])
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s2'):
    c=cam(*G.cam2(f));t=f/24;rgb,a,z=load(ROOT+f'fr/{tag}_{f:04d}.exr');n=rnub(ROOT+f'nub/{tag}_{f}.bin',nw,nh);d=rays(c,ow,oh);bg=sky(d,ROT,.80).astype('f4')*np.array([.94,.99,1.10],'f4');bg+=stars(c,ow,oh,2600,k=.30,emin=14,emax=50);mo,ma,_=moon(c,ow,oh,*MOON,rad=1.35);bg=bg*(1-ma[...,None])+(mo*np.array([1.,.86,.66],'f4')+bg*.6)*ma[...,None];n=up(cv2.GaussianBlur(n[...,4:],(0,0),1.3),ow,oh,cv2.INTER_LINEAR);n=baja(n,d);bg=n[...,:3]+n[...,3:]*bg
    rgb,a=up(rgb,ow,oh).clip(0),up(a,ow,oh).clip(0,1);z=up(z,ow,oh,cv2.INTER_NEAREST);rgb=haze(rgb,a,z,d,ROT,8500,.94,.80);x=rgb+(1-a[...,None])*bg;x=luces_pueblo(x,c,z,t,dmax=4000,Lz=9000.) if True else x;x=polvo2(x,c,z,t);x=haces(x,c,z,t);p,R=G.C2.at(G.S2+G.V2*t);x=chispas(x,c,z,t,G.pos2,R,rate=330,life=2.0,k=.62);return bloom(x)
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub2(F,432,768);out=[]
    for f in F:o=final(frame(f,W,H,432,768,W,H),.55,grano=.010,seed=f);out.append(cv2.resize(o,(540,960),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+(sys.argv[4] if len(sys.argv)>4 else 'v.jpg'),quality=92)
