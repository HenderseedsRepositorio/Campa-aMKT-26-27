from comp import *
import geo8 as G
SUN=-150;ROT=150;sd=(math.cos(math.radians(SUN)),math.sin(math.radians(SUN)),.075)
LZ=(*sd, 1.10,.42,.15, .105,.135,.27, .034,.036,.070, .20,.16,.20, 15000, .085,.10,.17)
CP=[(1100,1800,.36,.020,2300,330,.60,9000,1.25)]
MOON=(119.6,24.6,6.4)
def nub8(F,W,H,tag='s8'):nubes(tag,LZ,CP,[(W,H,cam(*G.cam4(f)),(2200+6*f/24,900,0),None,ROOT+f'nub/{tag}_{f}.bin') for f in F],(.012,22,42000))
_G=None
def guirn():
    r=np.random.default_rng(3);x=np.arange(-18,18.01,.34);z=6.22-.22*np.abs(np.sin((x+18)/3*np.pi));p=np.c_[x,np.full(len(x),-.42),z];pal=np.array([(1,.60,.24),(1,.14,.06),(1,.60,.24),(.12,.80,.22),(1,.60,.24),(.18,.36,1.)]);c=pal[np.arange(len(x))%6];return G.L2W(p),c,r.random(len(x))*6.28
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s8',st=1.):
    global _G
    c=cam(*G.cam4(f));t=f/24;rgb,a,z=load(ROOT+f'fr/s8_{f:04d}.exr');n=rnub(ROOT+f'nub/{tag}_{f}.bin',nw,nh);d=rays(c,ow,oh);bg=sky(d,ROT,.80).astype('f4')*np.array([.94,.99,1.10],'f4');bg+=stars(c,ow,oh,2600,k=.30,emin=14,emax=50);mo,ma,_=moon(c,ow,oh,*MOON,rad=1.35);bg=bg*(1-ma[...,None])+(mo*np.array([1.,.94,.82],'f4')+bg*.6)*ma[...,None];n=up(cv2.GaussianBlur(n[...,4:],(0,0),1.3),ow,oh,cv2.INTER_LINEAR);n=baja(n,d);bg=n[...,:3]+n[...,3:]*bg
    rgb,a=up(rgb,ow,oh).clip(0),up(a,ow,oh).clip(0,1);z=up(z,ow,oh,cv2.INTER_NEAREST);rgb=haze(rgb,a,z,d,ROT,7000,.9,.8);x=rgb+(1-a[...,None])*bg;x=luces_pueblo(x,c,z,t)
    if _G is None:_G=guirn()
    p,co,ph=_G;px,py,dz=proj(c,p,ow,oh);q=(dz>1)&(px>-5)&(px<ow+5)&(py>-5)&(py<oh+5);pr=.035/dz*oh/(2*c['t']);E=(60*np.pi*pr**2*(1-.35*(.5+.5*np.sin(ph*9+t*3))))[:,None]*co;splat(x,px[q],py[q],E[q],np.maximum(pr*.6,.8)[q])
    fp=G.L2W(G.FAR*[1,1,0]+[0,0,.2]);px,py,dz=proj(c,fp,ow,oh);q=(dz>1)&(px>-5)&(px<ow+5)&(py>-5)&(py<oh+5);pr=.10/dz*oh/(2*c['t']);splat(x,px[q],py[q],(9*np.pi*pr**2*(1-.18*np.sin(t*7+np.arange(len(fp))*2.3)))[q][:,None]*np.array([1,.62,.26]),np.maximum(pr*.6,.8)[q])
    x=chispas(x,c,z,t,G.pos4,G.C4.at(G.d4(t))[1],rate=460,life=2.2,k=1.);return bloom(x)
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub8(F,540,960);out=[]
    for f in F:o=final(frame(f,W,H,540,960,W,H),.45,grano=.012,seed=f);out.append(cv2.resize(o,(450,800),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+'v.jpg',quality=92)
