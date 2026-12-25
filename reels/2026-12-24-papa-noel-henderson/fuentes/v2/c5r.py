from comp import *
from gmixr import gmix
import geo4 as G4,geo5 as V
SUN=-150;ROT=150;sd=(math.cos(math.radians(SUN)),math.sin(math.radians(SUN)),.075)
LZ=(*sd,1.05,.40,.14,.105,.135,.27,.034,.036,.070,.34,.18,.14,15000,.10,.11,.17)
CP=[(1100,1800,.36,.020,2300,330,.60,9000,1.25)]
def nub5(F,W,H,tag='s5r'):nubes(tag,LZ,CP,[(W,H,cam(*V.cam5(f)),(900+6*f/24,2500,0),None,ROOT+f'nub/{tag}_{f}.bin') for f in F],(.012,22,42000))
def rafaga(im,c,z,t,t0,p0,R,n=900,seed=11,k=1.):
    """chispas que saltan del piso al tocar"""
    u=t-t0
    if u<=0 or u>1.6:return im
    r=np.random.default_rng(seed);a=r.random(n)*6.283;v=np.c_[np.cos(a)*r.uniform(.4,3.2,n)-1.2,np.sin(a)*r.uniform(.4,3.0,n),r.uniform(.6,4.6,n)]@R.T;L=r.uniform(.35,1.5,n);q=u<L;p=p0+np.c_[r.uniform(-1.3,1.2,n),r.choice([-1,1],n)*r.uniform(.30,.62,n),np.full(n,.03)]@R.T+v*(1-np.exp(-1.6*u))/1.6;p[:,2]-=2.1*u*u*r.uniform(.5,1.,n);p[:,2]=np.abs(p[:,2]);H,W=im.shape[:2];x,y,d=proj(c,p,W,H);q&=(d>.4)&(x>0)&(x<W-1)&(y>0)&(y<H-1);xi,yi=np.clip(x.astype(int),0,W-1),np.clip(y.astype(int),0,H-1);q&=z[yi,xi]>d-.15;pr=(.010+.014*r.random(n)**3)/np.maximum(d,.4)*H/(2*c['t']);I=(1-u/L).clip(0)**1.3*(.3+1.7*r.random(n)**3);E=(np.pi*pr**2*34*k*I)[:,None]*np.array([1,.62,.24]);return splat(im,x[q],y[q],E[q],np.maximum(pr*.62,.8)[q])
def polvo(im,c,z,t,k=1.):
    """tierra y pasto levantados por patines y pezuñas"""
    r=np.random.default_rng(5);H,W=im.shape[:2];tb=np.arange(V.TD-.55,V.TS-.15,.028);j=r.random((len(tb),6));S_=[]
    for i,b in enumerate(tb):
        u=t-b
        if u<=0 or u>2.4:continue
        lead=b<V.TD;p,R=V.at5(b,(14.2 if lead else 0)+(j[i,0]-.5)*2.4-(0 if lead else .9));vv=V.vel(b)/13;p=p+R@np.array([0,(j[i,1]-.5)*1.5,.08])+R@np.array([vv*1.5,(j[i,2]-.5)*1.1,.35+.5*j[i,3]])*(1-math.exp(-1.7*u))/1.7;S_.append((p,.22+.75*u**.7,(1-u/2.4)**1.6*min(1,u*7)*(.35+.65*vv)))
    if not S_:return im
    P=np.array([s[0] for s in S_]);x,y,d=proj(c,P,W,H);o=np.argsort(-d);h,w=H//2,W//2;al=np.zeros((h,w),'f4');z4=z[::2,::2][:h,:w];g=np.random.default_rng(9).standard_normal((h//9+2,w//9+2)).astype('f4');yy,xx=np.mgrid[0:h,0:w]
    for i in o:
        if d[i]<.7:continue
        s=S_[i][1]/d[i]*h/(2*c['t']);X,Y=x[i]/2,y[i]/2;m=int(3*s)+2;x0,x1,y0,y1=max(0,int(X-m)),min(w,int(X+m)),max(0,int(Y-m)),min(h,int(Y+m))
        if x1<=x0 or y1<=y0:continue
        q=np.exp(-(((xx[y0:y1,x0:x1]-X)/s)**2+((yy[y0:y1,x0:x1]-Y)/(s*.7))**2)/2)*S_[i][2]*.085*k*np.clip((z4[y0:y1,x0:x1]-d[i]+S_[i][1])/(2*S_[i][1]),0,1)*min(1,(d[i]-.7)/1.5);al[y0:y1,x0:x1]=1-(1-al[y0:y1,x0:x1])*(1-q)
    al=cv2.resize(cv2.GaussianBlur(al,(0,0),.9),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None];return im*(1-al)+np.array([.34,.235,.155],'f4')*al
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s5r'):
    c=cam(*V.cam5(f));t=f/24;rgb,a,z=gmix(f);n=rnub(ROOT+f'nub/{tag}_{f}.bin',nw,nh);d=rays(c,ow,oh);bg=sky(d,ROT,.62).astype('f4');bg+=stars(c,ow,oh,2600,k=.34,emin=14,emax=50);n=up(cv2.GaussianBlur(n[...,4:],(0,0),1.3),ow,oh,cv2.INTER_LINEAR);n=baja(n,d);bg=n[...,:3]+n[...,3:]*bg
    rgb,a=up(rgb,ow,oh).clip(0),up(a,ow,oh).clip(0,1);z=up(z,ow,oh,cv2.INTER_NEAREST);rgb=haze(rgb,a,z,d,ROT,9500,.94,.72);x=rgb+(1-a[...,None])*bg;x=luces_pueblo(x,c,z,t);x=luces_autos(x,c,z,G4.faros(t+20.));x=polvo(x,c,z,t)
    x=chispas(x,c,z,t,lambda q:V.at5(q)[0],V.at5(t)[1],rate=420,life=2.3,k=.55 if t<V.TS else .55*max(0,1-(t-V.TS)/1.5));p,R=V.at5(V.TD);x=rafaga(x,c,z,t,V.TD,p,R);p,R=V.at5(V.TD-.9,14.2);x=rafaga(x,c,z,t,V.TD-1.08,p,R,300,12,.7);return bloom(x)
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub5(F,432,768);out=[]
    for f in F:o=final(frame(f,W,H,432,768,W,H),.50,grano=.010,seed=f);out.append(cv2.resize(o,(450,800),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+(sys.argv[4] if len(sys.argv)>4 else 'v.jpg'),quality=92)
