import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from tren import *
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
N=108
def camS1(fr):
    """arranca en la cara de Papa Noel y retrocede por el costado de los renos hasta quedar adelante de todos"""
    u=fr/(N-1);e=ease(ease(u*.97+.03)*.55+u*.45) if u>0 else 0;e=min(1,max(0,.018*u+.982*(u**1.75*(1+.75*(1-u)))));x=2.72+(21.6-2.72)*e;y=-1.80-2.9*math.sin(min(1,e*1.25)*math.pi/2)+1.15*max(0,e-.45)/.55;z=2.12+3.55*e**.8
    tg=np.array([.10+8.2*e**.85,-.02+.35*e,1.76-.30*e+.35*e*e]);return (x,y,z),tg,50-15*min(1,e*1.4)
def setup_scene():
    reset();T=Tren();world(S+'tex/dusk_n.exr',1.0,0);
    # llave calida del poniente (adelante-izquierda), contra fria de luna atras
    for ty,l,e,c,s in(('AREA',(13.5,-4.5,6.0),1500,(1,.68,.40),4.5),('AREA',(8.,5.5,5.5),1100,(.50,.66,1),4.),('AREA',(6.5,-3.2,4.2),330,(1,.70,.42),2.2),('AREA',(-4.6,3.6,4.6),420,(.50,.66,1),2.0),('AREA',(3.5,4.5,1.0),60,(1,.62,.45),2.5)):
        o=light(ty,l,e,c,s,(0 if abs(l[0])<7 else l[0]-4,0,1.2));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
    sc=bpy.context.scene;sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;return T
def go(T,fr,W,H,spp,out):
    setup(W,H,spp,film=True);T.set(fr/24+.3,recta((0,0,0)),yaw=6);camera(*camS1(fr));exr(out)
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=setup_scene()
    FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
      if os.path.exists(S+f'../fr/s1_{int(f):04d}.exr') and len(a)>5:continue
      go(T,int(f),W,H,spp,ROOTF+f's1_{int(f):04d}.exr' if False else '/tmp/claude-0/s/039252651263/scratchpad/fr/'+f's1_{int(f):04d}.exr')
