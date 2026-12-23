from comp import *
src=open(S+'s1.py').read();exec(src[src.index('def ease'):src.index('def setup_scene')])
luz=(1,.10,.12, 1.05,.36,.115, .115,.140,.26, .030,.034,.070, .50,.235,.13, 11000, .085,.105,.19)
capas=[(430,900,.60,.045,760,150,.50,4200,1.0),(700,1260,.30,.035,900,170,.55,3300,1.1)]
MOON=(170.6,6.4,6.2)
def nub1(F,W,H,tag='s1'):
    L=[]
    for f in F:
        _,_,z=load(ROOT+f'fr/s1_{f:04d}.exr');q=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST);q.astype('f4').tofile(ROOT+f'nub/{tag}z{f}.bin');L.append((W,H,cam(*camS1(f)),(2600+30*f/24,1500,1003-3*f/24),ROOT+f'nub/{tag}z{f}.bin',ROOT+f'nub/{tag}_{f}.bin'))
    nubes(tag,luz,capas,L,(.020,3,30000))
def pos1(t):return np.array([30*(t-_T),0,0])
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s1'):
    global _T
    c=cam(*camS1(f));t=f/24;_T=t;rgb,a,z=load(ROOT+f'fr/s1_{f:04d}.exr');n=rnub(ROOT+f'nub/{tag}_{f}.bin',nw,nh);d=rays(c,ow,oh);bg=sky(d,0,.62).astype('f4')*np.array([.92,.98,1.12],'f4');bg+=stars(c,ow,oh,4200,k=.55,emin=5,emax=22);mo,ma,_=moon(c,ow,oh,*MOON,rad=1.55);bg=bg*(1-ma[...,None])+(mo*np.array([1.,.94,.82],'f4')+bg*.5)*ma[...,None]
    N_=up(cv2.GaussianBlur(n,(0,0),.7),ow,oh,cv2.INTER_LINEAR);bg=N_[...,4:7]+N_[...,7:]*bg;rgb,a=up(rgb,ow,oh).clip(0),up(a,ow,oh).clip(0,1);z=up(z,ow,oh,cv2.INTER_NEAREST);x=N_[...,:3]+N_[...,3:4]*(rgb+(1-a[...,None])*bg);x=chispas(x,c,z,t,pos1,np.eye(3),rate=300,life=.9,k=.8,rear=(-1.6,0,.3));return bloom(x)
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub1(F,432,768);out=[]
    for f in F:o=final(frame(f,W,H,432,768,W*1,H*1),.35,grano=.012,seed=f);out.append(cv2.resize(o,(405,720),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+'v.jpg',quality=92)
