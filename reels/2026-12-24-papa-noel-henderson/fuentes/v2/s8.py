import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from tren import *
import geo8 as G,real,galpon as GA,perro_b as PE,pueblo_b as PB
from s3 import luces
def luces4(T,k=1.):
    for ty,l,e,c,s in(('AREA',(7.5,-4.6,3.0),900,(1,.70,.42),3.),('AREA',(-4.5,4.2,5.0),620,(.50,.66,1),2.6),('AREA',(13.,-5.5,2.5),1500,(1,.70,.42),4.),('AREA',(10.,5,6.0),900,(.55,.70,1),4.),('AREA',(1.5,-4.8,.2),420,(1,.74,.48),2.4),('AREA',(9.,-5.0,-2.5),700,(1,.74,.48),4.)):
        o=light(ty,l,e*k,c,s,(l[0]*.45 if l[0]<9 else 9.,0,1.2));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
PERROS=(('RINGO',(7.35,-14.2),70),('PATTY',(8.75,-15.3),84),('WINSTON',(10.35,-13.4),104),('ELVIS',(11.9,-13.0),112))
def escena():
    bpy.ops.wm.open_mainfile(filepath=S+'pueblo.blend');sc=bpy.context.scene
    # saca arboles del predio
    o=bpy.data.objects['arboles'];n=len(o.data.vertices);p=np.empty(n*3,'f4');o.data.vertices.foreach_get('co',p);p=p.reshape(-1,3);q=(p-G.GO)@G.RG;k=(q[:,0]>-32)&(q[:,0]<58)&(q[:,1]>-60)&(q[:,1]<27);a=np.empty(n*3,'f4');at=o.data.attributes['scl'].data;at.foreach_get('vector',a);a=a.reshape(-1,3);a[k]=1e-4;at.foreach_set('vector',a.ravel());print('arboles fuera del predio',int(k.sum()))
    # alamos del perimetro
    r=np.random.default_rng(12);P=[]
    for x in np.arange(-30,60,4.1):P.append((x+r.normal()*.4,29+r.normal()*.5,r.uniform(9.5,14.5)))
    for y in np.arange(-20,28,4.3):(P.append((-31+r.normal()*.4,y,r.uniform(9,13.5))) if y>2 else None);P.append((60+r.normal()*.4,y,r.uniform(9,13.5)))
    P=np.array(P);W=G.L2W(np.c_[P[:,:2],0*P[:,0]]);h=P[:,2];c=coll('alamos');PB.scatter('alamos',W,np.c_[0*h,0*h,r.random(len(h))*6.28],np.c_[h*1.15,h*1.15,h],np.full(len(h),6),bpy.data.collections['v_arbol'],c)
    with bpy.data.libraries.load(S+'galpon.blend') as (A,B):B.collections=['galpon']
    g=bpy.data.collections['galpon']
    for e in [o for o in g.objects if o.name.startswith('silo')]:   # el predio real no tiene silos a la derecha
        for o in list(e.children_recursive)+[e]:bpy.data.objects.remove(o)
    for o in g.objects:   # el mastil que tapaba el logo pasa a la derecha
        n=o.name.split('.')[0];b=[Vector(c) for c in o.bound_box];x=sum(v.x for v in b)/8+o.location.x
        if n=='tela2' or (n in('mast','bo','ba') and 13.5<x<16.5):o.location.x+=45.
    sc.collection.children.link(g);root=bpy.data.objects.new('GALPON',None);sc.collection.objects.link(root);root.matrix_world=M4(G.RG,G.GO);T_=[]
    for o in g.objects:
        if o.parent is None:o.parent=root
        if o.name.startswith('tela'):T_.append(o)
    O=[];nu,nv=26,50;U,V=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij')
    for o in sorted(T_,key=lambda q:q.name):x,y=o['b'];O.append((o,x,y,U.ravel(),V.ravel(),int(o.name[4])))
    GA.luces_g(root,1.0);w=light('AREA',(-6,-46,15),15000,(1,.58,.32),14,(8,-8,0));w.parent=root
    for x,y,z in G.FAR[(np.arange(len(G.FAR))//2)%2==0]:
        l=light('POINT',(x,y,z+.25),55,(1,.60,.28),.12);l.parent=root
    v=np.concatenate([np.array([(-.09,-.09,0),(.09,-.09,0),(.09,.09,0),(-.09,.09,0),(-.09,-.09,.3),(.09,-.09,.3),(.09,.09,.3),(-.09,.09,.3)])+[x,y,.02] for x,y,z in G.FAR]);f=[[8*i+k for k in q] for i in range(len(G.FAR)) for q in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))];mesh('farolito',v,f,emit('farolito',(1,.62,.26),7),smooth=False).parent=root
    D=[];cp=coll('perros');M=PE.matsP()
    for n,(x,y),a in PERROS:
        E,H,C=PE.perro(n,cp,M);E.parent=root;E.location=(x,y,.035);E.rotation_euler=(0,0,math.radians(a));D.append((n,E,H,C))
    T=Tren();real.aplicar();luces4(T,.17);world(S+'tex/dusk.exr',1.35,math.radians(150));sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;return T,O,D
def cuadro(T,O,D,f):
    t=f/24.;yw,nd=G.gira4(t);T.set(t+4.0,G.C4.path(G.d4(t)),yaw=yw,nod=nd,wave=1.15);GA.ondear(O,t+3);bpy.context.view_layer.update()
    for i,(n,E,H,C) in enumerate(D):
        p,_=G.C4.at(G.d4(max(0,t-.10-.05*i))+3.5);PE.mirar(E,H,p,80);w=[3.2,4.3,3.6,2.6][i];C.rotation_euler=(0,math.radians([0,14,10,26][i]),math.radians([22,30,30,20][i])*math.sin(2*math.pi*w*t+i))
        if n=='PATTY':E.location.z=.035+.05*abs(math.sin(2*math.pi*2.1*t))
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T,O,D=escena();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        out=S+f'../fr/s8_{f:04d}.exr'
        if len(a)>5 and os.path.exists(out):continue
        setup(W,H,spp,film=True);cuadro(T,O,D,f);camera(*G.cam4(f));t0=time.time();exr(out);print('>>>',f,round(time.time()-t0,1),flush=True)
