import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from tren import *
import geo4 as G
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
N3=192;V3=14.5;YAW=math.atan2(-205,-192);P0=np.array([-150.,686.,0.])
NA=168;TA=NA/24.   # llegada desde lejos: cuadros antes del 0, se frena y baja hasta enganchar con la toma
ALT=lambda t:50-5.5*ease(t/8.)+(370*(-t/TA)**1.9 if t<0 else 0)
def pose3(t):
    d=np.array([math.cos(YAW),math.sin(YAW),0]);return P0+d*(V3*t-(1500*(-t/TA)**1.9 if t<0 else 0))+np.array([0,0,ALT(t)])
def INC(t):return math.radians(7)*ease(-t/3.) if t<0 else 0.
def path3(t):return recta(pose3(t),YAW,-math.radians(1.5)+INC(t),math.radians(2.5)*math.sin(t*.7),0.)
def cam3(fr):
    """detras y arriba; sube, se corre al costado y mira cada vez mas hacia abajo"""
    t=fr/24.;u=fr/(N3-1);e=ease(u);R=rz(YAW);p=pose3(t)
    o=np.array([-9.2-14.8*e,-5.2+12.2*e,4.0+17.5*e]);g=np.array([7.5+3.5*e,.6-.6*e,-1.6-6.4*e])
    if fr<0:k=ease(-t/4.5);o=o+k*np.array([-5.,-1.,1.8]);g=g+k*np.array([0,.6,3.0])
    return tuple(p+R@o),tuple(p+R@g),30+2*e
def luces(T,k=1.):
    for ty,l,e,c,s in(('AREA',(7.5,3.2,4.6),420,(1,.66,.36),2.6),('AREA',(-5.0,-3.6,5.0),520,(.50,.66,1),2.4),('AREA',(-5.5,3.5,2.0),170,(1,.62,.34),2.4),('AREA',(10.5,2.5,6.0),900,(1,.70,.45),4.5),('AREA',(9.,-6,5.0),800,(.55,.70,1),4.)):
        o=light(ty,l,e*k,c,s,(l[0]*.45 if l[0]<8.5 else 9.5,0,1.1));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
def escena():
    bpy.ops.wm.open_mainfile(filepath=S+'pueblo.blend')
    for o in list(bpy.data.objects):
        if o.type=='CAMERA':bpy.data.objects.remove(o)
    T=Tren();world(S+'tex/dusk.exr',1.25,math.radians(150));luces(T);sc=bpy.context.scene;sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;return T
class Coches:
    def __init__(s,n=15):
        s.o=[];sc=bpy.context.scene.collection
        for i in range(n):
            o=bpy.data.objects.new(f'mov{i}',None);o.instance_type='COLLECTION';sc.objects.link(o);l=light('SPOT',(0,0,0),900,(1,.90,.74),.08);l.data.spot_size=math.radians(74);l.data.spot_blend=.8;s.o.append((o,l))
    def set(s,t):
        A=G.autos_mov(t)
        for i,(o,l) in enumerate(s.o):
            if i<len(A):
                p,a,k=A[i];o.instance_collection=bpy.data.collections[f'v{k}_auto'];o.location=(p[0],p[1],0);o.rotation_euler=(0,0,a);d=np.array([math.cos(a),math.sin(a)]);q=p+d*2.7;l.location=(q[0],q[1],.75);l.rotation_euler=(Vector((q[0]+d[0]*10,q[1]+d[1]*10,-.6))-Vector(l.location)).to_track_quat('-Z','Y').to_euler();l.data.energy=900
            else:o.location=(0,0,-900);l.data.energy=0
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=escena();K=Coches();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        if len(a)>5 and os.path.exists(S+f'../fr/s3_{f:04d}.exr'):continue
        setup(W,H,spp,film=True);K.set(f/24.);t=f/24.;T.set(t+2.1,path3(t),yaw=-6,nod=8);camera(*cam3(f));t0=time.time();exr(S+f'../fr/s3_{f:04d}.exr');print('>>>',f,round(time.time()-t0,1),flush=True)
