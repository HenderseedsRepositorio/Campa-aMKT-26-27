from hair import *
def matsP():
    M={};n=newmat('cuero_p');M['b']=n.out(n('BsdfPrincipled',Base_Color=n.mix(1.,n.attr('col'),(.62,.60,.58),'MULTIPLY'),Roughness=.7));M['p']=hairmat('pelo_p',None,.42,.28,.20,attr='cp');M['o']=pbr('ojo_p',(.018,.009,.005),.04,0,Coat_Weight=1.);M['n']=pbr('trufa',(.010,.010,.011),.30);M['c']=pbr('collar_p',(.55,.02,.02),.4);return M
def pelar(name,v,f,n,col,ln,N,M,c,flow,seed,lay=.70,cl=.55):
    r=np.random.default_rng(seed);a=v[f];A=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1);A/=A.sum();i=r.choice(len(f),N,p=A);q=r.random((N,2));s=np.sqrt(q[:,0]);b=np.stack([1-s,s*(1-q[:,1]),s*q[:,1]],1);g=lambda w:(w[f[i]]*b.reshape(N,3,*([1]*(w.ndim-1)))).sum(1);p,no,L=g(v),g(n),g(ln);co=col[f[i,r.integers(0,3,N)]];no/=np.linalg.norm(no,axis=1,keepdims=True);L=L*(.6+.7*r.random(N));fl=flow(p);fl=fl-(fl*no).sum(1,keepdims=True)*no;fl/=np.linalg.norm(fl,axis=1,keepdims=True)+1e-6;d0=no*(1-lay)+fl*lay+r.normal(size=no.shape)*.12;g_=(np.minimum(L/.05,1.2))[:,None]
    fld=lambda P,t,d:d*.75+(fl*(.35+.5*t)+no*.18*(1-t)+np.array([0,0,-1.])*g_*t*.7)*.6
    P=grow(p,d0,L,5,fld);P,_=clump(P,max(20,N//24),cl,seed,.0025 if L.mean()>.02 else .0006,.05);P=frizz(P,min(.004,L.mean()*.10),40,seed);cp=np.clip(co*(1+r.normal(size=(N,1))*.18),0,1);w=.00075 if L.mean()>.02 else .00095;return curves(name,P,w,w*.3,M['p'],c,{'cp':cp})
def perro(nm,c,M=None,pelo=1.):
    M=M or matsP();Z=np.load(S+'perros.npz');g=lambda k:Z[f'{nm}_{k}'];E=bpy.data.objects.new(nm,None);c.objects.link(E);H=bpy.data.objects.new(nm+'_cab',None);c.objects.link(H);H.parent=E;H.location=g('j');T=bpy.data.objects.new(nm+'_cola',None);c.objects.link(T);T.parent=E;T.location=g('tb');k=float(g('k'));w1=lambda a:np.c_[a,np.ones(len(a))];O=[]
    def ad(o,p):o.parent=p;return o
    ad(mesh(nm+'_c',g('v'),g('f'),M['b'],attrs={'col':w1(g('col'))},c=c),E);ad(mesh(nm+'_h',g('hv'),g('hf'),M['b'],attrs={'col':w1(g('hcol'))},c=c),H);nh=int(g('nh')*pelo)
    ad(pelar(nm+'_pc',g('v'),g('f'),g('n'),g('col'),g('len'),nh,M,c,lambda p:np.array([-.8,0,-.55])+np.array([.5,0,-1.])*np.clip(1-p[:,2:3]/(.5*p[:,2].max()),0,1),1),E)
    ad(pelar(nm+'_ph',g('hv'),g('hf'),g('hn'),g('hcol'),g('hlen'),int(nh*.42),M,c,lambda p:np.tile([-1.,0,-.12],(len(p),1)),2,.78),H)
    G=g('ear');hc=g('hcol')[np.argmin(np.linalg.norm(g('hv')-np.array([.0,.03,.08])*k,axis=1))]
    if nm=='PATTY' or nm=='WINSTON':hc=hc*.62
    for s in(1,-1):
        V=(G*np.array([1,s,1])).reshape(-1,3);F=gridf(12,9);F=F if s>0 else F[:,::-1];o=ad(mesh(nm+'_or',V,F,M['b'],attrs={'col':w1(np.tile(hc,(len(V),1)))},c=c),H);mod(o,'SOLIDIFY',thickness=.005*k,offset=0);T3=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);no=np.zeros_like(V);cr=np.cross(V[T3[:,1]]-V[T3[:,0]],V[T3[:,2]]-V[T3[:,0]])
        for j in range(3):np.add.at(no,T3[:,j],cr)
        no/=np.linalg.norm(no,axis=1,keepdims=True)+1e-9;fl=(G[-1].mean(0)-G[0].mean(0))*np.array([1,s,1]);ln=np.full(len(V),.020 if nm=='RINGO' else .006)
        for q in(1,-1):ad(pelar(nm+'_po',V,T3,no*q,np.tile(hc,(len(V),1)),ln,1500,M,c,lambda p:np.tile(fl,(len(p),1)),5,.8),H)
    sk={'RINGO':.066,'WINSTON':.072,'PATTY':.058,'ELVIS':.052}[nm];mz={'RINGO':.095,'WINSTON':.058,'PATTY':.105,'ELVIS':.125}[nm];mw={'RINGO':.029,'WINSTON':.044,'PATTY':.026,'ELVIS':.024}[nm]
    a,b=joinm([sphere(np.array((.108,s*sk*.60,.048))*k,(.0115*k,)*3,14,10) for s in(1,-1)]);ad(mesh(nm+'_oj',a,b,M['o'],c=c),H);a,b=sphere(np.array((.10+mz+mw*.92,0,.010))*k,np.array((.013,.017,.013))*k*(mw/.029)**.5,14,10);ad(mesh(nm+'_tr',a,b,M['n'],c=c),H)
    # cola
    P=spline(g('tail'),16);rr=np.interp(np.linspace(0,1,16),np.linspace(0,1,4),g('tr'));V,F=tube(P,rr,10);cc=g('col')[np.argmin(np.linalg.norm(g('v')-g('tb'),axis=1))];C=np.tile(cc,(len(V),1));tip=V[:,0]<g('tail')[2,0]
    if nm=='RINGO':C[tip]=(.62,.59,.53)
    ad(mesh(nm+'_t',V,F,M['b'],attrs={'col':w1(C)},c=c),T);T3=np.array([t for q in F for t in((q[0],q[1],q[2]),(q[0],q[2],q[3])) if len(set(t))==3]);no=np.zeros_like(V);cr=np.cross(V[T3[:,1]]-V[T3[:,0]],V[T3[:,2]]-V[T3[:,0]])
    for j in range(3):np.add.at(no,T3[:,j],cr)
    no/=np.linalg.norm(no,axis=1,keepdims=True)+1e-9;ce=P[np.argmin(np.linalg.norm(V[:,None]-P[None],axis=2),1)];no*=np.sign(((V-ce)*no).sum(1,keepdims=True)+1e-9);ad(pelar(nm+'_pt',V,T3,no,C,np.full(len(V),float(g('tl'))),4200 if nm=='RINGO' else 1500,M,c,lambda p:np.tile(P[-1]-P[0],(len(p),1)),7,.72),T)
    # collar
    j=g('j');d=np.array([.52,0,1.]) if nm!='RINGO' else np.array([.35,0,1.]);d/=np.linalg.norm(d);u=np.linspace(0,6.283,40,endpoint=False);q0=j-d*.055*k;e=np.cross(d,[0,1,0]);r_={'RINGO':.104,'WINSTON':.094,'PATTY':.050,'ELVIS':.062}[nm];Pc=q0+np.outer(np.cos(u),e)*r_+np.outer(np.sin(u),[0,1,0])*r_*.88;ad(mesh(nm+'_co',*sweep(Pc,rrect(.022*k,.005,.002,2),1,up=d,closed=True),M['c'],c=c),E);return E,H,T
def mirar(E,H,tgt,mxy=70,up=0):
    """gira la cabeza hacia un punto del mundo"""
    m=E.matrix_world.inverted()@Vector(tgt)-H.location;y=math.degrees(math.atan2(m.y,m.x));y=max(-mxy,min(mxy,y));p=math.degrees(math.atan2(m.z,math.hypot(m.x,m.y)));p=max(-10,min(62,p+up));H.rotation_euler=(0,-math.radians(p),math.radians(y))
if __name__=='__main__':
    reset();c=coll('perros');M=matsP();setup(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]));world(S+'tex/dusk.exr',1.6,0);light('AREA',(3,-3,4),260,(1,.85,.7),2,(0,0,.4));v=np.array([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],float);mesh('p',v,[[0,1,2,3]],pbr('p',(.20,.155,.11),.95),smooth=False)
    for i,n in enumerate(('RINGO','WINSTON','PATTY','ELVIS')):
        E,H,T=perro(n,c,M);E.location=(0,(i-1.5)*-.85,0);E.rotation_euler=(0,0,math.radians(-35));bpy.context.view_layer.update();mirar(E,H,(9,-9,7))
    camera((3.6,-2.6,.85),(0,0,.42),40);shoot(S+'vpe.png')
