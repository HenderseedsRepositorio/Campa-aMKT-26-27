from hair import *
P_=np.load(S+'pueblo.npz') if os.path.exists(S+'pueblo.npz') else None
CX,CY,HF=-250.,250.,1250.
WARM=(1.0,.55,.20);WHITE=(.90,.93,1.0)
def ntree(name):
    g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');return g
def scatter(name,p,rot,scl,idx,var,c):
    """instancias livianas: p (n,3), rot (n,3), scl (n,3), idx (n,), var: coleccion con variantes (orden alfabetico)"""
    n=len(p);me_=bpy.data.meshes.new(name);me_.vertices.add(n);me_.vertices.foreach_set('co',np.asarray(p,'f4').ravel())
    for k,a in(('rot',rot),('scl',scl)):me_.attributes.new(k,'FLOAT_VECTOR','POINT').data.foreach_set('vector',np.asarray(a,'f4').ravel())
    me_.attributes.new('idx','INT','POINT').data.foreach_set('value',np.asarray(idx,'i4'));o=bpy.data.objects.new(name,me_);c.objects.link(o)
    g=ntree(name);N=g.nodes;a=N.new('NodeGroupInput');z=N.new('NodeGroupOutput');i=N.new('GeometryNodeInstanceOnPoints');ci=N.new('GeometryNodeCollectionInfo');ci.inputs[0].default_value=var;ci.inputs['Separate Children'].default_value=True;ci.inputs['Reset Children'].default_value=True;i.inputs['Pick Instance'].default_value=True
    def at(k,t):q=N.new('GeometryNodeInputNamedAttribute');q.data_type=t;q.inputs[0].default_value=k;return q.outputs[0]
    e=N.new('FunctionNodeEulerToRotation');L=g.links;L.new(at('rot','FLOAT_VECTOR'),e.inputs[0]);L.new(a.outputs[0],i.inputs['Points']);L.new(ci.outputs[0],i.inputs['Instance']);L.new(at('idx','INT'),i.inputs['Instance Index']);L.new(e.outputs[0],i.inputs['Rotation']);L.new(at('scl','FLOAT_VECTOR'),i.inputs['Scale']);L.new(i.outputs[0],z.inputs[0]);m=o.modifiers.new('gn','NODES');m.node_group=g;return o
def smooth(n,x,a,b):
    q=n('MapRange');q.interpolation_type='SMOOTHSTEP';n.set(q,0,x);n.set(q,1,a);n.set(q,2,b);return q.outputs[0]
def lum(n,zmax=8.,off=0,k=1.,soft=1.):
    """luz de faroles horneada: devuelve color de irradiancia"""
    g=n('Geometry') if False else n.n.new('ShaderNodeNewGeometry');p=g.outputs['Position']
    if off:v=n('VectorMath');v.operation='MULTIPLY_ADD';n.set(v,0,g.outputs['Normal']);n.set(v,1,(off,off,0));n.set(v,2,p);p=v.outputs[0]
    s=n('SeparateXYZ',Vector=p);uv=n('CombineXYZ',X=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[0],CX-HF),2*HF),Y=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[1],CY-HF),2*HF)).outputs[0]
    t=n.img(S+'tex/luz.png',uv,True,'CLIP','Linear').outputs[0];q=n('SeparateColor',Color=t);a=n.math('POWER',q.outputs[0],2.);b=n.math('POWER',q.outputs[1],2.);c=n('VectorMath');c.operation='SCALE';n.set(c,0,WARM);n.set(c,3,n.math('MULTIPLY',a,k*2.2));d=n('VectorMath');d.operation='SCALE';n.set(d,0,WHITE);n.set(d,3,n.math('MULTIPLY',b,k*2.2));e=n('VectorMath');e.operation='ADD';n.set(e,0,c.outputs[0]);n.set(e,1,d.outputs[0])
    if zmax:f=n('VectorMath');f.operation='SCALE';n.set(f,0,e.outputs[0]);n.set(f,3,n.math('SUBTRACT',1.,smooth(n,s.outputs[2],zmax*.45,zmax)));return f.outputs[0],s
    return e.outputs[0],s
def lit(n,bsdf,col,L,k=1.):
    """suma emision = albedo*irradiancia"""
    v=n('VectorMath');v.operation='MULTIPLY';n.set(v,0,col);n.set(v,1,L);n.set(bsdf,'Emission Color',v.outputs[0]);n.set(bsdf,'Emission Strength',k);return bsdf
LK=2.3
def luz_map():
    """irradiancia de los faroles en 4096: R calidos, G blancos"""
    from scipy.signal import fftconvolve
    from PIL import Image
    n=4096;mp=2*HF/n;o=np.zeros((n,n,3),'f4');La=P_['lamp'];h=7.0
    R=int(42/mp);g=np.mgrid[-R:R+1,-R:R+1]*mp;d2=(g**2).sum(0);ker=(h**3/(h*h+d2)**1.5)*np.clip(1-np.sqrt(d2)/42,0,1)
    for ch,mk in((0,La[:,3]<1.1),(1,La[:,3]>=1.1)):
        q=La[mk];x=q[:,0]+np.cos(q[:,2])*1.6;y=q[:,1]+np.sin(q[:,2])*1.6;ix=((x-CX+HF)/mp).astype(int);iy=((CY+HF-y)/mp).astype(int);k=(ix>=0)&(ix<n)&(iy>=0)&(iy<n);a=np.zeros((n,n),'f4');np.add.at(a,(iy[k],ix[k]),q[k,3]);a=fftconvolve(a,ker.astype('f4'),'same').clip(0);o[...,ch]=np.sqrt(a/2.2).clip(0,1)
    Image.fromarray((o*255).astype('u1')).save(S+'tex/luz.png')
def suelo(c):
    n=newmat('suelo');g=n.n.new('ShaderNodeNewGeometry');p=g.outputs['Position'];s=n('SeparateXYZ',Vector=p);x,y=s.outputs[0],s.outputs[1];uvn=lambda cx,cy,h:n('CombineXYZ',X=n.math('DIVIDE',n.math('SUBTRACT',x,cx-h),2*h),Y=n.math('DIVIDE',n.math('SUBTRACT',y,cy-h),2*h)).outputs[0]
    t=n.img(S+'tex/suelo.png',uvn(CX,CY,HF),True,'EXTEND','Linear').outputs[0];q=n('SeparateColor',Color=t);r=n.math('MULTIPLY',n.math('SUBTRACT',q.outputs[0],.5),28.);b=n.math('MULTIPLY',q.outputs[1],12.);dt=q.outputs[2]
    N=lambda f,d=3,ro=.55,o=0:n.noise(f,d,ro,v=p if not o else n.vadd(p,o));
    n1,n2,n3,n4=N(.35,4),N(.045,3),N(2.6,3,.6),N(.12,4,.6);n5=N(.021,2)
    sn=n.img(S+'../sat_near_b.png',uvn(0,0,4096),False,'CLIP','Cubic').outputs[0];sf=n.img(S+'../sat_far_b.png',uvn(0,0,FARH),False,'EXTEND','Cubic').outputs[0]
    ins=n.math('MULTIPLY',smooth(n,n.math('ABSOLUTE',x),4080,3700),smooth(n,n.math('ABSOLUTE',y),4080,3700));field=n.mix(ins,sf,sn);field=n.mix(.85,field,n.mix(n1,(.55,.55,.55),(1.35,1.35,1.35)),'MULTIPLY');field=n.mix(.5,field,n.mix(n3,(.6,.6,.6),(1.4,1.4,1.4)),'MULTIPLY')
    grass=n.mix(n.ramp(n4,[(.35,0),(.65,1)]),(.040,.066,.018),(.085,.105,.036));grass=n.mix(n.ramp(n1,[(.52,0),(.70,.9)]),grass,(.17,.125,.080));grass=n.mix(.6,grass,n.mix(n3,(.45,.45,.45),(1.5,1.5,1.5)),'MULTIPLY')
    pat=n.mix(n.ramp(n5,[(.44,0),(.46,1)]),(.30,.285,.26),(.24,.125,.085));wp=n.math('ADD',.6,n.math('MULTIPLY',n.ramp(n4,[(.42,0),(.60,1)]),4.2));fp=n.math('SUBTRACT',1.,smooth(n,b,wp,n.math('ADD',wp,.25)));yard=n.mix(fp,grass,n.mix(n.math('MULTIPLY',n3,.6),pat,(.16,.15,.14)))
    urb=n.math('MAXIMUM',n.math('SUBTRACT',1.,smooth(n,b,8.,11.8)),n.math('SUBTRACT',1.,smooth(n,r,6.,12.)));base=n.mix(urb,field,yard)
    walk=n.math('MULTIPLY',smooth(n,r,.08,.16),n.math('SUBTRACT',1.,smooth(n,r,n.math('ADD',1.9,n.math('MULTIPLY',n2,2.0)),n.math('ADD',2.0,n.math('MULTIPLY',n2,2.0)))));walk=n.math('MULTIPLY',walk,n.math('MULTIPLY',n.ramp(n5,[(.36,.0),(.40,1)]),n.math('SUBTRACT',1.,dt)));wc=n.mix(n.ramp(n2,[(.48,0),(.52,1)]),(.33,.315,.29),(.27,.21,.17));wc=n.mix(.5,wc,n.mix(n3,(.6,.6,.6),(1.4,1.4,1.4)),'MULTIPLY');base=n.mix(walk,base,wc)
    road=n.math('SUBTRACT',1.,smooth(n,r,-.10,.10));asp=n.mix(n2,(.052,.053,.056),(.092,.090,.088));asp=n.mix(n.ramp(n4,[(.60,0),(.64,.55)]),asp,(.040,.040,.043));asp=n.mix(.55,asp,n.mix(n3,(.6,.6,.6),(1.4,1.4,1.4)),'MULTIPLY');asp=n.mix(n.math('MULTIPLY',smooth(n,r,-1.1,-.1),.45),asp,(.13,.115,.09));tie=n.mix(n1,(.20,.165,.115),(.30,.25,.18));rc=n.mix(dt,asp,tie);base=n.mix(road,base,rc)
    cur=n.math('MULTIPLY',n.math('MULTIPLY',smooth(n,r,-.16,-.06),n.math('SUBTRACT',1.,smooth(n,r,.10,.20))),n.math('SUBTRACT',1.,dt));base=n.mix(n.math('MULTIPLY',cur,.8),base,(.40,.39,.36))
    pk=n.img(S+'tex/parque.png',uvn(CX,CY,HF),True,'CLIP','Linear').outputs[0];lawn=n.mix(n.ramp(n4,[(.35,0),(.65,1)]),(.050,.088,.022),(.075,.115,.030));lawn=n.mix(.6,lawn,n.mix(n3,(.5,)*3,(1.5,)*3),'MULTIPLY');base=n.mix(n.math('MULTIPLY',pk,smooth(n,r,.3,.7)),base,lawn);L,_=lum(n,0);bs=n('BsdfPrincipled',Base_Color=base,Roughness=n.math('SUBTRACT',.95,n.math('MULTIPLY',road,.35)),i={'Specular IOR Level':.35});lit(n,bs,base,L,LK);n.out(bs);n.m.cycles.emission_sampling='NONE'
    v=np.array([(x_,y_,0) for x_ in(-30000,30000) for y_ in(-30000,30000)],'f4');o=mesh('suelo',v,np.array([[0,2,3,1]]),n.m,c=c,smooth=False);return n.m
FARH=20000.
def agua(c):
    import json
    n=newmat('agua');f=n.noise(1.3,3,.6,v=n.obj());n.out(n('BsdfPrincipled',Base_Color=(.010,.020,.022),Roughness=.06,Normal=n.bump(f,.10,.03)));V=[];F=[]
    for a in json.load(open(S+'agua.json')):
        if len(a)<4:continue
        k=len(V);V+=[(x,y,.05) for x,y in a];F.append(list(range(k,k+len(a))))
    me_=bpy.data.meshes.new('agua');me_.from_pydata(V,[],F);o=bpy.data.objects.new('agua',me_);me_.materials.append(n.m);c.objects.link(o)
def casas(c):
    def comun(name):
        n=newmat(name);return n,n.attr('col')
    # pared
    n,a=comun('pared');f=n.noise(1.6,4,.6);g=n.noise(.4,3);col=n.mix(.7,a,n.mix(f,(.72,.70,.68),(1.12,1.12,1.12)),'MULTIPLY');s0=n('SeparateXYZ',Vector=n.obj());col=n.mix(n.math('MULTIPLY',n.math('SUBTRACT',1.,smooth(n,s0.outputs[2],.0,.8)),n.math('MULTIPLY',g,.7)),col,(.15,.12,.09));L,_=lum(n,8.,1.2);b=n('BsdfPrincipled',Base_Color=col,Roughness=.9,i={'Specular IOR Level':.2});lit(n,b,col,L,LK*.85);w=n.out(b)
    # techo plano
    n,a=comun('losa');f=n.noise(.9,5,.65);g=n.noise(.25,3,.6);k=n.noise(7,3);col=n.mix(.9,a,n.mix(f,(.55,.54,.52),(1.25,1.25,1.25)),'MULTIPLY');col=n.mix(n.ramp(g,[(.52,0),(.72,.65)]),col,(.075,.070,.062));col=n.mix(.35,col,n.mix(k,(.6,)*3,(1.4,)*3),'MULTIPLY');L,_=lum(n,8.,0);b=n('BsdfPrincipled',Base_Color=col,Roughness=.72,i={'Specular IOR Level':.4});lit(n,b,col,L,LK*.16);l=n.out(b)
    # teja: hiladas en v, canales en u
    n,a=comun('teja');uv=n('UVMap').outputs[0];s=n('SeparateXYZ',Vector=uv);u,v=s.outputs[0],s.outputs[1];wv=n.math('SINE',n.math('MULTIPLY',u,2*math.pi/.24));fr=n.math('FRACT',n.math('DIVIDE',v,.36));h=n.math('ADD',n.math('MULTIPLY',wv,.35),n.math('MULTIPLY',fr,-.65));f=n.noise(.8,4,.6);cl=n('TexWhiteNoise');cl.noise_dimensions='2D';n.set(cl,'Vector',n('CombineXYZ',X=n.math('FLOOR',n.math('DIVIDE',u,.24)),Y=n.math('FLOOR',n.math('DIVIDE',v,.36))).outputs[0]);col=n.mix(.8,a,n.mix(f,(.55,.52,.50),(1.2,1.2,1.2)),'MULTIPLY');col=n.mix(.55,col,n.mix(cl.outputs[0],(.62,)*3,(1.30,)*3),'MULTIPLY');col=n.mix(n.math('MULTIPLY',n.ramp(wv,[(.0,.55),(.45,0)]),.8),col,(.05,.022,.012));L,_=lum(n,8.,0);b=n('BsdfPrincipled',Base_Color=col,Roughness=.75,Normal=n.bump(h,.7,.04));lit(n,b,col,L,LK*.22);t=n.out(b)
    # chapa acanalada
    n,a=comun('chapa');uv=n('UVMap').outputs[0];s=n('SeparateXYZ',Vector=uv);u,v=s.outputs[0],s.outputs[1];wv=n.math('SINE',n.math('MULTIPLY',u,2*math.pi/.20));sh=n('TexWhiteNoise');sh.noise_dimensions='2D';n.set(sh,'Vector',n('CombineXYZ',X=n.math('FLOOR',n.math('DIVIDE',u,1.0)),Y=n.math('FLOOR',n.math('DIVIDE',v,3.6))).outputs[0]);f=n.noise(.7,5,.65);ox=n.noise(.33,5,.7,v=n.vadd(n.obj(),31.));col=n.mix(.75,a,n.mix(f,(.62,)*3,(1.18,)*3),'MULTIPLY');col=n.mix(.45,col,n.mix(sh.outputs[0],(.72,)*3,(1.22,)*3),'MULTIPLY');rs=n.ramp(ox,[(.56,0),(.70,.85)]);col=n.mix(rs,col,(.17,.070,.032));col=n.mix(n.math('MULTIPLY',n.ramp(wv,[(.0,.5),(.4,0)]),.7),col,(.06,.055,.05));L,_=lum(n,9.,0);b=n('BsdfPrincipled',Base_Color=col,Roughness=n.math('ADD',.38,n.math('MULTIPLY',rs,.4)),Metallic=.35,Normal=n.bump(wv,.55,.02));lit(n,b,col,L,LK*.22);ch=n.out(b)
    for m in(w,l,t,ch):m.cycles.emission_sampling='NONE'
    o=mesh('casas',P_['v'],P_['f'].astype('i4'),[w,l,t,ch],smooth=False,attrs={'col':np.c_[P_['c'],np.ones(len(P_['c']))]},uv=P_['uv'],fmat=P_['m'],c=c)
    # ventanas
    q=P_['win'].reshape(-1,3);wc=np.repeat(P_['wc'],4,0);n=newmat('ventana');a=n.attr('col');b=n('BsdfPrincipled',Base_Color=(.02,.025,.03),Roughness=.08);n.set(b,'Emission Color',a);n.set(b,'Emission Strength',2.6);n.out(b);n.m.cycles.emission_sampling='NONE';mesh('ventanas',q,np.arange(len(q)).reshape(-1,4),n.m,smooth=False,attrs={'col':np.c_[wc,np.ones(len(wc))]},c=c)
    # cajas: chimeneas, equipos, cuartitos
    bx=P_['box'];U=np.array([(a_,b_,c_) for a_ in(-.5,.5) for b_ in(-.5,.5) for c_ in(0,1)],'f4');Fb=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3]]);v=U[None]*bx[:,None,3:6];ca,sa=np.cos(bx[:,6:7]),np.sin(bx[:,6:7]);v=np.stack([v[...,0]*ca-v[...,1]*sa,v[...,0]*sa+v[...,1]*ca,v[...,2]],-1)+bx[:,None,:3];f=(Fb[None]+8*np.arange(len(bx))[:,None,None]).reshape(-1,4);cc=np.repeat(bx[:,7:10],8,0);mesh('cajas',v.reshape(-1,3),f,w,smooth=False,attrs={'col':np.c_[cc,np.ones(len(cc))]},c=c)
    # tanques de agua
    T=coll('v_tanque',False)
    for i,(col,me_) in enumerate((((.62,.62,.60),0),((.10,.16,.30),0),((.030,.032,.035),0),((.42,.40,.37),0))):
        G=[lathe([(0,0),(.62,0),(.62,.35),(0,.35)],8),lathe([(0,.35),(.50,.35),(.53,.42),(.53,1.12),(.50,1.20),(.22,1.32),(.20,1.40),(0,1.40)],16)];a_,b_=joinm(G);m=pbr(f'tq{i}',col,.45);mesh(f'v{i}',a_,b_,m,c=T,sharp=40)
    k=P_['tank'];scatter('tanques',k[:,:3],np.c_[0*k[:,0],0*k[:,0],k[:,0]*7],np.tile([1,1,1.],(len(k),1))*(.85+.35*((k[:,0]*13.7)%1))[:,None],k[:,3],T,c)
    A=coll('v_ant',False);u=np.linspace(0,1,7);a_,b_=lathe(np.c_[u*.42,u**2*.12],18);a_=a_@np.array([[.77,0,-.64],[0,1,0],[.64,0,.77]]).T+[0,0,.75];g=joinm([(a_,b_),tube(np.array([(0,0,0),(0,0,.72)]),.02,6)]);mesh('v0',g[0],g[1],pbr('antena',(.62,.62,.62),.4),c=A);k=P_['dish'];scatter('antenas',k[:,:3],np.c_[0*k[:,0],0*k[:,0],k[:,3]],np.ones((len(k),3)),np.zeros(len(k)),A,c)
def arbol(name,c,seed,H,cr,cz,crz,nb,nl,leaf,mat,mt,col,tr=.028,pin=False):
    """arbol normalizado a altura 1: copa de racimos de hojas"""
    r=np.random.default_rng(seed);B=[];
    for i in range(nb):
        q=r.normal(size=3);q/=np.linalg.norm(q);q*=r.random()**.4;k=(1-.75*(q[2]*.5+.5)) if pin else 1.;B.append((np.array([q[0]*cr*.68*k,q[1]*cr*.68*k,cz+q[2]*crz*.72]),cr*(.40 if not pin else .30)*(.75+.5*r.random())*(k if pin else 1)))
    n=nl;i=r.integers(0,nb,n);q=r.normal(size=(n,3));q/=np.linalg.norm(q,axis=1,keepdims=True);C_=np.array([b[0] for b in B]);R_=np.array([b[1] for b in B]);p=C_[i]+q*(R_[i]*(.55+.5*r.random(n)**.5))[:,None]*np.array([1,1,crz/cr*.85 if crz>cr else .85]);nn=q+r.normal(size=(n,3))*.7+np.array([0,0,.35]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);a=np.cross(nn,r.normal(size=(n,3)));a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(nn,a);s=(leaf*(.7+.7*r.random(n)))[:,None];v=np.stack([p-a*s,p-b*s*.55,p+a*s,p+b*s*.55],1).reshape(-1,3);f=np.arange(4*n).reshape(-1,4)
    d=np.clip(np.linalg.norm((p-[0,0,cz])/[cr,cr,crz],axis=1),0,1.2);sh=np.repeat(.35+.75*d**1.6,4)*np.repeat(.8+.4*r.random(n),4);cc=np.array(col)[None]*sh[:,None]
    T=[tube(np.array([(0,0,-.01),(r.normal()*.01,r.normal()*.01,cz*.5),(r.normal()*.02,r.normal()*.02,cz*1.05)]),np.array([tr,tr*.75,tr*.35]),8)]
    for b_ in B[:7]:T.append(tube(np.array([(0,0,cz*.45),b_[0]*[.45,.45,.5]+[0,0,cz*.42],b_[0]]),np.array([tr*.42,tr*.28,tr*.1]),5))
    a_,b_=joinm(T);V_=np.vstack([v,a_]);F_=np.vstack([f,b_+len(v)]);cc=np.vstack([cc,np.tile([.09,.07,.055],(len(a_),1))]);fm=np.r_[np.zeros(len(f)),np.ones(len(b_))];mesh(name,V_,F_,[mat,mt],smooth=False,attrs={'col':np.c_[cc,np.ones(len(cc))]},fmat=fm,c=c)
def mat_hoja():
    n=newmat('hoja');a=n.attr('col');oi=n('ObjectInfo').outputs['Random'];a=n.mix(oi,n.mix(1.,a,(.70,.78,.62),'MULTIPLY'),n.mix(1.,a,(1.25,1.15,1.1),'MULTIPLY'));L,_=lum(n,9.5,0);d=n('BsdfPrincipled',Base_Color=a,Roughness=.6,i={'Specular IOR Level':.3});lit(n,d,a,L,LK*.75);t=n('BsdfTranslucent',Color=n.mix(1.,a,(1.2,1.5,.5),'MULTIPLY'));m=n('MixShader',i={0:.28,1:d.outputs[0],2:t.outputs[0]});n.m.cycles.emission_sampling='NONE';return n.out(m)
def arboles(c):
    T=coll('v_arbol',False);ho=mat_hoja();tr=pbr('tronco',(.085,.065,.05),.9)
    for i,(cr,cz,crz,nb,nl,lf,col) in enumerate(((.42,.62,.36,15,5200,.030,(.080,.135,.036)),(.36,.60,.38,13,4600,.030,(.110,.155,.045)),(.50,.58,.36,17,5600,.031,(.065,.115,.040)),(.30,.62,.36,11,4200,.028,(.125,.150,.050)))):arbol(f'v{i}',T,40+i,1,cr,cz,crz,nb,nl,lf,ho,tr,col)
    arbol('v4',T,50,1,.23,.60,.40,16,5200,.021,ho,tr,(.070,.108,.055),.022);arbol('v5',T,51,1,.17,.52,.47,18,5200,.020,ho,tr,(.052,.088,.040),.018,True);arbol('v6',T,52,1,.10,.54,.45,16,4600,.018,ho,tr,(.090,.140,.044),.014)
    t=P_['tree'];r=np.random.default_rng(3);h=t[:,2].copy();u=r.random(len(h));ix=np.where(h<13,(u*4).astype(int),np.where(u<.5,4,np.where(u<.8,5,0)));sc_=np.where(h<5,h*1.05,h);w=np.where(ix<4,np.clip(1.15-.022*sc_,.8,1.15),1.);scatter('arboles',np.c_[t[:,:2],0*h],np.c_[r.normal(size=len(h))*.03,r.normal(size=len(h))*.03,r.random(len(h))*6.28],np.c_[sc_*w,sc_*w,sc_],ix,T,c)
def auto(name,c,pick,Mm):
    """auto o camioneta: perfil con vidrios, ruedas, luces"""
    G=[]
    L_,W_=(5.2,1.82) if pick else (4.3,1.74)
    def body(pr,w0,w1,mat,zt):
        """pr: [(x,z)] contorno superior; se extruye con hombros redondeados"""
        pr=np.array(pr,float);k=len(pr);ys=np.array([-1,-.94,-.80,.80,.94,1.]);dz=np.array([-.10,-.03,0,0,-.03,-.10]);v=np.stack([np.repeat(pr[:,0],6),(ys[None]*np.interp(pr[:,1],[0,zt],[w0,w1])[:,None]/2).ravel(),(pr[:,1:2]+dz[None]).ravel()],1);f=gridf(k,6);bt=np.stack([pr[:,0].repeat(2),np.tile([-1,1],k)*w0/2,np.full(2*k,.28)],1);n0=len(v);f2=[]
        for i in range(k-1):f2+= [[i*6,(i+1)*6,n0+2*(i+1),n0+2*i],[(i+1)*6+5,i*6+5,n0+2*i+1,n0+2*(i+1)+1]]
        f3=[[0,n0,n0+1,5],[(k-1)*6+5,n0+2*k-1,n0+2*k-2,(k-1)*6]];q=np.vstack([v,bt]);mesh(name+mat,q,np.vstack([f,np.array(f2),np.array(f3)]),Mm[mat],c=c,sharp=50)
    if pick:pr=[(-2.6,.62),(-2.58,.98),(-2.5,1.02),(-.9,1.02),(-.88,1.0),(.95,1.04),(1.1,1.06),(2.25,.98),(2.52,.82),(2.6,.55)];cab=[(-1.0,1.0),(-.82,1.68),(-.6,1.76),(.35,1.74),(.62,1.62),(1.22,1.05)]
    else:pr=[(-2.15,.60),(-2.12,.92),(-1.9,.98),(-1.2,.96),(1.0,.93),(1.85,.80),(2.08,.64),(2.15,.45)];cab=[(-1.95,.95),(-1.55,1.38),(-1.1,1.46),(.05,1.45),(.45,1.32),(1.12,.92)]
    body(pr,W_,W_*.97,'pint',1.05)
    q=np.array(cab);k=len(q);w=np.interp(q[:,1],[.95,1.75],[W_*.92,W_*.70])/2;v=np.concatenate([np.c_[q[:,0],-w,q[:,1]],np.c_[q[:,0],w,q[:,1]]]);f=[[i,i+1,k+i+1,k+i] for i in range(k-1)];rf=k//2-1;fs=[i for i in range(k)];o=mesh(name+'vid',v,[*f,fs[::-1],[k+i for i in fs]],Mm['vid'],c=c,smooth=False)
    a=q[1:k-1];w2=w[1:k-1]+.012;v=np.concatenate([np.c_[a[:,0],-w2,a[:,1]+.015],np.c_[a[:,0],w2,a[:,1]+.015]]);m=len(a);mesh(name+'tec',v,[[i,i+1,m+i+1,m+i] for i in range(m-1)],Mm['pint'],c=c)
    if pick:v=np.array([(-2.45,-.74,1.03),(-1.05,-.74,1.03),(-1.05,.74,1.03),(-2.45,.74,1.03)]);mesh(name+'caja',v,[[0,1,2,3]],Mm['goma'],c=c,smooth=False)
    R=[lathe([(0,-.11),(.20,-.11),(.33,-.10),(.35,-.06),(.35,.06),(.33,.10),(.20,.11),(0,.11)],18,(x,y,.35),(0,1,0)) for x in((-1.6,1.62) if pick else (-1.3,1.32)) for y in(-W_/2+.09,W_/2-.09)];a_,b_=joinm(R);mesh(name+'rue',a_,b_,Mm['goma'],c=c,sharp=40)
def navidad(c):
    """arbol de la plaza: ramas con ramitas y agujas, lamparitas en las puntas (nav_luces.npz las usa la composicion) y bolas"""
    from scipy.spatial import cKDTree
    tr=bpy.data.materials['tronco'];r=np.random.default_rng(9);O=np.array([-405.,417.,0.]);h=15.
    nb=1500;u=(np.arange(nb)+.5)/nb;z=.050+.925*(1-np.sqrt(1-u*.998));az=np.arange(nb)*2.39996+r.normal(size=nb)*.25;L=(.318*(1-z)**.93+.010)*r.uniform(.74,1.10,nb);el=np.radians(np.interp(z,[.05,.5,.95],[-16,-2,34])+r.normal(size=nb)*6)
    s=np.linspace(0,1,9);D=np.c_[np.cos(az)*np.cos(el),np.sin(az)*np.cos(el),np.sin(el)];P=np.array([0,0,1.])*z[:,None,None]+D[:,None]*(L[:,None]*s[None])[...,None];P[...,2]+=L[:,None]*(-.20*s**1.6+.13*s**4)[None]   # caen y levantan la punta
    at=lambda b,q:np.stack([np.array([np.interp(q[i],s,P[b[i],:,k]) for i in range(len(b))]) for k in range(3)],1) if False else P[b,np.minimum((q*8).astype(int),7)]*(1-(q*8)%1)[:,None]+P[b,np.minimum((q*8).astype(int)+1,8)]*((q*8)%1)[:,None]
    # ramitas
    nt=20;b=np.repeat(np.arange(nb),nt);q=np.tile(np.linspace(.20,.995,nt),nb);sg=np.tile(np.array([1,-1]*(nt//2)),nb);p0=at(b,np.minimum(q,.9999));sd=np.c_[-np.sin(az),np.cos(az),0*az][b];d=D[b]*.75+sd*sg[:,None]*.72+np.array([0,0,-.16])+r.normal(size=(len(b),3))*.16;d/=np.linalg.norm(d,axis=1,keepdims=True);lt=L[b]*.36*(1.12-q)**.7*r.uniform(.7,1.2,len(b))+.004
    # agujas en manojos
    nn=11;T=np.repeat(np.arange(len(b)),nn);w=np.tile(np.linspace(.05,1.,nn),len(b));p=p0[T]+d[T]*(lt[T]*w)[:,None];a=np.cross(d[T],r.normal(size=(len(T),3)));a/=np.linalg.norm(a,axis=1,keepdims=True);nd=d[T]*.62+a*.72;nd/=np.linalg.norm(nd,axis=1,keepdims=True);sdn=np.cross(nd,a+.3*r.normal(size=a.shape));sdn/=np.linalg.norm(sdn,axis=1,keepdims=True);ln=(.0062*r.uniform(.7,1.3,len(T)))[:,None];wd=ln*.17
    V=np.stack([p-sdn*wd,p+sdn*wd,p+nd*ln+sdn*wd*.4,p+nd*ln-sdn*wd*.4],1).reshape(-1,3)*h+O
    # lamparitas en las puntas y sobre las ramas
    ib=np.r_[np.arange(nb),r.integers(0,nb,420)];qb=np.r_[r.uniform(.86,.99,nb),r.uniform(.5,.85,420)];B=at(ib,qb)*h+O+r.normal(size=(len(ib),3))*.03+[0,0,.05];kb=np.where(r.random(len(B))<.20,r.integers(1,6,len(B)),0);np.savez(S+'nav_luces.npz',p=B.astype('f4'),k=kb)
    G,ig=cKDTree(B).query(p*h+O,k=3);gl=(1/(G**2+.020)).sum(1)*.020;rad=np.linalg.norm(p[:,:2],axis=1)/(.318*(1-p[:,2]).clip(.01)**.93+.012);base_=np.array([.030,.072,.026])*(.40+.85*np.clip(rad,0,1.1)**1.5)[:,None]*r.uniform(.7,1.3,len(p))[:,None];em=base_*(gl*3.0+.10)[:,None]*np.array([1.,.66,.30])*2.4
    n=newmat('pino');x=n('BsdfPrincipled',Base_Color=n.attr('col'),Roughness=.55);n.set(x,'Emission Color',n.attr('em'));n.set(x,'Emission Strength',1.);n.out(x);n.m.cycles.emission_sampling='NONE';one=lambda q:np.c_[np.repeat(q,4,0),np.ones(4*len(q))];mesh('navidad',V,np.arange(len(V)).reshape(-1,4),n.m,smooth=False,attrs={'col':one(base_*1.25),'em':one(em)},c=c);print('agujas',len(p))
    g=[tube(P[i]*h+O,np.linspace(.030,.006,9)*(1.4-z[i]),4) for i in range(0,nb,2)];a_,b_=joinm(g);mesh('nav_ramas',a_,b_,tr,c=c);mesh('nav_tr',*tube(np.array([O,O+[0,0,h*.5],O+[0,0,h*.99]]),np.array([.30,.19,.04]),10),tr,c=c)
    # bolas
    ib=r.choice(nb,230,replace=False,p=(L/L.sum()));Bo=at(ib,r.uniform(.80,.97,230))*h+O;M=[pbr('bola_r',(.62,.012,.010),.12,.25,Coat_Weight=1.),pbr('bola_o',(1.,.66,.22),.16,1.),pbr('bola_p',(.86,.88,.92),.10,1.)]
    for k in range(3):a_,b_=joinm([sphere(q-[0,0,.17],(rr,)*3,16,10) for q,rr in zip(Bo[k::3],r.uniform(.105,.165,80))]);mesh(f'bolas{k}',a_,b_,M[k],c=c)
    # estrella con volumen: dos cruzadas, facetadas
    k=10;an=np.arange(k)*math.pi/5+math.pi/2;rr=np.where(np.arange(k)%2==0,.98,.40);Vs=[];Fs=[]
    for ro in(math.radians(43),math.radians(133)):
        st=np.c_[np.cos(an)*rr,0*an,np.sin(an)*rr];st=np.c_[st[:,0]*-math.sin(ro),st[:,0]*math.cos(ro),st[:,2]];C_=O+[0,0,h+.72];o0=len(Vs)*0+sum(len(v) for v in Vs);Vs.append(np.vstack([st+C_,[C_+[.17*math.cos(ro),.17*math.sin(ro),0],C_-[.17*math.cos(ro),.17*math.sin(ro),0]]]));Fs+=[[o0+i,o0+(i+1)%k,o0+k] for i in range(k)]+[[o0+(i+1)%k,o0+i,o0+k+1] for i in range(k)]
    mesh('estrella',np.vstack(Vs),Fs,emit('estrella',(1,.72,.28),9),smooth=False,c=c)
def autos(c):
    M={};n=newmat('pintura');r=n('ObjectInfo').outputs['Random'];col=n.ramp(r,[(0,(.62,.62,.61)),(.30,(.36,.37,.38)),(.48,(.030,.031,.034)),(.62,(.17,.18,.19)),(.74,(.30,.015,.012)),(.83,(.025,.055,.16)),(.90,(.50,.48,.42)),(.96,(.10,.13,.10))]);n.m.node_tree.nodes[-1].color_ramp.interpolation='CONSTANT';L,_=lum(n,6.,0);b=n('BsdfPrincipled',Base_Color=col,Roughness=.28,Metallic=.25,i={'Coat Weight':.8,'Coat Roughness':.06});lit(n,b,col,L,LK*.55);M['pint']=n.out(b);n.m.cycles.emission_sampling='NONE';M['vid']=pbr('vid_a',(.012,.014,.017),.05,0,Coat_Weight=.6);M['goma']=pbr('goma_a',(.016,.016,.017),.75)
    T=coll('v_auto',False)
    for i,p in enumerate((False,True)):
        k=coll(f'v{i}_auto',False);auto(f'a{i}',k,p,M);T.children.link(k)
    k=P_['cars'];r=np.random.default_rng(5);k=k[r.random(len(k))<.62];scatter('autos',np.c_[k[:,:2],0*k[:,0]],np.c_[0*k[:,0],0*k[:,0],k[:,2]],np.ones((len(k),3)),k[:,3],T,c)
def faroles(c):
    T=coll('v_farol',False);me_=pbr('poste',(.20,.20,.20),.5,.3);M0=emit('lampW',WARM,34);M1=emit('lampB',WHITE,30)
    for i,m in enumerate((M0,M1)):
        k=coll(f'v{i}_farol',False);a_,b_=joinm([tube(np.array([(0,0,0),(0,0,3.5),(0,0,6.6)]),np.array([.09,.075,.055]),8),tube(spline([(0,0,6.5),(.25,0,6.95),(.9,0,7.15),(1.5,0,7.2)],12),.035,6)]);mesh(f'pos{i}',a_,b_,me_,c=k);v,f=sphere((1.7,0,7.20),(.34,.16,.07),12,8);mesh(f'cab{i}',v,f,me_,c=k);v,f=sphere((1.7,0,7.15),(.26,.12,.07),12,8);mesh(f'luz{i}',v,f,m,c=k);T.children.link(k)
    q=P_['lamp'];scatter('faroles',np.c_[q[:,:2],0*q[:,0]],np.c_[0*q[:,0],0*q[:,0],q[:,2]],np.ones((len(q),3)),(q[:,3]>=1.1).astype(int),T,c)
def vadd(s,p,o):
    v=s('VectorMath');v.operation='ADD';s.set(v,0,p);s.set(v,1,(o,o*.7,0));return v.outputs[0]
NT.vadd=vadd
if __name__=='__main__':
    reset();c=coll('PUEBLO');luz_map();suelo(c);agua(c);casas(c);arboles(c);navidad(c);autos(c);faroles(c)
    for q in bpy.data.collections:q.use_fake_user=True
    bpy.ops.wm.save_as_mainfile(filepath=S+'pueblo.blend');print('ok',len(bpy.data.objects))
