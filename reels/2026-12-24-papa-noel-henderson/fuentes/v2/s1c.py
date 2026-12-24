import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from tren import *
import geo1 as G,real
LUZ=(('AREA',(12.5,-8.5,6.5),1350,(1,.76,.56),1.6),('AREA',(8.,5.5,5.5),330,(.50,.66,1),4.),('AREA',(6.0,-5.2,4.4),110,(1,.74,.50),1.2),('AREA',(-4.6,3.6,4.6),620,(.55,.70,1),1.4),('AREA',(3.5,4.5,1.0),20,(1,.62,.45),2.5))
TAG=os.environ.get('TAG','s1c')
def setup_scene():
    reset();T=Tren();real.aplicar();world(S+'tex/dusk_n.exr',.55,0);
    # llave calida del poniente (adelante-izquierda), contra fria de luna atras
    for ty,l,e,c,s in LUZ:
        o=light(ty,l,e,c,s,(0 if abs(l[0])<7 else l[0]-4,0,1.2));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
    sc=bpy.context.scene;sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;return T
def go(T,fr,W,H,spp,out):
    setup(W,H,spp,film=True);T.set(fr/24+.3,recta((0,0,0)),yaw=6-5*G.ease((fr/24-1.2)/2));camera(*G.cam1(fr));exr(out)
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=setup_scene()
    FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
      if os.path.exists(S+f'../fr/{TAG}_{int(f):04d}.exr') and len(a)>5:continue
      go(T,int(f),W,H,spp,ROOTF+f's1b_{int(f):04d}.exr' if False else '/tmp/claude-0/s/039252651263/scratchpad/fr/'+f'{TAG}_{int(f):04d}.exr')
