# galpon de Henderseeds segun el modelo del juego: 36x12, chapa blanca, techo curvo, portones verdes, logo pintado, silos, banderas
from common import *
LOGO=S+'tex/logo-hs.png';LOGN=S+'tex/logo-nidera.png'
def chapa(name,col,rough=.45,metal=.0,logo=None,rust=.5,trans=0,dirt=.8):
    """logo=(cx,cz,w,h) en coordenadas x,z de objeto"""
    n=newmat(name);o=n.obj();s=n('SeparateXYZ',Vector=o);f=n.noise(.55,5,.62);g=n.noise(2.2,4,.6);st=n('CombineXYZ',X=n.math('MULTIPLY',s.outputs[0],3.2),Y=n.math('MULTIPLY',s.outputs[1],3.2),Z=n.math('MULTIPLY',s.outputs[2],.16)).outputs[0];ch=n.noise(1.6,5,.62,v=st);c=n.mix(.55,col,n.mix(f,(.78,)*3,(1.10,)*3),'MULTIPLY');c=n.mix(n.math('MULTIPLY',n.ramp(ch,[(.50,0),(.74,.45)]),dirt),c,(.30,.26,.21))
    lo=n('MapRange');n.set(lo,0,s.outputs[2]);n.set(lo,1,0.);n.set(lo,2,1.1);n.set(lo,3,1.);n.set(lo,4,0.);c=n.mix(n.math('MULTIPLY',n.math('MULTIPLY',lo.outputs[0],n.math('ADD',.25,n.math('MULTIPLY',g,.9))),dirt*.8),c,(.27,.20,.13));r=n.ramp(n.noise(.9,6,.7,v=n.vadd2(o,17.)),[(.60,0),(.72,rust)]);c=n.mix(r,c,(.23,.105,.05))
    if logo:
        cx,cz,w,h=logo;uv=n('CombineXYZ',X=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[0],cx-w/2),w),Y=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[2],cz-h/2),h)).outputs[0];t=n.img(LOGO,uv,False,'CLIP','Cubic');k=n.math('MULTIPLY',t.outputs[1],n.math('SUBTRACT',.985,n.math('MULTIPLY',n.ramp(n.noise(7,5,.7),[(.60,0),(.72,1)]),.35)));c=n.mix(k,c,n.mix(.35,t.outputs[0],n.mix(f,(.8,)*3,(1.1,)*3),'MULTIPLY'))
    b=n('BsdfPrincipled',Base_Color=c,Roughness=n.math('ADD',rough,n.math('MULTIPLY',r,.4)),Metallic=metal)
    if trans:n.set(b,'Emission Color',(1,.66,.34,1));n.set(b,'Emission Strength',trans)
    return n.out(b)
def vadd2(s,p,o):
    v=s('VectorMath');v.operation='ADD';s.set(v,0,p);s.set(v,1,(o,o*.7,o*.3));return v.outputs[0]
NT.vadd2=vadd2
def perfil(x0,x1,p=.25,a=.028):
    """chapa trapezoidal: x y resalte"""
    n=int(round((x1-x0)/p));p=(x1-x0)/n;u=np.array([0,.34,.44,.90]);d=np.array([0,0,1,1.])*a;x=(x0+(np.arange(n)[:,None]+u)*p).ravel();return np.r_[x,x1],np.r_[np.tile(d,n),0]
def pared(name,x0,x1,z0,z1,y,sgn,mat,c,nz=2,ax='x'):
    x,d=perfil(x0,x1);z=np.linspace(z0,z1,nz);X,Z=np.meshgrid(x,z,indexing='ij');Y=y+sgn*np.repeat(d[:,None],nz,1);v=np.stack([X,Y,Z],-1).reshape(-1,3) if ax=='x' else np.stack([Y,X,Z],-1).reshape(-1,3);return mesh(name,v,gridf(len(x),nz),mat,c=c,smooth=False)
def caja(lo,hi):
    lo,hi=np.array(lo,float),np.array(hi,float);U=np.array([(a,b,c) for a in(0,1) for b in(0,1) for c in(0,1)],float);return lo+U*(hi-lo),np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]])
def galpon(c):
    r=np.random.default_rng(3);W=pbr;bl=(.66,.67,.665);alto=6.5;RAD,ARC=9.,1.5;zc=alto-RAD*math.cos(ARC/2);md=RAD*math.sin(ARC/2);LX,LY=18.,6.
    mf=chapa('ch_frente',bl,.42,0,(11.5,3.35,11.0,4.64),.35);mp=chapa('ch_pared',bl,.42,0,None,.5);mt=chapa('ch_techo',(.50,.52,.54),.34,.65,None,.75,0,.5);mi=chapa('ch_trans',(.75,.70,.58),.4,0,None,0,.55,.3);vd=pbr('verde',(.012,.125,.045),.45);gz=pbr('galva',(.52,.54,.56),.35,.8);os_=pbr('oscuro',(.05,.05,.052),.6);cem=newmat('cemento');q=cem.noise(1.4,5,.6);cem=cem.out(cem('BsdfPrincipled',Base_Color=cem.mix(q,(.22,.21,.20),(.40,.39,.365)),Roughness=.8))
    # frente y=0 mira a -Y; fondo y=12
    pared('frA',-18,-5,0,alto,0,-1,mp,c);pared('frB',5,18,0,alto,0,-1,mf,c);pared('din',-5,5,4.4,alto,0,-1,mp,c);pared('fondo',-18,18,0,alto,12,1,mp,c)
    # puntas con arco: tiras verticales
    for X,sg in((-18,-1),(18,1)):
        y,d=perfil(-LY,LY);top=zc+np.sqrt(RAD**2-y**2);bot=np.where(abs(y)<3.8-1e-6,4.2,0.);v=np.concatenate([np.c_[X+sg*d,y+6,bot],np.c_[X+sg*d,y+6,top]]);n=len(y);mesh('punta',v,[[i,i+1,n+i+1,n+i] for i in range(n-1)],mp,c=c,smooth=False)
        for y0 in(2.2,9.8):v,f=caja((X-.16,y0-.16,0),(X+.16,y0+.16,4.3));mesh('mP',v,f,vd,c=c,smooth=False)
        v,f=caja((X-.16,2.04,4.2),(X+.16,9.96,4.46));mesh('mP',v,f,vd,c=c,smooth=False)
    # techo curvo acanalado a lo largo del arco, con chapas traslucidas
    x,d=perfil(-18.5,18.5,.25,.030);a=np.linspace(-ARC/2-.045,ARC/2+.045,34);X,A_=np.meshgrid(x,a,indexing='ij');R=RAD+.03+np.repeat(d[:,None],34,1);v=np.stack([X,6+R*np.sin(A_),zc+R*np.cos(A_)],-1).reshape(-1,3);f=gridf(len(x),34);xc=v[f].mean(1)[:,0];ac=np.arctan2(v[f].mean(1)[:,1]-6,v[f].mean(1)[:,2]-zc);tr=((np.abs(((xc+18.5)%6.2)-3.1)<.5)&(np.abs(ac)>.12)&(np.abs(ac)<.60)).astype(int);mesh('techo',v,f,[mt,mi],c=c,smooth=False,fmat=tr)
    for k in(-12,0,12):   # extractores eolicos
        z=zc+RAD+.05;b=k+1.7;mesh('eol',*lathe([(.0,0),(.34,0),(.34,.28),(.30,.32),(.36,.36),(.44,.50),(.44,.62),(.34,.78),(.14,.86),(0,.87)],24,(b,6,z)),gz,c=c,sharp=30)
        for i in range(18):
            t=i/18*6.283;p=np.array([[.36,.36],[.465,.50],[.465,.62],[.35,.79]]);P=np.c_[b+p[:,0]*math.cos(t),6+p[:,0]*math.sin(t),z+p[:,1]];mesh('ala',*tube(P,.014,4),gz,c=c)
    # canaletas, bajadas, zocalo
    for y in(-.18,12.18):
        v,f=caja((-18.4,y-.14,alto+.02),(18.4,y+.14,alto+.24));mesh('can',v,f,gz,c=c,smooth=False)
    for x_ in(-17.7,-5.6,5.55,17.7):mesh('baj',*tube(np.array([(x_,-.18,alto),(x_,-.14,alto-.35),(x_,-.10,.25),(x_,-.32,.10)]),.055,10),gz,c=c)
    v,f=caja((-18.05,-.10,0),(-5,.05,.32));mesh('zoc',v,f,cem,c=c,smooth=False);v,f=caja((5,-.10,0),(18.05,.05,.32));mesh('zoc',v,f,cem,c=c,smooth=False)
    # marco verde de la puerta + hojas corredizas
    for x_ in(-5,5):v,f=caja((x_-.20,-.22,0),(x_+.20,.22,4.5));mesh('mF',v,f,vd,c=c,smooth=False)
    v,f=caja((-5.2,-.22,4.36),(5.2,.22,4.74));mesh('mF',v,f,vd,c=c,smooth=False);mesh('riel',*caja((-10.4,-.30,4.76),(5.4,-.12,4.90)),gz,c=c,smooth=False)
    pared('hoja',-10.1,-5.15,.12,4.70,-.20,-1,vd,c)
    # estructura interior
    for x_ in np.arange(-15,15.1,6):
        for y_ in(.35,11.65):v,f=caja((x_-.1,y_-.14,0),(x_+.1,y_+.14,alto));mesh('col',v,f,gz,c=c,smooth=False)
        a=np.linspace(-ARC/2,ARC/2,24);P=np.c_[np.full(24,x_),6+(RAD-.30)*np.sin(a),zc+(RAD-.30)*np.cos(a)];mesh('arco',*tube(P,.06,6),gz,c=c)
    v,f=caja((-18,0,-.02),(18,12,.06));mesh('piso',v,f,cem,c=c,smooth=False)
    # pallets con bolsas de semilla
    pal=pbr('pallet',(.30,.20,.11),.8);bs=newmat('bolsas');o=bs('TexCoord').outputs['Object'];iv=bs.attr('col');t=bs.noise(9,3);bs=bs.out(bs('BsdfPrincipled',Base_Color=bs.mix(.35,iv,bs.mix(t,(.7,)*3,(1.15,)*3),'MULTIPLY'),Roughness=.5));V=[];F=[];C=[];k=0
    for xi,yi,niv in((-4.0,6.8,7),(-2.3,6.8,8),(-.6,6.8,8),(1.1,6.8,7),(2.8,6.8,6),(4.5,6.8,8),(-3.2,9.2,9),(-1.5,9.2,9),(.2,9.2,9),(1.9,9.2,9),(3.6,9.2,9),(-7.5,8,9),(-9.3,8,8),(8,8,9),(9.8,8,9),(3.6,3.6,3),(-3.9,3.4,4)):
        v,f=caja((xi-.6,yi-.5,.06),(xi+.6,yi+.5,.20));mesh('pal',v,f,pal,c=c,smooth=False);cc=[(.70,.69,.64),(.62,.60,.50),(.70,.62,.12)][r.integers(3)]
        for l in range(niv):
            for bx in range(3):
                for by in range(2):
                    q=np.array([xi-.40+bx*.40,yi-.25+by*.5,.20+l*.155+.075])+r.normal(size=3)*[.012,.015,.004];v,f=sphere((0,0,0),(1,1,1),12,8);v=np.sign(v)*np.abs(v)**.55*[.205,.255,.082]+q;V.append(v);F.append(f+k);C.append(np.tile([*(np.array(cc)*(1+r.normal()*.05)),1],(len(v),1)));k+=len(v)
    mesh('bolsas',np.vstack(V),np.vstack(F),bs,c=c,attrs={'col':np.vstack(C)})
    # reflectores bajo el alero
    ref=pbr('reflector',(.03,.03,.032),.4);foc=emit('foco',(1,.86,.66),26)
    for x_ in(-11.5,7.6,15.4):
        mesh('br',*tube(np.array([(x_,-.05,alto-.30),(x_,-.9,alto+.05)]),.022,6),gz,c=c);R=np.array([[1,0,0],[0,math.cos(.85),-math.sin(.85)],[0,math.sin(.85),math.cos(.85)]]);v,f=caja((-.22,-.05,-.15),(.22,.05,.15));mesh('rf',v@R.T+[x_,-.95,alto],f,ref,c=c,smooth=False);v,f=caja((-.19,.05,-.12),(.19,.055,.12));mesh('fo',v@R.T+[x_,-.95,alto],f,foc,c=c,smooth=False)
    return dict(alto=alto)
def luces_g(par=None,k=1.):
    L=[]
    for x_,e in((-11.5,190),(7.6,330),(15.4,330)):
        o=light('AREA',(x_,-1.25,6.25),e*k,(1,.84,.62),.45,(x_+(0 if x_<0 else (.6 if x_<10 else -.6)),.0,2.4));L.append(o)
    for x_,y_ in((-10,6),(-2.,5.2),(3,5.5),(10,6)):L.append(light('AREA',(x_,y_,6.9),210*k,(1,.72,.42),1.6,(x_,y_,0)))
    for o in L:
        if par:o.parent=par
    return L
def banderas(c):
    """4 mastiles; devuelve objetos tela para ondear"""
    al=pbr('mastil',(.62,.64,.66),.3,.7);oro=pbr('bola',(.75,.45,.10),.3,.9);T=[]
    for nm,lg,c0,c1 in(('hs',LOGO,(.0152,.0262,.0595),(.94,.45,.034)),('nid',LOGN,(1.,.638,0.),(.0103,)*3)):
        n=newmat('tela_'+nm);uv=n('UVMap').outputs[0];s=n('SeparateXYZ',Vector=uv);u,v=s.outputs[0],s.outputs[1];ar=2.8/1.15;lw=.80;lh=lw*ar*(464/1100 if nm=='hs' else 418/760);lh=min(lh,.86)
        q=n('CombineXYZ',X=n.math('DIVIDE',n.math('SUBTRACT',v,.5-lw/2),lw),Y=n.math('DIVIDE',n.math('SUBTRACT',n.math('SUBTRACT',1.,u),.5-lh/2),lh)).outputs[0];t=n.img(lg,q,False,'CLIP','Cubic');col=n.mix(t.outputs[1],(.80,.80,.79),t.outputs[0]);col=n.mix(n.math('GREATER_THAN',v,.9),col,c0);col=n.mix(n.math('LESS_THAN',v,.1),col,c1);d=n('BsdfPrincipled',Base_Color=col,Roughness=.7);tr=n('BsdfTranslucent',Color=col);T.append(n.out(n('MixShader',i={0:.35,1:d.outputs[0],2:tr.outputs[0]})))
    O=[]
    for i,(x,y,m) in enumerate(((-21,-6,0),(-14,-7.5,1),(14.5,-7.5,0),(21,-6,1))):
        mesh('mast',*tube(np.array([(x,y,0),(x,y,3.5),(x,y,7.0)]),np.array([.055,.05,.038]),12),al,c=c);v,f=sphere((x,y,7.05),(.075,)*3,14,10);mesh('bo',v,f,oro,c=c);v,f=lathe([(0,0),(.26,0),(.24,.22),(0,.24)],20,(x,y,0));mesh('ba',v,f,al,c=c,sharp=40);nu,nv=26,50;U,V=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij');uv=np.stack([U,V],-1).reshape(-1,2);o=mesh(f'tela{i}',np.zeros((nu*nv,3)),gridf(nu,nv),T[m],uv=uv,c=c);o['b']=(x,y);O.append((o,x,y,U.ravel(),V.ravel(),i))
    return O
def ondear(O,t):
    for o,x,y,u,v,i in O:
        p=i*1.7;w=u**1.1*(.13*np.sin(u*5.2-t*5.2+p+v*1.2)+.05*np.sin(u*11-t*8.3+p*2+v*3));X=x+.055+u*1.15*(1-.05*np.abs(np.sin(t*2+p)));Z=4.05+v*2.8-.10*u*u;co=np.stack([X,y+w,Z],-1);o.data.vertices.foreach_set('co',co.astype('f4').ravel());o.data.update()
def silo(c,x,y,giro):
    r=3.;h=8.;n=newmat('silo');s=n('SeparateXYZ',Vector=n.obj());an=n.math('ARCTAN2',s.outputs[1],s.outputs[0]);an=n.math('SUBTRACT',an,giro);u=n.math('ADD',n.math('DIVIDE',n.math('MULTIPLY',an,r),4.3),.5);v=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[2],4.6),1.82);t=n.img(LOGO,n('CombineXYZ',X=u,Y=v).outputs[0],False,'CLIP','Cubic');f=n.noise(.8,5,.6);sh=n('TexWhiteNoise');sh.noise_dimensions='2D';n.set(sh,'Vector',n('CombineXYZ',X=n.math('FLOOR',n.math('MULTIPLY',an,2.4)),Y=n.math('FLOOR',n.math('DIVIDE',s.outputs[2],1.12))).outputs[0]);col=n.mix(.6,(.56,.575,.59),n.mix(f,(.6,)*3,(1.15,)*3),'MULTIPLY');col=n.mix(.5,col,n.mix(sh.outputs[0],(.72,)*3,(1.18,)*3),'MULTIPLY');col=n.mix(t.outputs[1],col,t.outputs[0]);ms=n.out(n('BsdfPrincipled',Base_Color=col,Roughness=.36,Metallic=n.math('MULTIPLY',n.math('SUBTRACT',1.,t.outputs[1]),.75)))
    z=np.linspace(0,h,220);rr=r+.022*np.sin(z*2*math.pi/.105);E=bpy.data.objects.new('silo',None);c.objects.link(E);E.location=(x,y,0);P=[]
    P.append(mesh('sc',*lathe(np.c_[rr,z],72),ms,c=c));gz=bpy.data.materials['galva'];P.append(mesh('st',*lathe([(3.16,7.95),(3.10,8.05),(1.6,9.35),(.40,10.35),(.36,10.40),(.36,10.75),(.46,10.78),(.46,10.86),(0,10.98)],72),pbr('st_',(.58,.60,.62),.34,.75),c=c,sharp=25));P.append(mesh('sb',*lathe([(3.3,0),(3.3,.22),(3.0,.24)],48),bpy.data.materials['cemento'],c=c,sharp=30))
    for i in range(24):
        a=i/24*6.283;q=np.array([(3.10*math.cos(a),3.10*math.sin(a),8.08),(1.6*math.cos(a),1.6*math.sin(a),9.40),(.42*math.cos(a),.42*math.sin(a),10.38)]);P.append(mesh('ri',*tube(q,.022,5),gz,c=c))
        if i%2==0:P.append(mesh('mo',*tube(np.array([(3.05*math.cos(a),3.05*math.sin(a),.2),(3.05*math.cos(a),3.05*math.sin(a),7.95)]),.035,5),gz,c=c))
    a=giro+.95;d=np.array([math.cos(a),math.sin(a)]);e=np.array([-d[1],d[0]]);b=d*3.22
    for k in(-.22,.22):P.append(mesh('es',*tube(np.array([(*(b+e*k),.3),(*(b+e*k),8.6)]),.022,6),gz,c=c))
    for zz in np.arange(.6,8.5,.30):P.append(mesh('pe',*tube(np.array([(*(b-e*.22),zz),(*(b+e*.22),zz)]),.012,5),gz,c=c))
    for zz in np.arange(2.6,8.7,.9):u=np.linspace(-1.9,1.9,14);P.append(mesh('ja',*tube(np.c_[b[0]+d[0]*(.36*np.cos(u)+.30)+e[0]*.36*np.sin(u),b[1]+d[1]*(.36*np.cos(u)+.30)+e[1]*.36*np.sin(u),np.full(14,zz)],.010,5),gz,c=c))
    for o in P:o.parent=E
    return E
def oficina(c):
    m=pbr('ofi',(.68,.62,.50),.85);t=pbr('ofit',(.26,.11,.06),.7);w=emit('ofiv',(1,.62,.28),3.2)
    v,f=caja((-8,18.5,0),(8,24.5,3.2));mesh('of',v,f,m,c=c,smooth=False);v,f=caja((-8.4,18.1,3.2),(8.4,24.9,3.5));mesh('oft',v,f,t,c=c,smooth=False)
def forklift(c,x,y,giro):
    """autoelevador amarillo con contrapeso negro"""
    am=pbr('am',(.80,.42,.015),.32,0,Coat_Weight=.5);ng=pbr('ng',(.022,.022,.024),.5);gm=pbr('gm',(.014,.014,.015),.85);gr=pbr('gr',(.10,.10,.105),.4,.6);as_=pbr('as',(.03,.03,.032),.6);rj=emit('stop',(1,.05,.02),3);E=bpy.data.objects.new('forklift',None);c.objects.link(E);E.location=(x,y,0);E.rotation_euler=(0,0,giro);P=[]
    B=lambda lo,hi,m,b=.03:P.append(mod_b(mesh('fk',*caja(lo,hi),m,c=c,smooth=False),b))
    def mod_b(o,b):
        q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;q.limit_method='ANGLE';return o
    B((-1.02,-.56,.30),(.70,.56,.86),am,.06);B((-1.55,-.55,.34),(-.98,.55,1.18),ng,.12);B((-.98,-.50,.84),(-.10,.50,1.16),am,.07);B((-.72,-.26,1.14),(-.22,.26,1.30),as_,.05);B((-.84,-.26,1.26),(-.70,.26,1.80),as_,.05);B((.48,-.50,.80),(.72,.50,1.22),am,.05)
    for a,b in(((-.92,.50,1.12),(-.72,.48,2.14)),((-.92,-.50,1.12),(-.72,-.48,2.14)),((.62,.50,1.18),(.30,.48,2.14)),((.62,-.50,1.18),(.30,-.48,2.14))):P.append(mesh('jk',*tube(np.array([a,b]),.035,8),ng,c=c))
    for y_ in np.linspace(-.44,.44,8):P.append(mesh('jt',*caja((-.76,y_-.02,2.12),(.34,y_+.02,2.17)),ng,c=c,smooth=False))
    for y_ in(-.5,.5):P.append(mesh('jt',*caja((-.80,y_-.03,2.10),(.38,y_+.03,2.18)),ng,c=c,smooth=False))
    for x_,r_,w in((.52,.345,.26),(-1.02,.275,.20)):
        for s in(-1,1):P.append(mesh('rq',*lathe([(0,-w/2),(r_*.55,-w/2),(r_*.62,-w/2+.02),(r_*.94,-w/2),(r_,-w/2+.04),(r_,w/2-.04),(r_*.94,w/2),(r_*.62,w/2-.02),(r_*.55,w/2),(0,w/2)],28,(x_,s*.50,r_),(0,1,0)),gm,c=c,sharp=35));P.append(mesh('ll',*lathe([(0,-w/2-.012),(r_*.5,-w/2-.012),(r_*.5,w/2+.012),(0,w/2+.012)],20,(x_,s*.50,r_),(0,1,0)),am,c=c,sharp=35))
    for s in(-1,1):P.append(mesh('ms',*caja((.80,s*.36-.05,.10),(.94,s*.36+.05,2.10)),gr,c=c,smooth=False));P.append(mesh('un',*caja((.98,s*.26-.055,.10),(2.05,s*.26+.055,.145)),gr,c=c,smooth=False));P.append(mesh('un',*caja((.98,s*.26-.055,.10),(1.03,s*.26+.055,.62)),gr,c=c,smooth=False));P.append(mesh('st',*caja((-1.56,s*.42-.05,.98),(-1.545,s*.42+.05,1.08)),rj,c=c,smooth=False))
    for z_ in(.22,.58,1.05,2.04):P.append(mesh('tr',*caja((.82,-.40,z_),(.96,.40,z_+.07)),gr,c=c,smooth=False))
    a=np.linspace(0,6.283,20);P.append(mesh('vol',*tube(np.c_[.32+.10*np.cos(a),.17*np.sin(a),1.42+.08*np.cos(a)],.014,6),ng,c=c));v,f=sphere((-.2,0,2.24),(.06,.06,.07),12,8);P.append(mesh('bal',v,f,emit('baliza',(1,.38,.02),6),c=c))
    # caja de regalo arriba de las unas
    rg=pbr('regalo',(.45,.012,.014),.35,0,Coat_Weight=.5);do=pbr('moño',(.85,.55,.14),.25,.6);B((1.06,-.48,.16),(2.0,.48,1.00),rg,.012);B((1.45,-.487,.15),(1.61,.487,1.008),do,.004);B((1.05,-.08,.15),(2.01,.08,1.009),do,.004)
    for s in(-1,1):u=np.linspace(0,1,26);P.append(mesh('mo',*sweep(np.c_[1.53+0*u,s*(.30*np.sin(u*math.pi)*(1-.15*u)),1.01+.26*np.sin(u*math.pi)**.7*np.sin(u*math.pi*.92+.12)],np.array([(-.05,0),(.05,0),(.05,.006),(-.05,.006)])),do,c=c))
    for o in P:o.parent=E
    return E
def patio(c):
    """playon de tierra apisonada con huellas, pasto en los bordes"""
    n=newmat('playon');o=n.obj();s=n('SeparateXYZ',Vector=o);x,y=s.outputs[0],s.outputs[1];a=n.noise(.18,5,.6);b=n.noise(1.7,6,.68);g=n.noise(14,4,.7);d=n.noise(60,3,.6);col=n.mix(a,(.150,.110,.075),(.255,.200,.145));col=n.mix(.6,col,n.mix(b,(.62,)*3,(1.30,)*3),'MULTIPLY');col=n.mix(.5,col,n.mix(g,(.6,)*3,(1.4,)*3),'MULTIPLY');wd=n.math('ADD',y,n.math('MULTIPLY',n.math('SINE',n.math('MULTIPLY',x,.11)),2.2));H=[]
    hu=0.
    for q in(-9.,-7.35,-14.2,-12.5):
        k=n.math('ABSOLUTE',n.math('SUBTRACT',wd,q));z=n.math('SUBTRACT',1.,n.ramp(k,[(.12,0),(.26,1)]));hu=z if isinstance(hu,float) else n.math('MAXIMUM',hu,z)
    tk=n.math('MULTIPLY',hu,n.math('ADD',.5,n.math('MULTIPLY',n.math('SINE',n.math('MULTIPLY',x,46.)),.5)));col=n.mix(n.math('MULTIPLY',hu,.45),col,(.10,.072,.050));h=n.math('ADD',n.math('ADD',n.math('MULTIPLY',b,.5),n.math('MULTIPLY',g,.22)),n.math('ADD',n.math('MULTIPLY',d,.05),n.math('MULTIPLY',tk,-.10)));al=n('MapRange');al.interpolation_type='SMOOTHSTEP'
    # borde irregular
    ex=n.math('DIVIDE',n.math('SUBTRACT',x,2.),44.);ey=n.math('DIVIDE',n.math('ADD',y,6.),27.);rr=n.math('SQRT',n.math('ADD',n.math('MULTIPLY',ex,ex),n.math('MULTIPLY',ey,ey)));rr=n.math('ADD',rr,n.math('MULTIPLY',n.math('SUBTRACT',n.noise(.35,5,.65),.5),.45));n.set(al,0,rr);n.set(al,1,.92);n.set(al,2,1.02);n.set(al,3,1.);n.set(al,4,0.);pm=n.math('ADD',n.noise(.16,3,.5,v=n.vadd2(o,5.3)),n.math('MULTIPLY',hu,.055));pm=n.math('ADD',pm,n.math('MULTIPLY',n.math('SUBTRACT',b,.5),.07));pu=n('MapRange');pu.interpolation_type='SMOOTHSTEP';n.set(pu,0,pm);n.set(pu,1,.600);n.set(pu,2,.622);hm=n('MapRange');hm.interpolation_type='SMOOTHSTEP';n.set(hm,0,pm);n.set(hm,1,.53);n.set(hm,2,.61);col=n.mix(n.math('MULTIPLY',hm.outputs[0],.62),col,(.050,.036,.026));col=n.mix(pu.outputs[0],col,(.018,.014,.011));bs=n('BsdfPrincipled',Base_Color=col,Roughness=n.math('SUBTRACT',n.math('SUBTRACT',.93,n.math('MULTIPLY',hm.outputs[0],.38)),n.math('MULTIPLY',pu.outputs[0],.52)),Normal=n.bump(n.math('MULTIPLY',h,n.math('SUBTRACT',1.,pu.outputs[0])),.75,.05),i={'Specular IOR Level':.45});tr=n('BsdfTransparent');m=n.out(n('MixShader',i={0:al.outputs[0],1:tr.outputs[0],2:bs.outputs[0]}))
    v=np.array([(-60,-45,.035),(64,-45,.035),(64,34,.035),(-60,34,.035)],float);mesh('playon',v,[[0,1,2,3]],m,c=c,smooth=False)
def build(c):
    galpon(c);O=banderas(c);silo(c,41.,1.5,-2.25);silo(c,49.5,4.0,-2.30);oficina(c);forklift(c,-8.6,-6.0,-2.35);patio(c);return O
if __name__=='__main__':
    reset();c=coll('galpon');O=build(c);ondear(O,1.2);bpy.data.collections['galpon'].use_fake_user=True;bpy.ops.wm.save_as_mainfile(filepath=S+'galpon.blend');W,H,spp=[int(q) for q in sys.argv[1:4]];setup(W,H,spp);world(S+'tex/dusk.exr',1.3,math.radians(-90));luces_g();v=np.array([(-900,-900,0),(900,-900,0),(900,900,0),(-900,900,0)],float);mesh('pasto',v,[[0,1,2,3]],pbr('pasto',(.05,.085,.025),.95),c=c,smooth=False)
    for k,(l,t,f) in {'a':((3,-31,2.2),(8.2,0,6.4),24),'b':((9,-16,1.7),(11.5,0,3.6),30),'c':((-34,-30,9),(6,2,3),30)}.items():
        if len(sys.argv)<5 or k in sys.argv[4]:camera(l,t,f);shoot(S+f'vg_{k}.png')
