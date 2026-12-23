import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from tren import *
import geo2 as G,cosecha as CO
def luces2(T,k=1.):
    for ty,l,e,c,s in(('AREA',(7.5,3.2,4.6),420,(1,.66,.36),2.6),('AREA',(-5.0,-3.6,4.2),460,(1,.62,.36),2.6),('AREA',(-4.5,4.5,4.0),300,(.50,.66,1),2.4),('AREA',(10.5,2.5,6.0),900,(1,.70,.45),4.5),('AREA',(9.,-6,5.0),900,(1,.64,.40),4.)):
        o=light(ty,l,e*k,c,s,(l[0]*.45 if l[0]<8.5 else 9.5,0,1.1));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
def escena2(tren=True):
    bpy.ops.wm.open_mainfile(filepath=S+'pueblo.blend');CO.campo(coll('LOTE'));O=CO.maquinas(coll('MAQ'));T=None
    if tren:T=Tren();luces2(T)
    world(S+'tex/dusk.exr',1.85,math.radians(150));sc=bpy.context.scene;sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;return T,O
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T,O=escena2();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        out=S+f'../fr/s2_{f:04d}.exr'
        if len(a)>5 and os.path.exists(out):continue
        t=f/24.;setup(W,H,spp,film=True);CO.mover(O,t);T.set(t+7.3,G.path2(t),yaw=-6,nod=10);camera(*G.cam2(f));t0=time.time();exr(out);print('>>>',f,round(time.time()-t0,1),flush=True)
