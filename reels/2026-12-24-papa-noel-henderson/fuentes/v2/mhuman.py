# cuerpo humano a partir de MakeHuman (CC0): malla base + targets + esqueleto. Ejes: X adelante, Y izquierda, Z arriba, metros
import numpy as np,gzip,json,math,os
D='/home/user/makehumancommunity/mpfb2/src/mpfb/data/';PK='/tmp/claude-0/s/039252651263/scratchpad/mh/package/public/data/'
_c={}
def base():
    if 'b' in _c:return _c['b']
    v=[];vt=[];F=[];FT=[];G=[];g='';
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '):v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):vt.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):
            q=[x.split('/') for x in l.split()[1:]];F.append([int(a[0])-1 for a in q]);FT.append([int(a[1])-1 if len(a)>1 and a[1] else 0 for a in q]);G.append(g)
    _c['b']=(np.array(v),np.array(vt),np.array(F),np.array(FT),np.array(G));return _c['b']
def target(p):
    f=D+'targets/'+p+'.target.gz';i=[];d=[]
    for l in gzip.open(f,'rt'):
        q=l.split()
        if len(q)==4 and q[0].isdigit():i.append(int(q[0]));d.append([float(x) for x in q[1:]])
    
    if not i:print("vacio",p)
    return np.array(i,int),np.array(d,float).reshape(-1,3)
def morph(T):
    v=base()[0].copy()
    for p,w in T.items():
        for q in ([p] if '*' not in p else [p.replace('*','l'),p.replace('*','r')]):
            i,d=target(q);np.add.at(v,i,d*w)
    return v
SANTA={'macrodetails/caucasian-male-old':.82,'macrodetails/caucasian-male-young':.18,'macrodetails/universal-male-old-averagemuscle-maxweight':1.0,'macrodetails/universal-male-young-averagemuscle-averageweight':.14,
 'nose/nose-volume-incr':.55,'nose/nose-point-width-incr':.6,'nose/nose-scale-horiz-incr':.35,'cheek/*-cheek-volume-incr':1.25,'cheek/*-cheek-bones-incr':.35,'head/head-round':.95,'head/head-fat-incr':.25,'eyes/*-eye-bag-incr':.25,'eyes/*-eye-eyefold-up':.9,'eyes/*-eye-eyefold-angle-up':.8,'eyes/*-eye-height2-incr':.55,'eyes/*-eye-scale-incr':.45,'eyes/*-eye-corner2-up':.35,
 'expression/units/caucasian/mouth-corner-puller':1.25,'expression/units/caucasian/eye-left-opened-up':.42,'expression/units/caucasian/eye-right-opened-up':.42,'expression/units/caucasian/eyebrows-left-up':.75,'expression/units/caucasian/eyebrows-right-up':.75,'expression/units/caucasian/mouth-open':.22,'expression/units/caucasian/nose-left-elevation':.25,'expression/units/caucasian/nose-right-elevation':.25,
 'stomach/stomach-tone-decr':.5,'stomach/stomach-pregnant-incr':1.30,'torso/torso-scale-depth-incr':.75,'torso/torso-scale-horiz-incr':.70,'neck/neck-double-incr':.9,'neck/neck-scale-horiz-incr':.5,'hip/hip-scale-horiz-incr':.35,'torso/measure-shoulder-dist-incr':.35}
SC=1.10
SC=1.10
ax=lambda v:np.stack([v[:,2],v[:,0],v[:,1]],1)*.1*SC
def panza(v):
    """panza de Papa Noel (en reposo, metros)"""
    x,y,z=v.T;f=1/(1+np.exp(-(x-.02)/.022));g=np.exp(-((z-.315)/np.where(z>.315,.155,.125))**2);h=np.exp(-(y/.185)**4);o=v.copy();o[:,0]+=.120*f*g*h;o[:,1]+=.042*np.sign(y)*np.minimum(1,np.abs(y)/.08)*g*np.exp(-((np.abs(y)-.14)/.08)**2)*(np.abs(y)<.26);return o
def rig(v):
    """cabezas de hueso en ejes finales"""
    g=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json'));r=json.load(open(D+'rigs/standard/rig.default.json'));bo={}
    def cube(n):
        rg=g[n];ids=[]
        for q in rg:
            if isinstance(q,(list,tuple)):ids+=list(range(q[0],q[1]+1))
            else:ids.append(q)
        return v[ids].mean(0)
    def pt(s):
        if s['strategy']=='CUBE':return cube(s['cube_name'])
        if s['strategy']=='VERTEX':return v[s['vertex_index']]
        if s['strategy']=='MEAN':return v[s['vertex_indices']].mean(0)
        if s['strategy']=='XYZ':return np.array([v[i][k] for k,i in enumerate(s['vertex_indices'])])
        raise Exception(s)
    for k,b in r.items():bo[k]=dict(p=b['parent'] or None,h=pt(b['head']),t=pt(b['tail']))
    W=json.load(open(D+'rigs/standard/weights.default.json'))['weights'];return bo,W
def rot(axis,deg):
    a=np.asarray(axis,float);a/=np.linalg.norm(a);t=math.radians(deg);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def fk(bo,R):
    """R: hueso-> matriz 3x3 local expresada en ejes del mundo (se aplica antes de la del padre)"""
    M={}
    def go(k):
        if k in M:return M[k]
        b=bo[k];r=R.get(k,np.eye(3))
        if b['p'] is None:m=(r,b['h']-r@b['h']+R.get('_t',np.zeros(3)))
        else:pr,pt=go(b['p']);rr=pr@r;m=(rr,pr@b['h']+pt-rr@b['h'])
        M[k]=m;return m
    for k in bo:go(k)
    return M
def skin(v,W,M,idx=None):
    n=len(v);o=np.zeros((n,3));s=np.zeros(n)
    for k,l in W.items():
        if k not in M:continue
        l=np.array(l)
        if len(l)==0:continue
        i=l[:,0].astype(int);w=l[:,1];r,t=M[k];np.add.at(o,i,w[:,None]*(v[i]@r.T+t));np.add.at(s,i,w)
    z=s<1e-6;o[~z]/=s[~z,None];o[z]=v[z];return o
def proxy(path,v_mh):
    """ajusta una prenda/ojos mhclo(json) a la malla morfada (en ejes de MakeHuman)"""
    d=json.load(open(path));r=np.array(d['ref_vIdxs']);w=np.array(d['weights']);o=np.array(d['offsets']);p=(v_mh[r]*w[...,None]).sum(1)+o
    f=d['faces'];F=[];U=[];i=0;uv=np.array(d['uvs'][0]).reshape(-1,2)
    while i<len(f):
        t=f[i];i+=1;q=4 if t&1 else 3;vi=f[i:i+q];i+=q
        if t&2:i+=1
        ui=vi
        if t&4:i+=0
        if t&8:ui=f[i:i+q];i+=q
        if t&16:i+=1
        if t&32:i+=q
        if t&64:i+=1
        if t&128:i+=q
        F.append(vi);U.append(ui)
    return p,F,uv,U
