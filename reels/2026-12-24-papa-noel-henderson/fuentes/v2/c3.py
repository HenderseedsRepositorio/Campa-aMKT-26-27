from comp import *
import geo4 as G4
import re
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
src=open(S+'s3.py').read();exec(src[src.index('N3='):src.index('def path3')]);exec(src[src.index('def cam3'):src.index('def luces')])
SUN=-150;ROT=150;sd=(math.cos(math.radians(SUN)),math.sin(math.radians(SUN)),.075)
LZ=(*sd, 1.05,.40,.14, .105,.135,.27, .034,.036,.070, .42,.20,.115, 15000, .10,.11,.17)
CP=[(1100,1800,.36,.020,2300,330,.60,9000,1.25)]
def nub3(F,W,H,tag='s3'):nubes(tag,LZ,CP,[(W,H,cam(*cam3(f)),(5200+6*f/24,-3100,0),None,ROOT+f'nub/{tag}_{f}.bin') for f in F],(.012,22,42000))
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s3'):
    c=cam(*cam3(f));t=f/24;rgb,a,z=load(ROOT+f'fr/s3_{f:04d}.exr');n=rnub(ROOT+f'nub/{tag}_{f}.bin',nw,nh);d=rays(c,ow,oh);bg=sky(d,ROT,.95).astype('f4');n=up(cv2.GaussianBlur(n[...,4:],(0,0),1.3),ow,oh,cv2.INTER_LINEAR);n=baja(n,d);bg=n[...,:3]+n[...,3:]*bg;rgb,a=up(rgb,ow,oh).clip(0),up(a,ow,oh).clip(0,1);z=up(z,ow,oh,cv2.INTER_NEAREST);rgb=haze(rgb,a,z,d,ROT,9500,.94,.80);x=rgb+(1-a[...,None])*bg;x=luces_pueblo(x,c,z,t);x=luces_autos(x,c,z,G4.faros(t));R=rz(YAW);x=chispas(x,c,z,t,pose3,R);x=bloom(x);return x
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub3(F,540,960);out=[]
    for f in F:x=frame(f,W,H,540,960,W,H);o=final(x,.55,seed=f);Image.fromarray(o).save(S+f'c3_{f}.png');out.append(cv2.resize(o,(562,1000),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+'v.jpg',quality=92)
