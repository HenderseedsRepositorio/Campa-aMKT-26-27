from common import *
from mathutils.bvhtree import BVHTree
def curves(name,P,r0=.0006,r1=.0002,mat=None,c=None,attrs=None,rad=None):
    """P (n,k,3) -> pelos de Cycles. attrs: por pelo (n,) o (n,3)"""
    n,k,_=P.shape;cu=bpy.data.hair_curves.new(name);cu.add_curves([k]*n);cu.position_data.foreach_set('vector',P.astype('f4').ravel())
    if rad is None:t=np.linspace(0,1,k);rad=np.broadcast_to(r0+(r1-r0)*t**1.6,(n,k))
    a=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.asarray(rad,'f4').ravel())
    for q,w in (attrs or {}).items():
        w=np.asarray(w,'f4')
        if w.ndim==1:a=cu.attributes.new(q,'FLOAT','CURVE');a.data.foreach_set('value',w)
        else:a=cu.attributes.new(q,'FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[w,np.ones(len(w))].astype('f4').ravel())
    if mat:cu.materials.append(mat)
    o=bpy.data.objects.new(name,cu);(c or bpy.context.scene.collection).objects.link(o);return o
def hairmat(name,col=(.86,.83,.78),rough=.38,var=.10,tr=.35,attr=None,glow=0):
    """pelo: difuso+translucido+brillo; barato y sin ruido"""
    n=newmat(name);h=n('HairInfo') if False else n.n.new('ShaderNodeHairInfo');rnd=h.outputs['Random'];base=n.attr(attr) if attr else col
    c=n.mix(rnd,n.mix(1.0,base,(1-var,)*3,'MULTIPLY'),n.mix(1.0,base,(1+var*.6,)*3,'MULTIPLY'))
    b=n('BsdfPrincipled',Base_Color=c,Roughness=rough);n.set(b,'Specular IOR Level',.55);n.set(b,'Subsurface Weight',0)
    if glow:n.set(b,'Emission Color',c);n.set(b,'Emission Strength',glow)
    t=n('BsdfTranslucent',Color=c);m=n('MixShader');n.set(m,0,tr);n.set(m,1,b);n.set(m,2,t);return n.out(m)
def surf_sample(v,F,n,w=None,rng=None):
    """puntos al azar sobre quads: pos, normal, cara, bariz"""
    rng=rng or np.random.default_rng(0);T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);a=v[T];nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);A=np.linalg.norm(nn,axis=1)/2;p=A.copy()
    if w is not None:p=p*w[T].mean(1)
    p/=p.sum();i=rng.choice(len(T),n,p=p);r=rng.random((n,2));s=np.sqrt(r[:,0]);b=np.stack([1-s,s*(1-r[:,1]),s*r[:,1]],1);P=(a[i]*b[...,None]).sum(1);return P,T[i],b
def noise3(p,f,seed=0):
    """ruido suave vectorial barato (suma de senos)"""
    r=np.random.default_rng(seed);o=np.zeros_like(p)
    for k in range(5):
        d=r.normal(size=(3,3));ph=r.random(3)*6.28;o+=np.sin(p@d.T*f*(1+.5*k)+ph)/(1+.6*k)
    return o/2.4
def bvh(v,F):return BVHTree.FromPolygons([Vector(x) for x in v.tolist()],[tuple(map(int,q)) for q in F],epsilon=0)
def push(P,tree,m):
    """saca puntos de adentro de la malla con margen m (escalar o (n,))"""
    s=P.reshape(-1,3);m=np.broadcast_to(m,P.shape[:-1]).ravel();o=s.copy()
    for i,p in enumerate(s):
        l,n,_,d=tree.find_nearest(p.tolist(),.12)
        if l is None:continue
        k=(p[0]-l[0])*n[0]+(p[1]-l[1])*n[1]+(p[2]-l[2])*n[2]
        if k<m[i]:o[i]=(l[0]+n[0]*m[i],l[1]+n[1]*m[i],l[2]+n[2]*m[i])
    return o.reshape(P.shape)
def grow(roots,dirs,L,k,fld,seed=0):
    """hace crecer pelos siguiendo un campo fld(p,t,d)->dir"""
    n=len(roots);P=np.empty((n,k,3));P[:,0]=roots;d=dirs/np.linalg.norm(dirs,axis=1,keepdims=True);h=np.asarray(L)/(k-1)
    for i in range(1,k):
        d=fld(P[:,i-1],i/(k-1),d);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;P[:,i]=P[:,i-1]+d*np.reshape(h,(-1,1))
    return P
def clump(P,nc,st=.8,seed=0,wave=.006,wl=.07,pw=1.0,curl=1):
    """agrupa en mechones: cada pelo tiende a su guia; la guia ondula"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);n,k,_=P.shape;g=r.choice(n,min(nc,n),replace=False);G=P[g].copy();t=np.linspace(0,1,k)[None,:,None]
    s=np.linalg.norm(np.diff(G,axis=1),axis=2).cumsum(1);s=np.c_[np.zeros(len(G)),s];T=np.gradient(G,axis=1);T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9
    up=r.normal(size=(len(G),1,3));N=np.cross(T,up);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;B=np.cross(T,N);ph=r.random((len(G),1))*6.28;w=wl*(.7+.7*r.random((len(G),1)));am=wave*(.5+r.random((len(G),1)))*np.minimum(1,t[...,0]*3)*np.sign(r.random((len(G),1))-.5)
    a=ph+s/w*6.28;off=(N*np.cos(a)[...,None]+B*np.sin(a)[...,None]*curl)*am[...,None]
    _,i=cKDTree(P[g,0]).query(P[:,0]);f=st*np.clip(t,0,1)**pw;Q=P*(1-f)+(G[i]+(P[:,:1]-G[i][:,:1])*(1-f)*1.0)*f+off[i];return Q,i
def frizz(P,a,f=60,seed=3):
    k=P.shape[1];t=np.linspace(0,1,k)[None,:,None];r=np.random.default_rng(seed);q=P+r.normal(size=(len(P),1,3))*.05;return P+noise3(q.reshape(-1,3),f,seed).reshape(P.shape)*a*t
def fur_tube(name,path,rn,rb,n,L,mat,up=None,closed=False,seed=0,c=None,lay=None,k=5,r0=.00042,curl=.010,wind=(0,0,0),core=None):
    """ribete de piel sobre un tubo eliptico. path (m,3); rn: semieje en 'up', rb: el otro"""
    r=np.random.default_rng(seed);m=len(path);T,N,B=frames(path,up,closed);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([path,path[:1]]) if closed else path,axis=0),axis=1))];u=r.random(n)*d[-1];X=np.vstack([path,path[:1]]) if closed else path;I=lambda A:np.stack([np.interp(u,d,(np.vstack([A,A[:1]]) if closed else A)[:,j]) for j in range(3)],1)
    p,t,no,bi=I(path),I(T),I(N),I(B);a=r.random(n)*2*np.pi;e=no*np.cos(a)[:,None]*rn+bi*np.sin(a)[:,None]*rb;nn=no*np.cos(a)[:,None]/rn+bi*np.sin(a)[:,None]/rb;nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    if not closed:
        en=np.minimum(u,d[-1]-u)/max(rn,rb);cap=np.sqrt(np.clip(1-(1-np.clip(en,0,1))**2,.05,1));e*=cap[:,None];nn=nn+t*((1-np.clip(en,0,1))*np.where(u<d[-1]/2,-1,1))[:,None]*1.2
    root=p+e*.72;ln=L*(.55+.75*r.random(n));w=np.array(wind,float)
    def fld(P,t_,dd):return dd+noise3(P,26,seed)*.55*curl*60*.5+r.normal(size=dd.shape)*.10+np.array([0,0,-.10])+w*t_
    P=grow(root,nn+r.normal(size=nn.shape)*.35,ln,k,fld,seed);P,_=clump(P,max(8,n//22),.55,seed,curl*.35,.03);o=curves(name,P,r0,r0*.35,mat,c)
    v,f=sweep(path,circ(1,14),1,up,closed) if False else sweep_ell(path,rn*.74,rb*.74,up,closed);b=mesh(name+'_n',v,f,core,c=c);return o,b
def sweep_ell(path,a,b,up,closed):
    return sweep(path,circ(a,16,b),1,up,closed)
