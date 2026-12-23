import bpy,numpy as np,math,os,sys,time
from mathutils import Vector,Matrix
S='/tmp/claude-0/s/039252651263/scratchpad/b3d/'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for a in('cycles',):
        try:bpy.ops.preferences.addon_enable(module=a)
        except Exception:pass
def coll(name,link=True):
    c=bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if link and c.name not in bpy.context.scene.collection.children:bpy.context.scene.collection.children.link(c)
    return c
def mesh(name,v,f,mat=None,smooth=True,uv=None,attrs=None,c=None,fmat=None,sharp=None):
    """v (n,3), f: (m,3|4) array o lista de listas"""
    me=bpy.data.meshes.new(name);v=np.asarray(v,'f4')
    if isinstance(f,np.ndarray) and f.ndim==2:
        k=f.shape[1];f=f.astype('i4');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());sz=np.full(len(f),k,'i4');fl=f.ravel()
        if k==4:
            dg=f[:,2]==f[:,3]
            if dg.any():sz[dg]=3;ms_=np.ones(f.shape,bool);ms_[dg,3]=0;fl=f[ms_]
        me.loops.add(len(fl));me.loops.foreach_set('vertex_index',fl);me.polygons.add(len(f));me.polygons.foreach_set('loop_start',(np.cumsum(sz)-sz).astype('i4'))
    else:me.from_pydata(v.tolist(),[],[list(map(int,q)) for q in f])
    if uv is not None:
        l=me.uv_layers.new(name='UVMap');uv=np.asarray(uv,'f4')
        if len(uv)==len(v):
            li=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li);uv=uv[li]
        l.data.foreach_set('uv',uv.ravel())
    for k,a in (attrs or {}).items():
        a=np.asarray(a,'f4')
        if a.ndim==1:at=me.attributes.new(k,'FLOAT','POINT');at.data.foreach_set('value',a)
        elif a.shape[1]==3:at=me.attributes.new(k,'FLOAT_VECTOR','POINT');at.data.foreach_set('vector',a.ravel())
        else:at=me.attributes.new(k,'FLOAT_COLOR','POINT');at.data.foreach_set('color',a.ravel())
    me.update(calc_edges=True);me.validate()
    if smooth:me.shade_smooth()
    if sharp:me.set_sharp_from_angle(angle=math.radians(sharp))
    ms=mat if isinstance(mat,(list,tuple)) else [mat] if mat else []
    for m in ms:me.materials.append(m)
    if fmat is not None:me.polygons.foreach_set('material_index',np.asarray(fmat,'i4'))
    o=bpy.data.objects.new(name,me);(c or bpy.context.scene.collection).objects.link(o);return o
def joinm(parts):
    """parts: [(v,f)] mismas caras -> v,f"""
    V=[];F=[];n=0
    for v,f in parts:V.append(np.asarray(v,'f4'));F.append(np.asarray(f)+n);n+=len(v)
    return np.concatenate(V),np.concatenate(F)
def gridf(nu,nv,cu=False,cv=False):
    i=np.arange(nu if cu else nu-1)[:,None];j=np.arange(nv if cv else nv-1)[None];I=lambda a,b:(a%nu)*nv+(b%nv)
    return np.stack([I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1)],-1).reshape(-1,4)
def spline(p,n=100,closed=False,k=3):
    from scipy.interpolate import splprep,splev
    p=np.asarray(p,float)
    if closed:p=np.vstack([p,p[:1]])
    t,_=splprep(p.T,s=0,k=min(k,len(p)-1),per=closed);u=np.linspace(0,1,n,endpoint=not closed);return np.array(splev(u,t)).T
def frames(P,up=None,closed=False):
    P=np.asarray(P,float);T=np.gradient(P,axis=0) if not closed else np.roll(P,-1,0)-np.roll(P,1,0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    N=np.zeros_like(T)
    if up is not None:
        up=np.asarray(up,float);up=np.broadcast_to(up,T.shape);N=up-(up*T).sum(1,keepdims=True)*T;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    else:
        a=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([1.,0,0]);n=a-a@T[0]*T[0];n/=np.linalg.norm(n)
        for i in range(len(T)):
            n=n-n@T[i]*T[i];n/=np.linalg.norm(n)+1e-12;N[i]=n
    return T,N,np.cross(T,N)
def sweep(P,prof,scale=1,up=None,closed=False,caps=True,twist=0):
    """prof (k,2) cerrado en (N,B)"""
    P=np.asarray(P,float);T,N,B=frames(P,up,closed);prof=np.asarray(prof,float);s=np.broadcast_to(np.asarray(scale,float).reshape(-1,1) if np.ndim(scale) else np.array([[scale]],float),(len(P),1))
    if np.ndim(twist) or twist:
        a=np.broadcast_to(np.asarray(twist,float),(len(P),));N,B=N*np.cos(a)[:,None]+B*np.sin(a)[:,None],B*np.cos(a)[:,None]-N*np.sin(a)[:,None]
    v=(P[:,None]+(prof[None,:,0:1]*N[:,None]+prof[None,:,1:2]*B[:,None])*s[:,None]).reshape(-1,3)
    f=gridf(len(P),len(prof),closed,True)
    if caps and not closed:
        k=len(prof);v=np.vstack([v,P[:1],P[-1:]]);a=len(v)-2;j=np.arange(k);c0=np.stack([np.full(k,a),j,(j+1)%k,(j+1)%k],1);c1=np.stack([np.full(k,a+1),(j+1)%k+(len(P)-1)*k,j+(len(P)-1)*k,j+(len(P)-1)*k],1)
        return v,np.vstack([f,c0,c1])
    return v,f
def circ(r=1,n=12,ry=None):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return np.stack([np.cos(a)*r,np.sin(a)*(ry or r)],1)
def rrect(w,h,b,n=4):
    o=[]
    for cx,cy,a0 in((w/2-b,h/2-b,0),(-w/2+b,h/2-b,90),(-w/2+b,-h/2+b,180),(w/2-b,-h/2+b,270)):
        for a in np.linspace(a0,a0+90,n):o.append((cx+b*math.cos(math.radians(a)),cy+b*math.sin(math.radians(a))))
    return np.array(o)
def tube(P,r,n=12,**k):return sweep(P,circ(1,n),r,**k)
def lathe(prof,n=32,base=(0,0,0),axis=(0,0,1)):
    """prof [(r,z)]"""
    prof=np.asarray(prof,float);a=np.linspace(0,2*np.pi,n,endpoint=False);v=np.stack([prof[:,0:1]*np.cos(a),prof[:,0:1]*np.sin(a),np.repeat(prof[:,1:2],n,1)],-1).reshape(-1,3)
    q=np.array(Vector((0,0,1)).rotation_difference(Vector(axis)).to_matrix());return v@q.T+np.array(base),gridf(len(prof),n,False,True)
def sphere(c,r,n=24,m=16):
    t=np.linspace(0,np.pi,m);v,f=lathe(np.stack([np.sin(t),-np.cos(t)],1),n);return v*np.asarray(r)+np.array(c),f
def fix(o,merge=1e-5):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=merge);bmesh.ops.dissolve_degenerate(b,edges=b.edges,dist=1e-7);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();o.data.update();return o
def mod(o,t,**k):
    m=o.modifiers.new(t,t)
    for a,b in k.items():setattr(m,a,b)
    return m
# --- materiales
class NT:
    def __init__(s,m):s.m=m;s.t=m.node_tree;s.n=s.t.nodes;s.l=s.t.links;s.x=0
    def __call__(s,ty,_o=None,**k):
        n=s.n.new(ty if ty.startswith(('Shader','Geometry','Compositor')) else 'ShaderNode'+ty);s.x+=180;n.location=(s.x,0)
        for a,b in k.items():
            if a in('i',):
                for q,w in b.items():s.set(n,q,w)
            elif hasattr(n,a) and not a[0].isupper():setattr(n,a,b)
            else:s.set(n,a.replace('_',' '),b)
        return n if _o is None else n.outputs[_o]
    def set(s,n,q,w):
        i=n.inputs[q]
        if isinstance(w,bpy.types.NodeSocket):s.l.new(w,i)
        elif isinstance(w,bpy.types.Node):s.l.new(w.outputs[0],i)
        else:
            if i.type=='RGBA' and len(w)==3:w=(*w,1)
            i.default_value=w
    def math(s,op,a,b=0,c=0,clamp=False):
        n=s('Math');n.operation=op;n.use_clamp=clamp
        for j,w in enumerate((a,b,c)):s.set(n,j,w)
        return n.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s('Mix');n.data_type='RGBA';n.blend_type=mode;s.set(n,0,f);s.set(n,6,a);s.set(n,7,b);return n.outputs[2]
    def ramp(s,f,st):
        n=s('ValToRGB');s.set(n,0,f);e=n.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for q,(p,c) in zip(e,st):q.position=p;q.color=(*c,1) if hasattr(c,'__len__') and len(c)==3 else (c,c,c,1) if not hasattr(c,'__len__') else c
        return n.outputs[0]
    def noise(s,sc,det=4,ro=.5,v=None,dist=0,out=0):
        n=s('TexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=ro;n.inputs['Distortion'].default_value=dist
        s.set(n,'Vector',v if v is not None else s.obj());return n.outputs[out]
    def obj(s):
        if not hasattr(s,'_tc'):s._tc=s('TexCoord')
        return s._tc.outputs['Object']
    def attr(s,name,out='Color'):
        n=s('Attribute');n.attribute_name=name;return n.outputs[out]
    def bump(s,h,st=.5,d=.01,n=None):
        b=s('Bump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=d;s.set(b,'Height',h)
        if n is not None:s.set(b,'Normal',n)
        return b.outputs[0]
    def img(s,path,v=None,nc=False,ext='CLIP',interp='Cubic'):
        n=s('TexImage');n.image=bpy.data.images.load(path,check_existing=True);n.extension=ext;n.interpolation=interp
        if nc:n.image.colorspace_settings.name='Non-Color'
        if v is not None:s.set(n,'Vector',v)
        return n
    def out(s,b,disp=None):
        o=s('OutputMaterial');s.l.new(b.outputs[0] if isinstance(b,bpy.types.Node) else b,o.inputs[0])
        if disp is not None:s.l.new(disp,o.inputs[2])
        return s.m
def newmat(name):
    m=bpy.data.materials.new(name)
    try:m.use_nodes=True
    except Exception:pass
    m.node_tree.nodes.clear();return NT(m)
def pbr(name,col=(.5,.5,.5),rough=.5,metal=0,**k):
    n=newmat(name);b=n('BsdfPrincipled',Base_Color=col,Roughness=rough,Metallic=metal)
    for a,w in k.items():n.set(b,a.replace('_',' '),w)
    return n.out(b)
def emit(name,col,st):
    n=newmat(name);n.out(n('Emission',Color=col,Strength=st));n.m.cycles.emission_sampling='NONE';return n.m
# --- render
def setup(w=540,h=960,spp=32,engine='CYCLES',bounces=5,film=False):
    sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=bounces;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=12;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
    r=sc.render;r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100;r.film_transparent=film;r.use_persistent_data=True
    sc.view_settings.view_transform='AgX'
    try:sc.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    return sc
def world(path,st=1,rot=0):
    w=bpy.data.worlds.new('W');bpy.context.scene.world=w
    try:w.use_nodes=True
    except Exception:pass
    t=w.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(path,check_existing=True);b=t.nodes.new('ShaderNodeBackground');b.inputs[1].default_value=st;o=t.nodes.new('ShaderNodeOutputWorld')
    m=t.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,rot);c=t.nodes.new('ShaderNodeTexCoord');t.links.new(c.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0]);t.links.new(b.outputs[0],o.inputs[0]);return w
def camera(loc,tgt,lens=50,roll=0,fstop=None,focus=None,name='Cam'):
    d=bpy.data.cameras.get(name) or bpy.data.cameras.new(name);o=bpy.data.objects.get(name)
    if not o:o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o)
    d.lens=lens;d.sensor_fit='VERTICAL';d.sensor_height=36;d.clip_end=20000;d.clip_start=.02;o.location=loc
    q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z');o.rotation_euler=q.to_euler()
    if fstop:d.dof.use_dof=True;d.dof.aperture_fstop=fstop;d.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length
    else:d.dof.use_dof=False
    bpy.context.scene.camera=o;return o
def light(ty,loc,e,col=(1,1,1),size=1,tgt=None,name='L'):
    d=bpy.data.lights.new(name,ty);d.energy=e;d.color=col
    if ty=='AREA':d.size=size
    elif ty in('POINT','SPOT'):d.shadow_soft_size=size
    elif ty=='SUN':d.angle=size
    o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);o.location=loc
    if tgt is not None:o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def shoot(path):
    t=time.time();bpy.context.scene.render.filepath=path;bpy.context.scene.render.image_settings.file_format='PNG' if path.endswith('png') else 'JPEG';bpy.ops.render.render(write_still=True);print('>>',os.path.basename(path),round(time.time()-t,1),'s',flush=True)
