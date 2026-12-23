from hair import *
def nz(p,f,s):return noise3(p,f,s)[:,0]
def box(L,W,H,b=.012,n=5):
    """caja de bordes redondeados"""
    g=[];u=np.linspace(-1,1,14)
    for ax in range(3):
        for sg in(1,-1):
            A_,B_=np.meshgrid(u,u,indexing='ij');P=np.zeros((14,14,3));P[...,ax]=sg;P[...,(ax+1)%3]=A_;P[...,(ax+2)%3]=B_*sg;g.append((P.reshape(-1,3),gridf(14,14)))
    v,f=joinm(g);h=np.array([L,W,H])/2;t=np.sign(v)*(np.abs(v)**1.0);p=t*h;c=np.clip(p,-(h-b),h-b);d=p-c;l=np.linalg.norm(d,axis=1,keepdims=True);return c+d/np.maximum(l,1e-9)*np.minimum(l,b)*(l>1e-9),f
def xf(v,loc,rot):
    from mathutils import Euler
    R=np.array(Euler([math.radians(a) for a in rot]).to_matrix());return v@R.T+np.array(loc)
def mats(M):
    def papel(n_,c1,c2,kind):
        n=newmat(n_);uv=n.obj();s=n('SeparateXYZ',Vector=uv);x,y,z=s.outputs[0],s.outputs[1],s.outputs[2]
        if kind=='rayas':f=n.math('GREATER_THAN',n.math('SINE',n.math('MULTIPLY',n.math('ADD',x,n.math('ADD',y,z)),95)),.1)
        elif kind=='puntos':v=n('TexVoronoi',i={'Scale':30,'Randomness':.0});n.set(v,'Vector',uv);f=n.math('LESS_THAN',v.outputs[0],.22)
        elif kind=='estrellas':v=n('TexVoronoi',i={'Scale':22,'Randomness':.7});n.set(v,'Vector',uv);f=n.math('LESS_THAN',v.outputs[0],.16)
        else:f=0
        cr=n.noise(9,5,.6);return n.out(n('BsdfPrincipled',Base_Color=n.mix(f,c1,c2),Roughness=.34,Normal=n.bump(cr,.22,.010),i={'Coat Weight':.25,'Coat Roughness':.15}))
    M['verde']=papel('pverde',(.012,.115,.045),(.75,.60,.30),'estrellas');M['navy']=papel('pnavy',(.014,.026,.062),(.85,.42,.035),'puntos');M['crema']=papel('pcrema',(.72,.66,.54),(.50,.012,.014),'rayas');M['rojo']=papel('projo',(.42,.012,.014),(.8,.7,.5),'puntos')
    M['cinta_o']=pbr('cinta_o',(.86,.44,.05),.28,.35);M['cinta_r']=pbr('cinta_r',(.55,.012,.016),.30);M['cinta_b']=pbr('cinta_b',(.85,.82,.76),.32)
    M['oso']=hairmat('oso',(.36,.185,.075),.6,.25,.2);M['oso_n']=pbr('oso_n',(.20,.10,.04),.9);M['negro_b']=pbr('negro_b',(.01,.01,.01),.12)
    n=newmat('pelota');M['pelota']=n.out(n('BsdfPrincipled',Base_Color=n.attr('col'),Roughness=.32,i={'Coat Weight':.3}));n=newmat('baston');M['baston']=n.out(n('BsdfPrincipled',Base_Color=n.attr('col'),Roughness=.18,i={'Coat Weight':.6}))
    n=newmat('bolsa_s');uv=n('UVMap').outputs[0];t=n.img(S+'tex/bolsa.png',uv,ext='EXTEND').outputs[0];M['bolsa_s']=n.out(n('BsdfPrincipled',Base_Color=t,Roughness=.55,Normal=n.bump(n.noise(16,5,.6),.35,.008)))
    M['amar']=pbr('amar',(.78,.30,.02),.30,0,Coat_Weight=.5);M['goma']=pbr('goma',(.018,.018,.018),.7);M['rojo_t']=pbr('rojo_t',(.55,.02,.015),.25,0,Coat_Weight=.6)
    return M
def bolsa_tex():
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(700,1000),(238,235,226));L=Image.open('/home/user/Campa-aMKT-26-27/brand/logo/henderseeds-navy-fondo-blanco.png').convert('RGBA');w=560;L=L.resize((w,int(w*L.size[1]/L.size[0])),Image.LANCZOS);d=ImageDraw.Draw(im);d.rectangle([0,0,700,150],fill=(33,45,69));d.rectangle([0,150,700,172],fill=(248,177,51));d.rectangle([0,850,700,1000],fill=(33,45,69));d.rectangle([0,828,700,850],fill=(248,177,51));im.paste(L,(70,350),L);im.save(S+'tex/bolsa.png')
def ribbon_box(c,name,L,W,H,loc,rot,mat,rib,M,bow=True):
    v,f=box(L,W,H);o=mesh(name,v,f,mat,c=c);from_=np.eye(4)
    from mathutils import Euler
    X=Matrix.Translation(loc)@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4();o.matrix_world=X;mod(o,'SUBSURF',levels=0,render_levels=1);G=[];e=.0018;b=.012
    for ax in(0,1):
        a=[L,W][ax]/2+e;h=H/2+e;q=rrect(2*a,2*h,b,4);P=np.zeros((len(q),3));P[:,ax]=q[:,0];P[:,2]=q[:,1];up=np.zeros(3);up[1-ax]=1;G.append(sweep(P,rrect(.034,.0022,.0008,2),1,up=up,closed=True))
    if bow:
        for s in(1,-1):
            for tw,sc in((28,1.0),(-32,.92)):
                t=np.linspace(0,1,30);r=np.sin(np.pi*t);an=np.pi*(t*1.0);P=np.stack([s*(.004+.062*np.sin(np.pi*t)**.9*sc*(1)),(t-.5)*.030*np.cos(np.pi*t)*0,.004+.052*(t-t**2.6)*2.0*sc*.8],1);ct,st=math.cos(math.radians(tw)),math.sin(math.radians(tw));P=np.stack([P[:,0]*ct,P[:,0]*st,P[:,2]+H/2+e],1);G.append(sweep(P,rrect(.030,.0018,.0006,2),1,up=(-st*s,ct*s,0)))
            P=spline([(0,0,H/2+.006),(s*.035,s*.020,H/2+.012),(s*.075,s*.050,H/2+.004),(s*.105,s*.062,H/2+.010)],20);G.append(sweep(P,rrect(.026,.0016,.0006,2),1,up=(-.4,1*s,0)))
        G.append(sphere((0,0,H/2+.014),(.014,.017,.013),14,10))
    a_,b_=joinm(G);o=mesh(name+'_cinta',a_,b_,rib,c=c,sharp=60);o.matrix_world=X
def build(c,M):
    bolsa_tex();mats(M);rng=np.random.default_rng(4)
    # --- bolsa de arpillera
    nu,ns=220,150;a=np.linspace(0,2*np.pi,nu,endpoint=False);s=np.linspace(0,1,ns);cx,cy=-1.045,0.
    zz=.70+1.10*s;r=np.interp(s,[0,.05,.18,.45,.68,.84,.93,1],[.05,.24,.335,.395,.390,.335,.315,.345]);A,Sg=np.meshgrid(a,s,indexing='ij')
    P=np.stack([cx+np.cos(A)*r[None]*.98,cy+np.sin(A)*r[None]*1.30,np.broadcast_to(zz,A.shape)],-1);q=P.reshape(-1,3);d=nz(q,5.0,1)*.028+nz(q,11.,2)*.011;top=np.clip((Sg-.60)/.3,0,1).ravel();fold=(np.cos(A.ravel()*13+1.3*np.sin(3*A.ravel())+2*nz(q,3,5))*.018+np.cos(A.ravel()*29+2*nz(q,4,6))*.006)*top;low=np.clip((.5-Sg.ravel())/.4,0,1)*np.cos(A.ravel()*9+2*nz(q,3,7))*.012
    out=np.stack([np.cos(A).ravel(),np.sin(A).ravel()*1.1,0*A.ravel()],1);q=q+out*(d+fold+low)[:,None];q[:,2]+=nz(q,4,9)*.025*top
    P=q.reshape(nu,ns,3)
    # dobladillo hacia afuera
    ex=10;R0=P[:,-1];o_=out.reshape(nu,ns,3)[:,-1];rows=[R0+o_*(.034*math.sin(t*math.pi*.62))+np.array([0,0,1.])*(.022*math.sin(t*math.pi)-.075*max(0,t-.45)) for t in np.linspace(.1,1,ex)];P=np.concatenate([P,np.stack(rows,1)],1)
    uv=np.stack([np.broadcast_to(a[:,None]*.40,P.shape[:2]),np.r_[zz,zz[-1]+np.linspace(.01,.10,ex)][None]*np.ones((nu,1))],-1)
    P=np.concatenate([P,P[:1]]);uv=np.concatenate([uv,uv[:1]+[2*np.pi*.40,0]]);o=mesh('bolsa',P.reshape(-1,3),gridf(nu+1,ns+ex),M['arpillera'],uv=uv.reshape(-1,2),c=c);mod(o,'SOLIDIFY',thickness=.007)
    # hilos sueltos del borde
    e=P[:-1,-1];k=1500;i=rng.integers(0,nu,k);p0=e[i]+rng.normal(size=(k,3))*.004;hb=grow(p0,out.reshape(nu,ns,3)[i,-1]*.5+np.array([0,0,-.6])+rng.normal(size=(k,3))*.6,.022*(.4+rng.random(k)),5,lambda p,t,d:d+rng.normal(size=d.shape)*.25+np.array([0,0,-.3]));curves('hilos',hb,.0007,.0004,hairmat('hilo',(.44,.32,.18),.8,.2,.2),c)
    # relleno oscuro para que no se vea el fondo
    v,f=sphere((cx,0,1.50),(.30,.40,.24),24,14);mesh('relleno',v,f,pbr('relleno',(.02,.015,.01),.95),c=c)
    # --- regalos
    ribbon_box(c,'r1',.34,.30,.26,(-.985,-.185,1.885),(8,-12,24),M['verde'],M['cinta_o'],M)
    ribbon_box(c,'r2',.27,.27,.27,(-1.16,.17,1.86),(-14,10,-18),M['navy'],M['cinta_o'],M)
    ribbon_box(c,'r3',.22,.30,.17,(-1.17,-.17,1.90),(14,18,64),M['crema'],M['cinta_r'],M)
    ribbon_box(c,'r4',.18,.18,.16,(-.96,.315,1.80),(-20,-8,12),M['rojo'],M['cinta_b'],M)
    ribbon_box(c,'r5',.22,.17,.13,(-.08,.36,1.045),(0,0,18),M['navy'],M['cinta_o'],M)
    # bolsita de semilla con el logo
    w,h,t=.21,.31,.085;U,V=np.meshgrid(np.linspace(-1,1,26),np.linspace(-1,1,36),indexing='ij');G=[];UV=[]
    for sg in(1,-1):
        th=t/2*np.sqrt(np.clip(1-np.abs(U)**4,0,1))*(1-np.clip((np.abs(V)-.80)/.2,0,1)**1.5*.93);P=np.stack([sg*th+.004*np.sin(V*9+U*4)*sg*(1-np.abs(U)**6),sg*U*w/2,V*h/2],-1);G.append((P.reshape(-1,3),gridf(26,36)));UV.append(np.stack([(U+1)/2,(V+1)/2],-1).reshape(-1,2))
    v,f=joinm(G);o=mesh('bolsita',v,f,M['bolsa_s'],uv=np.concatenate(UV),c=c);from mathutils import Euler
    o.matrix_world=Matrix.Translation((-.83,-.075,1.93))@Euler((math.radians(-4),math.radians(-12),math.radians(-24))).to_matrix().to_4x4()
    # oso
    B=[((0,0,0),(.088,.092,.084)),((.062,0,-.018),(.044,.050,.038)),((-.01,.072,.070),(.022,.034,.034)),((-.01,-.072,.070),(.022,.034,.034)),((-.02,0,-.16),(.095,.105,.12)),((.055,.105,-.115),(.075,.036,.036)),((.055,-.105,-.115),(.075,.036,.036))];TX=np.array([-.86,.155,1.965]);ry=math.radians(-20);Rz=np.array([[math.cos(ry),-math.sin(ry),0],[math.sin(ry),math.cos(ry),0],[0,0,1]]);g=[];rt=[];nn=[]
    for (cc,rr) in B:
        g.append(sphere(cc,np.array(rr)*.93,24,16));k=int(11000*(rr[0]*rr[1]+rr[1]*rr[2])/.03);q=rng.normal(size=(k,3));q/=np.linalg.norm(q,axis=1,keepdims=True);rt.append(np.array(cc)+q*np.array(rr)*.92);n_=q/np.array(rr);nn.append(n_/np.linalg.norm(n_,axis=1,keepdims=True))
    v,f=joinm(g);mesh('oso_n',v@Rz.T+TX,f,M['oso_n'],c=c);rt,nn=np.concatenate(rt),np.concatenate(nn);h=grow(rt@Rz.T+TX,nn@Rz.T+rng.normal(size=nn.shape)*.5,.0125*(.6+.6*rng.random(len(rt))),4,lambda p,t,d:d+rng.normal(size=d.shape)*.18);h,_=clump(h,len(h)//14,.5,5,.0015,.02);curves('oso_p',h,.0006,.0003,M['oso'],c)
    e=[sphere(np.array(p)@Rz.T+TX,(r_,)*3,12,8) for p,r_ in(((.075,.034,.022),.0088),((.075,-.034,.022),.0088),((.106,0,-.006),.0125))];v,f=joinm(e);mesh('oso_o',v,f,M['negro_b'],c=c)
    # pelota
    ph=(1+5**.5)/2;I=np.array([(0,s1,s2*ph) for s1 in(1,-1) for s2 in(1,-1)]);I=np.concatenate([I,I[:,[1,2,0]],I[:,[2,0,1]]]);I/=np.linalg.norm(I[0]);v,f=sphere((0,0,0),(1,1,1),120,80);dd=v@I.T;m1=dd.max(1);an=np.degrees(np.arccos(np.clip(m1,-1,1)));k=dd.argmax(1)
    # pentagono: angulo modulado por el azimut alrededor del vertice
    cs=I[k];nb=np.argsort(-(I@I.T),1)[:,1];e1=I[nb[k]]-(I[nb[k]]*cs).sum(1,keepdims=True)*cs;e1/=np.linalg.norm(e1,axis=1,keepdims=True);e2=np.cross(cs,e1);az=np.arctan2((v*e2).sum(1),(v*e1).sum(1));az=(az+np.pi/5)%(2*np.pi/5)-np.pi/5;pent=an*np.cos(np.pi/5-np.abs(az))*1.0
    col=np.where((pent<17.2)[:,None],np.array([.012,.012,.014]),np.array([.80,.80,.78]));o=mesh('pelota',v*.108+np.array([-1.08,.36,1.84]),f,M['pelota'],attrs={'col':np.c_[col,np.ones(len(col))]},c=c)
    # bastones de caramelo
    G=[];CO=[]
    for loc,yaw,tl in(((-.845,-.285,1.815),200,-12),((-.875,-.335,1.80),232,-20)):
        t=np.linspace(0,1,120);H_=.24;P=np.array([(0,0,z) for z in np.linspace(0,H_,70)]+[(.038-.038*math.cos(b),0,H_+.038*math.sin(b)) for b in np.linspace(0,math.pi*1.12,50)]);v,f=tube(P,.0115,16);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];th=np.tile(np.arange(16)/16,120);sz=np.repeat(d,16);st=((sz/.045+th)%1)<.5;cc=np.where(st[:,None],np.array([.62,.012,.014]),np.array([.86,.84,.80]));cc=np.vstack([cc,cc[:1],cc[-1:]]);G.append((xf(v,loc,(tl,6,yaw)),f));CO.append(cc)
    v,f=joinm(G);cc=np.concatenate(CO);mesh('bastones',v,f,M['baston'],attrs={'col':np.c_[cc,np.ones(len(cc))]},c=c)
    # tractorcito
    T=[];TT=[];GG=[]
    T.append(xf(box(.13,.07,.06,.012)[0],(.055,0,.075),(0,0,0)));F_=box(.1,.1,.1)[1]
    parts=[(box(.13,.066,.058,.014)[0]+[.058,0,.078],'rojo_t'),(box(.075,.085,.012,.005)[0]+[-.055,0,.175],'rojo_t'),(box(.05,.075,.05,.012)[0]+[-.055,0,.075],'rojo_t')]
    for v_,m_ in parts:mesh('trac',xf(v_,(-1.30,.02,1.905),(4,-16,30)),F_,M[m_],c=c)
    W_=[];Y_=[]
    for x,r_,w_,y in((-.055,.062,.034,.062),(.095,.036,.024,.052)):
        for sd in(1,-1):
            W_.append(lathe([(r_*.55,-w_/2),(r_*.92,-w_/2),(r_,-w_*.3),(r_,w_*.3),(r_*.92,w_/2),(r_*.55,w_/2),(r_*.55,-w_/2)],28,(x,sd*y,r_),(0,1,0)));Y_.append(lathe([(0,-w_*.4),(r_*.56,-w_*.42),(r_*.56,w_*.42),(0,w_*.4)],20,(x,sd*y,r_),(0,1,0)))
    v,f=joinm(W_);mesh('trac_g',xf(v,(-1.30,.02,1.905),(4,-16,30)),f,M['goma'],c=c,sharp=40);v,f=joinm(Y_);mesh('trac_y',xf(v,(-1.30,.02,1.905),(4,-16,30)),f,M['amar'],c=c,sharp=40)
    v,f=joinm([tube(np.array([(x,y,.09),(x,y,.172)]),.0035,8) for x in(-.085,-.022) for y in(.036,-.036)]+[tube(np.array([(.085,.018,.10),(.085,.018,.155)]),.0045,8)]);mesh('trac_p',xf(v,(-1.30,.02,1.905),(4,-16,30)),f,M['goma'],c=c)
if __name__=='__main__':
    import sleigh
    reset();c=coll('trineo');M=sleigh.mats();sleigh.build(c,M);build(c,M);bpy.ops.wm.save_as_mainfile(filepath=S+'sleigh.blend')
