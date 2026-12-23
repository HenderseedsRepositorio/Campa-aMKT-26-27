import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from common import *
import mhuman as H,pose as PO
from scipy.sparse import coo_matrix,identity
def subdiv(F,n):
    """subdivision lineal de quads: devuelve F2 y matriz (n2,n)"""
    F=np.asarray(F);e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);es=np.sort(e,1);u,inv=np.unique(es,axis=0,return_inverse=True);inv=inv.ravel();m=len(F);k=len(u)
    r=[];c=[];d=[];r.append(np.arange(n));c.append(np.arange(n));d.append(np.ones(n))
    for j in(0,1):r.append(n+np.arange(k));c.append(u[:,j]);d.append(np.full(k,.5))
    for j in range(4):r.append(n+k+np.arange(m));c.append(F[:,j]);d.append(np.full(m,.25))
    A=coo_matrix((np.concatenate(d),(np.concatenate(r),np.concatenate(c))),(n+k+m,n)).tocsr()
    E=n+inv.reshape(4,m);C=n+k+np.arange(m);F2=np.concatenate([np.stack([F[:,0],E[0],C,E[3]],1),np.stack([E[0],F[:,1],E[1],C],1),np.stack([C,E[1],F[:,2],E[2]],1),np.stack([E[3],C,E[2],F[:,3]],1)]);return F2,A
def compact(F,*arr):
    u,i=np.unique(F,return_inverse=True);return i.reshape(np.shape(F)),u
def vnorm(v,F):
    n=np.zeros_like(v);q=v[F];fn=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]);
    for j in range(4):np.add.at(n,F[:,j],fn)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def dense(W,n,bones):
    D=np.zeros((n,len(bones)))
    for j,b in enumerate(bones):
        l=np.array(W[b]) if b in W and len(W[b]) else np.zeros((0,2))
        if len(l):D[l[:,0].astype(int),j]=l[:,1]
    return D/(D.sum(1,keepdims=True)+1e-12)
def lbs(v,D,M,bones):
    R=np.stack([M[b][0] for b in bones]);T=np.stack([M[b][1] for b in bones]);return np.einsum('nb,bij,nj->ni',D,R,v)+D@T
def boundary(F):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);s=np.sort(e,1);u,i,c=np.unique(s,axis=0,return_index=True,return_counts=True);b=e[i[c==1]];nx={a:b_ for a,b_ in b};L=[]
    while nx:
        a=next(iter(nx));l=[a];b_=nx.pop(a)
        while b_!=a and b_ in nx:l.append(b_);b_=nx.pop(b_)
        L.append(l)
    return L
def sim(o,name,P,frames,pin,settle=30,**k):
    """P: lista de posiciones por clave; frames: cuadro de cada clave"""
    me=o.data;o.shape_key_add(name='Basis')
    for i,p in enumerate(P[1:],1):
        sk=o.shape_key_add(name=f'k{i}');sk.data.foreach_set('co',np.asarray(p,'f4').ravel())
        for q,fr in enumerate(frames):sk.value=1.0 if q==i else 0.0;sk.keyframe_insert('value',frame=fr)
    linear(me.shape_keys)
    if pin is not None:
        g=o.vertex_groups.new(name='pin')
        for w in np.unique(np.round(pin,2)):
            if w>0:g.add(np.where(np.round(pin,2)==w)[0].tolist(),float(w),'REPLACE')
        m=o.modifiers.new('cloth','CLOTH');s=m.settings;s.vertex_group_mass='pin'
        s.quality=k.get('q',7);s.mass=k.get('mass',.3);s.tension_stiffness=s.compression_stiffness=k.get('st',18);s.shear_stiffness=k.get('sh',8);s.bending_stiffness=k.get('be',1.2);s.tension_damping=s.compression_damping=6;s.shear_damping=5;s.bending_damping=.6;s.air_damping=k.get('air',1.5);s.pin_stiffness=k.get('pin',4)
        s.shrink_min=k.get('shrink',-.05);c=m.collision_settings;c.use_collision=True;c.collision_quality=k.get('cq',3);c.distance_min=k.get('dist',.006);c.use_self_collision=k.get('self',True);c.self_distance_min=.005;c.self_friction=4;c.friction=k.get('fr',6)
        m.point_cache.frame_start=1;m.point_cache.frame_end=frames[-1]+settle
    else:
        m=o.modifiers.new('col','COLLISION');o.collision.thickness_outer=k.get('dist',.005);o.collision.thickness_inner=.06;o.collision.cloth_friction=8;o.collision.damping=.6
def linear(id_):
    a=id_.animation_data.action
    try:fc=a.fcurves
    except Exception:
        fc=[f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
    for f in fc:
        for kp in f.keyframe_points:kp.interpolation='LINEAR'
def evalm(o):
    d=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(d);me=e.to_mesh();v=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',v);e.to_mesh_clear();v=v.reshape(-1,3);m=np.array(o.matrix_world);return v@m[:3,:3].T+m[:3,3]
