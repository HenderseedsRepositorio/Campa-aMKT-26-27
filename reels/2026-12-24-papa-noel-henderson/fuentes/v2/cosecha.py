from hair import *
import pueblo_b as PB,geo2 as G
def perfil(p,y0,y1):
    """extruye un perfil lateral (x,z) entre y0 e y1"""
    p=np.array(p,float);k=len(p);v=np.concatenate([np.c_[p[:,0],np.full(k,y0),p[:,1]],np.c_[p[:,0],np.full(k,y1),p[:,1]]]);f=[[i,(i+1)%k,k+(i+1)%k,k+i] for i in range(k)]+[list(range(k))[::-1],[k+i for i in range(k)]];return v,f
def caja(a,b):
    (x0,y0,z0),(x1,y1,z1)=a,b;return perfil([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],y0,y1)
def junta(L):
    V=[];F=[];n=0
    for v,f in L:V.append(np.asarray(v,float));F+=[[int(i)+n for i in q] for q in (f.tolist() if hasattr(f,'tolist') else f)];n+=len(v)
    return np.vstack(V),F
def rueda(x,y,r,w,lug=20):
    G_=[lathe([(0,-w*.30),(r*.52,-w*.30),(r*.56,-w*.5),(r*.90,-w*.5),(r*.97,-w*.42),(r*.97,w*.42),(r*.90,w*.5),(r*.56,w*.5),(r*.52,w*.30),(0,w*.30)],36,(x,y,r),(0,1,0))]
    for i in range(lug*2):
        a=i*math.pi/lug;s=1 if i%2 else -1;c,q=math.cos(a),math.sin(a);R=np.array([[c,0,q],[0,1,0],[-q,0,c]]);b=np.array([(-.035,0,r*.955),(.035,0,r*.955),(.035,0,r*1.02),(-.035,0,r*1.02)]);v=np.concatenate([b,b+[.13,0,0]]);v[:4,1]=s*.02*w;v[4:,1]=s*.46*w;v=v@R.T+[x,y,r];G_.append((v,[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]))
    return junta(G_),lathe([(0,-w*.20),(r*.20,-w*.22),(r*.30,-w*.12),(r*.50,-w*.30),(r*.555,-w*.42),(r*.555,w*.42),(r*.50,w*.30),(r*.30,w*.12),(r*.20,w*.22),(0,w*.20)],28,(x,y,r),(0,1,0))
def mats():
    M={};n=newmat('verde_m');f=n.noise(1.3,5,.6,v=n.obj());z=n('SeparateXYZ',Vector=n.obj()).outputs[2];d=n.math('MULTIPLY',n.ramp(f,[(.35,.15),(.75,.85)]),n.ramp(n.math('DIVIDE',z,4.),[(.2,1.),(.9,.45)]));M['v']=n.out(n('BsdfPrincipled',Base_Color=n.mix(d,(.018,.115,.028),(.20,.155,.085)),Roughness=n.math('ADD',.28,n.math('MULTIPLY',d,.5)),i={'Coat Weight':.3}))
    M['a']=pbr('amarillo_m',(.72,.47,.03),.45);M['g']=pbr('goma_m',(.022,.021,.020),.85);M['n']=pbr('negro_m',(.030,.030,.031),.5);M['m']=pbr('metal_m',(.42,.41,.39),.42,.8);M['vi']=pbr('vidrio_m',(.015,.020,.024),.05,0,Coat_Weight=1.);M['lw']=emit('foco_m',(1,.90,.70),26);M['lr']=emit('rojo_m',(1,.04,.02),7);M['la']=emit('baliza_m',(1,.42,.04),16);M['ci']=emit('cabina_m',(1,.80,.52),.55);M['r']=pbr('rojo_t',(.36,.022,.018),.42)
    n=newmat('grano');f=n.noise(14,4,.75,v=n.obj());g=n.noise(1.7,3,.6,v=n.obj());M['gr']=n.out(n('BsdfPrincipled',Base_Color=n.mix(n.math('ADD',n.math('MULTIPLY',f,.6),n.math('MULTIPLY',g,.4)),(.17,.085,.022),(.50,.30,.095)),Roughness=.9,Normal=n.bump(f,.9,.05)));return M
def cosechadora(c,M,tubo=False,pref='c'):
    A={k:[] for k in M};a=lambda m,*g:A[m].extend(g)
    a('v',perfil([(1.35,1.45),(1.35,2.25),(1.05,2.35),(.95,3.30),(-2.7,3.46),(-3.9,3.16),(-4.45,2.45),(-4.5,1.65),(-3.2,1.30),(.6,1.15)],-1.52,1.52),perfil([(-.35,1.62),(-.35,3.02),(-2.6,3.12),(-3.7,2.85),(-4.1,2.2),(-4.1,1.75)],-1.60,1.60))
    a('n',perfil([(-.55,2.00),(-.55,2.85),(-1.9,2.92),(-1.9,2.00)],-1.625,1.625),caja((-4.95,-1.15,.95),(-4.35,1.15,1.72)),caja((-.4,-.85,.75),(1.7,.85,1.35)));a('a',perfil([(-.35,1.72),(-.35,1.84),(-4.0,1.84),(-4.05,1.72)],-1.615,1.615))
    # tolva abierta con trigo
    for (p,q,r,s) in(((.85,-1.42,3.28),(.85,1.42,3.28),(1.10,1.72,4.02),(1.10,-1.72,4.02)),((-2.35,-1.42,3.42),(-2.35,1.42,3.42),(-2.65,1.72,4.06),(-2.65,-1.72,4.06)),((.85,1.42,3.28),(-2.35,1.42,3.42),(-2.65,1.72,4.06),(1.10,1.72,4.02)),((.85,-1.42,3.28),(-2.35,-1.42,3.42),(-2.65,-1.72,4.06),(1.10,-1.72,4.02))):a('v',(np.array([p,q,r,s]),[[0,1,2,3]]))
    u=np.linspace(-1,1,17);X,Y=np.meshgrid(u,u,indexing='ij');Z=3.42+.78*np.exp(-(X**2+Y**2)*2.6);a('gr',(np.stack([-.77+X*1.72,Y*1.56,Z],-1).reshape(-1,3),gridf(17,17)))
    # cabina
    a('vi',perfil([(1.05,2.05),(2.45,2.05),(2.72,2.75),(2.55,3.72),(1.05,3.72)],-.96,.96));a('v',perfil([(.95,3.72),(2.95,3.72),(3.0,3.82),(2.8,3.97),(1.0,3.97)],-1.10,1.10));a('n',caja((1.0,-1.0,1.75),(2.5,1.0,2.06)));a('ci',(np.array([(1.12,-.80,2.5),(1.12,.80,2.5),(1.12,.80,3.6),(1.12,-.80,3.6)]),[[0,1,2,3]]))
    for y in(.99,-.99):a('n',tube(np.array([(2.45,y,2.05),(2.72,y,2.75),(2.55,y,3.72)]),.035,5),tube(np.array([(1.08,y,2.05),(1.08,y,3.72)]),.035,5))
    # embocador y plataforma
    a('v',perfil([(1.35,1.05),(3.62,.36),(3.62,1.02),(1.5,1.78)],-.74,.74));w=4.62;a('v',caja((3.55,-w,.24),(3.68,w,1.30)),caja((3.45,-w,1.24),(3.72,w,1.40)));a('m',perfil([(3.6,.14),(4.72,.10),(4.74,.15),(3.6,.24)],-w,w));
    for y in(w,-w):a('v',perfil([(3.55,.12),(5.55,.14),(5.0,.62),(3.9,1.15),(3.55,1.32)],y-.05,y+.05))
    t=np.linspace(-1,1,260);a('m',lathe([(0,-w+.1),(.19,-w+.1),(.19,w-.1),(0,w-.1)],14,(4.02,0,.52),(0,1,0)));sg=np.sign(t);ph=np.abs(t)*2*math.pi*8;ri=np.c_[4.02+.19*np.cos(ph),t*(w-.12),.52+.19*np.sin(ph)*sg];ro=np.c_[4.02+.34*np.cos(ph),t*(w-.12),.52+.34*np.sin(ph)*sg];a('m',(np.vstack([ri,ro]),[[i,i+1,260+i+1,260+i] for i in range(259)]))
    # ruedas
    for x,y,r,q in((1.62,1.72,.98,.78),(1.62,-1.72,.98,.78),(-3.45,1.38,.64,.48),(-3.45,-1.38,.64,.48)):g,l=rueda(x,y,r,q);a('g',g);a('a',l)
    # tubo de descarga, escalera, barandas
    P=[(.15,1.62,2.6),(.15,1.68,3.45),(.0,1.76,3.62)]+([(.0,3.5,3.95),(.0,6.4,4.35),(.0,6.75,4.20)] if tubo else [(-2.5,1.86,3.60),(-5.2,1.92,3.52)]);a('v',tube(spline(np.array(P),40),.185,12))
    if tubo:a('n',lathe([(.19,0),(.24,.55),(.20,.60)],12,(.0,6.75,4.22),(0,.25,-1)))
    for z in(.75,1.1,1.45,1.8):a('m',tube(np.array([(1.30,1.98,z),(1.72,1.98,z)]),.022,5))
    a('m',tube(np.array([(1.30,1.98,.7),(1.30,1.98,2.9)]),.022,5),tube(np.array([(1.72,1.98,.7),(1.72,1.98,2.9)]),.022,5),tube(spline(np.array([(.9,1.95,2.2),(.9,1.95,3.1),(2.4,1.95,3.1),(2.4,1.95,2.2)]),24),.02,5));a('n',lathe([(0,0),(.07,0),(.07,.75),(0,.75)],10,(-2.9,-.9,3.45),(0,0,1)))
    # luces
    for y in(-.92,-.62,-.32,.32,.62,.92):a('lw',caja((2.99,y-.085,3.80),(3.035,y+.085,3.91)))
    for y in(-1.25,-1.05,1.05,1.25):a('lw',caja((1.36,y-.07,2.05),(1.40,y+.07,2.17)))
    for y in(-1.3,1.3):a('lr',caja((-4.53,y-.10,2.0),(-4.49,y+.10,2.16)))
    a('la',sphere((1.35,.78,4.07),(.085,.085,.11),12,8));a('lw',caja((-4.50,-.45,2.70),(-4.46,-.30,2.80)),caja((-4.50,.30,2.70),(-4.46,.45,2.80)))
    for k,g in A.items():
        if g:v,f=junta(g);o=mesh(f'{pref}_{k}',v,f,M[k],c=c,smooth=k in('gr',),sharp=38)
    # molinete (gira)
    R=[tube(np.array([(0,-w+.15,0),(0,w-.15,0)]),.075,8)];r=.64
    for i in range(6):
        an=i*math.pi/3;x,z=r*math.cos(an),r*math.sin(an);R.append(tube(np.array([(x,-w+.15,z),(x,w-.15,z)]),.030,5))
        for y in np.linspace(-w+.15,w-.15,6):R.append(tube(np.array([(0,y,0),(x,y,z)]),.018,4))
        for y in np.arange(-w+.25,w-.2,.22):R.append(tube(np.array([(x,y,z),(x-.05,y,z-.24)]),.008,3))
    v,f=junta(R);o=mesh(f'{pref}_molinete',v,f,M['a'],c=c);o.location=(4.72,0,1.22);return o
def tractor(c,M,pref='t'):
    A={k:[] for k in M};a=lambda m,*g:A[m].extend(g)
    a('v',perfil([(.55,1.05),(2.75,1.05),(2.85,1.35),(2.6,1.72),(.55,1.92)],-.46,.46),perfil([(-1.25,1.45),(-.9,1.95),(-.2,2.0),(.3,1.55),(.3,1.35),(-1.2,1.25)],-1.12,1.12));a('vi',perfil([(-1.0,1.85),(.55,1.70),(.42,2.95),(-.92,2.95)],-.78,.78));a('v',perfil([(-1.15,2.95),(.62,2.95),(.55,3.12),(-1.1,3.14)],-.88,.88));a('ci',caja((-.8,-.6,2.0),(-.78,.6,2.8)));a('n',lathe([(0,0),(.05,0),(.05,1.0),(0,1.0)],8,(1.4,-.52,1.7),(0,0,1)))
    for x,y,r,q in((-.55,1.05,.98,.56),(-.55,-1.05,.98,.56),(2.15,.95,.66,.42),(2.15,-.95,.66,.42)):g,l=rueda(x,y,r,q);a('g',g);a('a',l)
    for y in(-.7,-.4,.4,.7):a('lw',caja((.63,y-.08,2.98),(.67,y+.08,3.08)))
    a('lw',caja((2.86,-.32,1.36),(2.89,-.12,1.50)),caja((2.86,.12,1.36),(2.89,.32,1.50)));a('la',sphere((-.9,.7,3.24),(.08,.08,.10),12,8))
    # tolva autodescargable
    x0=-5.2;T=[(-2.3,-1.45),(2.3,-1.45),(2.3,1.45),(-2.3,1.45)];B=[(-1.1,-.45),(1.1,-.45),(1.1,.45),(-1.1,.45)];v=np.array([(x0+x,y,2.55) for x,y in T]+[(x0+x,y,1.05) for x,y in B]+[(x0+x,y,3.25) for x,y in T]);a('r',(v,[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[0,1,9,8],[1,2,10,9],[2,3,11,10],[3,0,8,11]]))
    for q in(-2.3,-1.15,0,1.15,2.3):
        for s in(1,-1):a('n',tube(np.array([(x0+q,s*1.47,3.25),(x0+q,s*1.47,2.55),(x0+q*.5,s*.47,1.05)]),.045,5))
    u=np.linspace(-1,1,17);X,Y=np.meshgrid(u,u,indexing='ij');a('gr',(np.stack([x0+X*2.26,Y*1.42,2.62+.98*np.exp(-((X-.06)**2*3.4+Y**2*2.2))],-1).reshape(-1,3),gridf(17,17)));a('n',tube(np.array([(-1.2,0,.75),(x0+2.2,0,.85),(x0-1.8,0,.95)]),.10,6))
    for y in(1.35,-1.35):g,l=rueda(x0-.2,y,.86,.62);a('g',g);a('a',l)
    for y in(-1.2,1.2):a('lr',caja((x0-2.34,y-.10,2.3),(x0-2.31,y+.10,2.42)))
    for k,g in A.items():
        if g:v,f=junta(g);mesh(f'{pref}_{k}',v,f,M[k],c=c,smooth=k=='gr',sharp=38)
def campo(c,far=300.):
    """trigo en pie, rastrojo con hileras de paja y suelo"""
    W=lambda u,l:np.array([G.FX,G.FY])+np.outer(u,G.UH)+np.outer(l,G.LH)
    n=newmat('lote');uv=n('UVMap').outputs[0];s=n('SeparateXYZ',Vector=uv);u,l=s.outputs[0],s.outputs[1];ob=n.obj();f1,f2,f3=n.noise(.9,4,.6,v=ob),n.noise(.10,4,.6,v=ob),n.noise(4.5,3,.65,v=ob);st=n.math('ABSOLUTE',n.math('SUBTRACT',n.math('FRACT',n.math('ADD',n.math('DIVIDE',l,9.1),.5)),.5));hil=n.math('MULTIPLY',PB.smooth(n,n.math('ADD',st,n.math('MULTIPLY',n.math('SUBTRACT',f1,.5),.09)),.16,.05),.85);sur=n.math('ADD',.5,n.math('MULTIPLY',.5,n.math('SINE',n.math('MULTIPLY',l,2*math.pi/.35))))
    ras=n.mix(f3,(.135,.092,.045),(.33,.235,.115));ras=n.mix(n.math('MULTIPLY',sur,.45),ras,(.075,.052,.030));ras=n.mix(hil,ras,n.mix(f3,(.36,.255,.12),(.58,.43,.22)));ras=n.mix(n.math('MULTIPLY',n.ramp(f2,[(.42,0),(.66,1)]),.35),ras,(.12,.085,.050));L=PB.lum
    b=n('BsdfPrincipled',Base_Color=ras,Roughness=.95,Normal=n.bump(n.math('ADD',f3,n.math('MULTIPLY',hil,.8)),.6,.06),i={'Specular IOR Level':.15});m1=n.out(b)
    n=newmat('bajo_trigo');f=n.noise(1.4,4,.65,v=n.obj());m2=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(.10,.066,.028),(.235,.158,.066)),Roughness=1.))
    q=np.array([(-420,-330),(420,-330),(420,330),(-420,330)],float);p=W(q[:,0],q[:,1]);mesh('lote',np.c_[p,np.full(4,.03)],[[0,1,2,3]],m1,smooth=False,uv=q[[0,1,2,3]],c=c)
    # zonas en pie: adelante de cada maquina y todo lo que queda a la derecha (l<-13.7)
    def pie(u,l,t=0.):return ((l<4.6)&(l>-4.5)&(u>16+4.9))|((l<=-4.5)&(l>-13.65)&(u>2+4.9))|((l<=-13.65))
    T=coll('v_trigo',False);ns=newmat('trigo');a=ns.attr('col');oi=ns('ObjectInfo').outputs['Random'];a=ns.mix(oi,ns.mix(1.,a,(.72,.70,.66),'MULTIPLY'),ns.mix(1.,a,(1.28,1.22,1.12),'MULTIPLY'));d=ns('BsdfPrincipled',Base_Color=a,Roughness=.65,i={'Specular IOR Level':.3});t=ns('BsdfTranslucent',Color=a);mt=ns.out(ns('MixShader',i={0:.32,1:d.outputs[0],2:t.outputs[0]}))
    for v in range(5):
        r=np.random.default_rng(20+v);V_=[];F_=[];C=[];k=46
        for i in range(k):
            p=r.uniform(-.30,.30,2);h=r.uniform(.70,.90);an=r.random()*6.28;ln=r.uniform(.02,.16);dx,dy=math.cos(an),math.sin(an);w=.0045;b=len(V_);s=np.array([-dy,dx,0])
            for zz,ww in((0,1.),(.55,1.),(.88,.8),(.885,2.6),(.94,3.0),(1.0,.5)):q=np.array([p[0]+dx*ln*zz**2,p[1]+dy*ln*zz**2,h*zz]);V_+=[q-s*w*ww,q+s*w*ww];C+=[np.array([.50,.335,.125])*(.45+.62*zz)*(1.12 if zz>.88 else 1)]*2
            F_+=[[b+2*j,b+2*j+1,b+2*j+3,b+2*j+2] for j in range(5)]
        mesh(f'v{v}',np.array(V_),np.array(F_),mt,smooth=False,attrs={'col':np.c_[np.array(C),np.ones(len(C))]},c=T)
    r=np.random.default_rng(5);N=330000;d=r.random(N)**.62*far;a_=r.random(N)*6.283;ct=np.array([-6.,-6.]);U,L_=ct[0]+np.cos(a_)*d,ct[1]+np.sin(a_)*d;k=pie(U,L_)&(np.abs(U)<400)&(np.abs(L_)<320);U,L_,d=U[k],L_[k],d[k];p=W(U,L_);sc_=r.uniform(.88,1.12,len(U));gr=1+np.clip(d-50,0,300)/70.;al=1+.10*np.sin(U*.13+L_*.05)+.07*np.sin(L_*.31-U*.07);PB.scatter('trigo',np.c_[p,0*d],np.c_[r.normal(size=len(U))*.05,r.normal(size=len(U))*.05,r.random(len(U))*6.28],np.c_[sc_*gr*1.1,sc_*gr*1.1,sc_*al],r.integers(0,5,len(U)),T,c);print('trigo',len(U))
    # panos oscuros bajo el trigo
    P=[[(20.9,-4.5),(420,-4.5),(420,4.6),(20.9,4.6)],[(6.9,-13.65),(420,-13.65),(420,-4.5),(6.9,-4.5)],[(-420,-330),(420,-330),(420,-13.65),(-420,-13.65)]]
    for i,q in enumerate(P):q=np.array(q,float);w=W(q[:,0],q[:,1]);mesh(f'bajo{i}',np.c_[w,np.full(4,.10)],[[0,1,2,3]],m2,smooth=False,c=c)
    # cuerpo del cultivo lejos (volumen con color de espiga)
    n=newmat('manto');f=n.noise(2.2,4,.7,v=n.obj());g=n.noise(.07,3,.6,v=n.obj());m3=n.out(n('BsdfPrincipled',Base_Color=n.mix(g,n.mix(f,(.20,.135,.052),(.44,.30,.12)),n.mix(f,(.26,.175,.066),(.52,.36,.15))),Roughness=.9,Normal=n.bump(f,.8,.15)))
    for i,q in enumerate(([(170,-13.65),(420,-13.65),(420,4.6),(170,4.6)],[(-420,-330),(420,-330),(420,-170),(-420,-170)],[(170,-170),(420,-170),(420,-13.65),(170,-13.65)],[(-420,-170),(-170,-170),(-170,-13.65),(-420,-13.65)])):q=np.array(q,float);w=W(q[:,0],q[:,1]);mesh(f'manto{i}',np.c_[w,np.full(4,.70)],[[0,1,2,3]],m3,smooth=False,c=c)
    # rastrojo cortito
    Tr=coll('v_rastrojo',False)
    for v in range(3):
        r2=np.random.default_rng(60+v);V_=[];F_=[];C=[]
        for i in range(34):
            x=r2.uniform(-.45,.45);y=round(r2.uniform(-1.4,1.4))*.35+r2.normal()*.02;h=r2.uniform(.10,.20);an=r2.random()*3.14;s=np.array([math.cos(an),math.sin(an),0])*.006;b=len(V_);o=np.array([r2.normal()*.03,r2.normal()*.03,h]);p0=np.array([x,y,0]);V_+=[p0-s,p0+s,p0+o+s,p0+o-s];F_.append([b,b+1,b+2,b+3]);C+=[np.array([.40,.28,.12])]*2+[np.array([.58,.43,.22])]*2
        mesh(f'v{v}',np.array(V_),np.array(F_),mt,smooth=False,attrs={'col':np.c_[np.array(C),np.ones(len(C))]},c=Tr)
    N=90000;d=r.random(N)**.7*110;a_=r.random(N)*6.283;U,L_=ct[0]+np.cos(a_)*d,ct[1]+12+np.sin(a_)*d;k=~pie(U-.4,L_);U,L_=U[k],L_[k];p=W(U,L_);PB.scatter('rastrojo',np.c_[p,0*U+.03],np.c_[0*U,0*U,np.full(len(U),G.AH)+(r.random(len(U))<.5)*math.pi],np.tile([1,1,1.],(len(U),1))*r.uniform(.8,1.2,len(U))[:,None],r.integers(0,3,len(U)),Tr,c)
def maquinas(c):
    M=mats();O=[]
    for i,(k,u,l) in enumerate(G.MAQ):
        R=bpy.data.objects.new(f'maq{i}',None);c.objects.link(R);q=coll(f'maq_{i}');rl=None
        if k=='c':rl=cosechadora(q,M,tubo=(i==0),pref=f'c{i}')
        else:tractor(q,M,f't{i}')
        for o in q.objects:o.parent=R
        L=[]
        if k=='c':
            for y in(.7,-.7):L.append(((3.05,y,3.85),(16,y*3.2,.2),2600,68))
            L.append(((-4.6,0,2.75),(-12,0,.0),420,80))
        else:L.append(((2.95,0,1.6),(16,0,.2),900,60))
        for a,b,e,an in L:o=light('SPOT',a,e,(1,.88,.68),.12,b);o.data.spot_size=math.radians(an);o.data.spot_blend=.7;o.parent=R
        O.append((R,rl))
    return O
def mover(O,t):
    for i,(R,rl) in enumerate(O):
        p,a=G.maq(i,t);R.location=p;R.rotation_euler=(math.radians(.35)*math.sin(t*5+i),math.radians(.3)*math.sin(t*6.3+2*i),a)
        if rl:rl.rotation_euler=(0,2*math.pi*.42*t+i,0)
