import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
from common import *
from scipy.interpolate import splprep,splev
TOP=[(-1.62,1.60),(-1.54,1.69),(-1.40,1.70),(-1.20,1.59),(-.95,1.40),(-.65,1.21),(-.35,1.07),(0,.95),(.35,.875),(.65,.87),(.92,.96),(1.14,1.14),(1.32,1.38),(1.46,1.60),(1.62,1.72)]
BOT=[(-1.62,1.60),(-1.61,1.42),(-1.54,1.18),(-1.42,.94),(-1.24,.72),(-.98,.56),(-.62,.475),(0,.44),(.5,.45),(.84,.53),(1.09,.70),(1.27,.95),(1.41,1.25),(1.51,1.51),(1.62,1.72)]
X0,X1,Z0,Z1=-1.8,1.8,.3,1.9
def wt(x):return .685*(1-.105*((x+.3)/1.4)**2)
def mats():
    M={}
    def laca(name,orn=True,hull=False):
        n=newmat(name);tc=n.obj();s=n('SeparateXYZ',Vector=tc)
        if hull:
            uv=n('UVMap');uv.uv_map='UVMap';v=uv.outputs[0];pre='orn2'
        else:
            cx=n('CombineXYZ',X=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[0],X0),X1-X0),Y=n.math('DIVIDE',n.math('SUBTRACT',s.outputs[2],Z0),Z1-Z0));v=cx.outputs[0];pre='orn'
        m=n.img(S+f'tex/{pre}_m.png',v,True).outputs[0];h=n.img(S+f'tex/{pre}_h.png',v,True).outputs[0];ca=n.img(S+f'tex/{pre}_c.png',v,True).outputs[0]
        nz=n.noise(3.2,6,.6);fine=n.noise(70,3,.6)
        red=n.mix(nz,(.235,.0045,.008),(.33,.010,.012));red=n.mix(n.math('MULTIPLY',ca,.80),red,(.030,.003,.003))
        gold=n.mix(n.ramp(fine,[(.35,0),(.7,1)]),(1.0,.66,.24),(.92,.55,.17));gold=n.mix(n.math('MULTIPLY',ca,.55),gold,(.25,.12,.03))
        col=n.mix(m,red,gold);sc=n('TexNoise');sc.inputs['Scale'].default_value=9;sc.inputs['Detail'].default_value=8;n.set(sc,'Vector',tc)
        rr=n.math('ADD',.13,n.math('MULTIPLY',sc.outputs[0],.16));rg=n.math('ADD',.20,n.math('MULTIPLY',fine,.22));ro=n('Mix');ro.data_type='FLOAT';n.set(ro,0,m);n.set(ro,2,rr);n.set(ro,3,rg)
        bp=n.bump(h,1.0,.011);op=n.noise(38,2,.5);bp2=n.bump(op,.035,.004)
        b=n('BsdfPrincipled',Base_Color=col,Metallic=m,Roughness=ro.outputs[0],Normal=bp);n.set(b,'Coat Weight',n.math('SUBTRACT',1.0,n.math('MULTIPLY',m,.75)));n.set(b,'Coat Roughness',.035);n.set(b,'Coat Normal',n.bump(h,.55,.011,bp2));return n.out(b)
    M['laca']=laca('laca');M['laca2']=laca('laca2',hull=True)
    n=newmat('oro');f=n.noise(26,5,.62);g=n.noise(4,3,.5);c=n.mix(n.ramp(f,[(.30,0),(.72,1)]),(1.0,.67,.25),(.88,.50,.15));c=n.mix(n.ramp(g,[(.55,0),(.85,.45)]),c,(.42,.22,.07))
    M['oro']=n.out(n('BsdfPrincipled',Base_Color=c,Metallic=1,Roughness=n.math('ADD',.17,n.math('MULTIPLY',f,.22)),Normal=n.bump(n.noise(90,3,.6),.10,.002)))
    M['acero']=pbr('acero',(.42,.42,.43),.28,1)
    n=newmat('cuero');v=n('TexVoronoi');v.inputs['Scale'].default_value=210;n.set(v,'Vector',n.obj());f=n.noise(7,4)
    M['cuero']=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(.060,.020,.010),(.115,.042,.020)),Roughness=n.math('ADD',.30,n.math('MULTIPLY',f,.22)),Normal=n.bump(v.outputs[0],.16,.002),i={'Coat Weight':.15,'Coat Roughness':.25}))
    n=newmat('forro');M['forro']=n.out(n('BsdfPrincipled',Base_Color=(.055,.006,.008),Roughness=.75,i={'Sheen Weight':.5,'Sheen Roughness':.4,'Sheen Tint':(.6,.2,.2,1)}))
    n=newmat('madera');s=n('Mapping',Vector=n.obj(),i={'Scale':(1.2,14,14)});w=n.noise(3.0,6,.6,v=s.outputs[0],dist=.6)
    M['madera']=n.out(n('BsdfPrincipled',Base_Color=n.ramp(w,[(.25,(.045,.018,.008)),(.55,(.13,.055,.022)),(.8,(.20,.095,.040))]),Roughness=.42,Normal=n.bump(w,.25,.004),i={'Coat Weight':.35,'Coat Roughness':.2}))
    # arpillera
    n=newmat('arpillera');uv=n('UVMap').outputs[0];s=n('SeparateXYZ',Vector=uv);k=2*math.pi*260
    a=n.math('SINE',n.math('MULTIPLY',s.outputs[0],k));b=n.math('SINE',n.math('MULTIPLY',s.outputs[1],k));w=n.math('ADD',n.math('MULTIPLY',a,b),n.math('MULTIPLY',n.math('ADD',a,b),.35));f=n.noise(11,5,.6);t=n.noise(190,2,.5)
    c=n.mix(f,(.30,.205,.105),(.46,.33,.185));c=n.mix(n.ramp(w,[(.0,.55),(.6,0)]),c,(.10,.060,.028))
    M['arpillera']=n.out(n('BsdfPrincipled',Base_Color=c,Roughness=.95,Normal=n.bump(n.math('ADD',w,n.math('MULTIPLY',t,1.6)),.55,.0022),i={'Sheen Weight':.25}))
    n=newmat('vidrio');M['vidrio']=n.out(n('MixShader',n('LayerWeight',i={'Blend':.35}).outputs[1],n('BsdfTransparent').outputs[0],n('BsdfGlossy',Roughness=.04).outputs[0]) if False else n('BsdfPrincipled',Base_Color=(1,.9,.75),Roughness=.05,i={'Alpha':.18}))
    M['llama']=emit('llama',(1.0,.50,.16),60);M['farol']=emit('farol',(1.0,.46,.14),5.5)
    return M
def tuft(u,v,sp,dep):
    """capitone: rombos. u,v en metros -> altura, fuera de los pliegues"""
    a=(u+v)/sp;b=(u-v)/sp;fa=np.abs(np.sin(np.pi*a/1));fb=np.abs(np.sin(np.pi*b/1));h=(fa*fb)**.42
    # botones: donde se cruzan los pliegues
    ia,ib=np.round(a),np.round(b);du=(ia+ib)/2*sp-u;dv=(ia-ib)/2*sp-v;r=np.hypot(du,dv);return dep*h-dep*.55*np.exp(-(r/(sp*.10))**2),r
def cushion(cx,L,Wd,H,sp,dep,name,mat,c,M,T,nx=130,ny=230,rad=.045):
    """almohadon capitone local: x largo, y ancho, z arriba; T: 4x4"""
    x=np.linspace(-L/2,L/2,nx);y=np.linspace(-Wd/2,Wd/2,ny);X,Y=np.meshgrid(x,y,indexing='ij')
    ex=np.clip((L/2-np.abs(X))/rad,0,1);ey=np.clip((Wd/2-np.abs(Y))/rad,0,1);ed=np.sqrt(np.clip(1-(1-ex)**2,0,1))*np.sqrt(np.clip(1-(1-ey)**2,0,1))
    h,r=tuft(X,Y,sp,dep);Z=H+(h)*ed**.5-(1-ed)*rad;crown=.018*(1-(2*X/L)**2)*(1-(2*Y/Wd)**2);Z=Z+crown
    top=np.stack([X,Y,Z],-1).reshape(-1,3);f=gridf(nx,ny)
    # faldon
    P=np.concatenate([np.arange(0,ny),np.arange(1,nx)*ny+ny-1,(nx-1)*ny+np.arange(ny-2,-1,-1),np.arange(nx-2,0,-1)*ny]);e=top[P];s=[]
    k=len(P);rows=[e];
    for z in np.linspace(0,1,8)[1:]:
        q=e.copy();q[:,2]=e[:,2]*(1-z);b=.012*math.sin(math.pi*z);q[:,0]*=1+b/(L/2);q[:,1]*=1+b/(Wd/2);rows.append(q)
    sv=np.concatenate(rows);sf=gridf(8,k,False,True)[:,::-1]
    v,f=joinm([(top,f),(sv,sf)]);T=np.array(T);v=v@T[:3,:3].T+T[:3,3];o=mesh(name,v,f,mat,c=c);fix(o,1e-4)
    # botones
    B=[]
    n=int(max(L,Wd)/sp)+2
    for i in range(-2*n,2*n):
        for j in range(-2*n,2*n):
            u,w=(i+j)/2*sp,(i-j)/2*sp
            if abs(u)<L/2-rad and abs(w)<Wd/2-rad:
                hh=H-dep*.45+.018*(1-(2*u/L)**2)*(1-(2*w/Wd)**2);B.append(sphere((u,w,hh+.004),(.0085,.0085,.005),12,8))
    v,f=joinm(B);v=v@T[:3,:3].T+T[:3,3];mesh(name+'_bot',v,f,M['oro'],c=c)
    return o
def sscroll(p,q,turn=2.2,pw=1.6,n=220):
    """S de herreria con espirales en las dos puntas entre p y q"""
    u=np.linspace(-1,1,n);k=np.sign(u)*np.abs(u)**(pw*2.2)*1.0;th=np.cumsum(k);th*=turn*2*np.pi/(th.max()-th.min())*1.0;P=np.cumsum(np.stack([np.cos(th),np.sin(th)],1),0);a,b=P[0],P[-1];d=b-a;D=np.array(q)-np.array(p);s=np.linalg.norm(D)/np.linalg.norm(d);an=math.atan2(D[1],D[0])-math.atan2(d[1],d[0]);R=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]]);return (P-a)@R.T*s+np.array(p),np.abs(u)
def build(c,M):
    nt=260;t=np.linspace(0,1,nt)
    def sp(p):
        p=np.array(p,float);k,_=splprep(p.T,s=0,k=3);return np.array(splev(t,k)).T
    top,bot=sp(TOP),sp(BOT);nu=36;u=np.linspace(0,1,nu);hd=np.linalg.norm(top-bot,axis=1);yt=wt(top[:,0]);yb=wt(bot[:,0])-.165*np.clip(hd/.55,0,1)**.8
    P=bot[:,None]*(1-u[None,:,None])+top[:,None]*u[None,:,None];Y=yb[:,None]+(yt-yb)[:,None]*(1-(1-u[None])**2.1);side=np.stack([P[...,0],Y,P[...,1]],-1)
    sv=side.reshape(-1,3);sf=gridf(nt,nu)
    ny=40;w=np.linspace(-1,1,ny);T=np.gradient(bot,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);No=np.stack([T[:,1],-T[:,0]],1);bul=.030*(1-w**2)*np.clip(hd/.3,0,1)[:,None]
    hv=np.stack([bot[:,0:1]+No[:,0:1]*bul,yb[:,None]*w[None],bot[:,1:2]+No[:,1:2]*bul],-1);sarc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(bot,axis=0),axis=1))]
    huv=np.stack([hv[...,1]/1.4+.5,np.where(sarc[:,None]<sarc[-1]*.5,sarc[:,None],sarc[-1]-sarc[:,None])*np.ones((1,ny))/1.4],-1)
    v,f=joinm([(sv,sf[:,::-1]),(sv*[1,-1,1],sf),(hv.reshape(-1,3),gridf(nt,ny))]);uv=np.concatenate([np.zeros((2*len(sv),2)),huv.reshape(-1,2)]);fm=np.r_[np.zeros(2*len(sf)),np.ones(len(f)-2*len(sf))].astype(int)
    o=mesh('caja',v,f,[M['laca'],M['laca2'],M['forro']],uv=uv,fmat=fm,c=c);fix(o,1e-4)
    m=mod(o,'SOLIDIFY',thickness=.026,offset=-1,use_even_offset=False);m.material_offset=2;m.material_offset_rim=0
    G=[]
    prof=np.array([(math.cos(a)*(.024+.004*math.cos(3*a)),math.sin(a)*(.021+.003*math.cos(3*a))) for a in np.linspace(0,2*np.pi,24,endpoint=False)])
    for s in(1,-1):
        G.append(sweep(np.stack([top[:,0],s*(yt-.012),top[:,1]],1),prof,up=(0,s*.3,1)))
        e=np.stack([bot[:,0],s*(yb+.002),bot[:,1]],1);G.append(tube(e+np.stack([No[:,0]*.002,0*t,No[:,1]*.002],1),.0105,10))
        # cordon de perlas bajo la moldura
        q=P[:,int(nu*.93)];yy=Y[:,int(nu*.93)];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        for a in np.arange(.10,d[-1]-.10,.026):
            i=np.interp(a,d,np.arange(nt));k=int(i)
            if hd[k]>.10:G.append(sphere((q[k,0],s*(yy[k]+.001),q[k,1]),.0072,8,6))
    # rollos de respaldo y frente con rosetas
    for (x,z),r,wd in((TOP[0],.052,float(wt(-1.62))),(TOP[-1],.040,float(wt(1.62)))):
        dx=-.012 if x<0 else .010
        G.append(lathe([(0,-wd-.018),(r*.35,-wd-.018),(r*.5,-wd-.026),(r*.9,-wd-.020),(r*1.18,-wd-.006),(r*1.18,-wd+.020),(r*.98,-wd+.03),(r*.98,wd-.03),(r*1.18,wd-.020),(r*1.18,wd+.006),(r*.9,wd+.020),(r*.5,wd+.026),(r*.35,wd+.018),(0,wd+.018)],36,(x+dx,0,z),(0,1,0)))
        for s in(1,-1):
            for i in range(8):
                a=i/8*2*math.pi;G.append(sphere((x+dx+math.cos(a)*r*.68,s*(wd+.022),z+math.sin(a)*r*.68),(r*.21,.010,r*.21),10,8))
            G.append(sphere((x+dx,s*(wd+.022),z),(r*.30,.016,r*.30),14,10))
    # patines
    R=spline([(-1.86,.235),(-1.84,.15),(-1.74,.080),(-1.55,.050),(-1.2,.042),(-.4,.04),(.5,.04),(1.05,.048),(1.42,.090),(1.76,.215),(2.02,.44),(2.13,.73),(2.06,.99),(1.88,1.10),(1.70,1.055),(1.625,.91),(1.68,.785),(1.80,.765),(1.865,.85),(1.82,.925),(1.755,.905)],300)
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R,axis=0),axis=1))]/1;d/=d[-1];sc=np.interp(d,[0,.03,.70,.82,1],[.6,1,1,.9,.42])
    st=[]
    for s in(1,-1):
        Q=np.stack([R[:,0],np.full(len(R),s*.565),R[:,1]],1);G.append(sweep(Q,rrect(.062,.036,.010,5),sc,up=np.stack([0*d,0*d+1e-6,0*d+1],1)+0*Q if False else None))
        G.append(sphere((R[-1,0],s*.565,R[-1,1]),(.026,.030,.026),18,12));G.append(sphere((R[0,0],s*.565,R[0,1]+.008),(.026,.030,.026),18,12))
        k=(d>.02)&(d<.60);T2=np.gradient(R,axis=0);T2/=np.linalg.norm(T2,axis=1,keepdims=True);st.append(sweep((Q+np.stack([T2[:,1]*.034,0*d,-T2[:,0]*.034],1))[k],rrect(.012,.050,.004,3)))
        # tornapuntas del frente
        B,uu=sscroll((1.93,.36),(1.20,.80),2.6,1.2);G.append(sweep(np.stack([B[:,0],np.full(len(B),s*.52),B[:,1]],1),rrect(.030,.022,.007,4),.45+.75*(1-uu)))
        for x in(-1.12,-.30,.52):
            a=np.array((x,s*.565,.07));b=np.array((x,s*.40,.425));L=np.linalg.norm(b-a);pr=[(0,0),(.030,0),(.032,.015),(.022,.030),(.017,.05),(.024,.075),(.033,.11),(.036,.145),(.029,.185),(.017,.215),(.015,.235),(.026,.250),(.026,.262),(.015,.275),(.017,.30),(.026,.325),(.034,.345),(.034,L-.005),(0,L)];G.append(lathe(pr,24,a,(b-a)/L))
            for q in(-1,1):
                if (x,q) in((-1.12,-1),(.52,1)):continue
                B,uu=sscroll((x+q*.055,.105),(x+q*.36,.395),2.5,1.2);G.append(sweep(np.stack([B[:,0],np.full(len(B),s*.50),B[:,1]],1),rrect(.024,.018,.005,4),.45+.75*(1-uu)))
    for x in(-1.12,-.30,.52):
        G.append(sweep(np.array([(x,-.47,.432),(x,-.2,.436),(x,.2,.436),(x,.47,.432)]),rrect(.045,.075,.012,4)))
    G.append(tube(np.array([(2.125,-.565,.72),(2.14,-.2,.72),(2.14,.2,.72),(2.125,.565,.72)]),.018,14));G.append(sphere((2.14,0,.72),(.045,.045,.045),20,14))
    v,f=joinm(G);o=mesh('herrajes',v,f,M['oro'],c=c);v,f=joinm(st);mesh('zapatas',v,f,M['acero'],c=c,sharp=40)
    # asiento
    I=np.eye(4);T=I.copy();T[:3,3]=(-.13,0,.82);cushion(0,.58,1.06,.155,.135,.030,'asiento',M['cuero'],c,M,T)
    a=math.radians(-101);T=I.copy();T[:3,:3]=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);T[:3,3]=(-.545,0,1.20);
    T[:3,:3]=np.array([[-.17,0,.985],[0,1,0],[.985,0,.17]]).T.T;T[:3,0]=(-.17,0,.985);T[:3,1]=(0,-1,0);T[:3,2]=(.985,0,.17);cushion(0,.62,1.12,.115,.135,.034,'respaldo',M['cuero'],c,M,T)
    b=[]
    v,f=sweep(np.array([(-.13,-.52,.65),(-.13,0,.65),(-.13,.52,.65)]),rrect(.54,.36,.02,4)[:,::-1]);mesh('cajon',v,f,M['madera'],c=c,sharp=35)
    q=spline([(-.60,-.60,1.50),(-.625,-.42,1.575),(-.64,0,1.60),(-.625,.42,1.575),(-.60,.60,1.50)],60);v,f=sweep(q,rrect(.055,.075,.02,5),up=(0,0,1));mesh('copete',v,f,M['oro'],c=c)
    v,f=sweep(np.array([(-.605,-.575,1.20),(-.605,.575,1.20)]),rrect(.66,.028,.008,3));mesh('tabla',v,f,M['madera'],c=c,sharp=35)
    # faroles
    for s in(1,-1):
        x,z=.50,1.10;y=s*(float(wt(x))+.105);H=[]
        H.append(tube(spline([(x,s*(float(wt(x))-.02),.88),(x,s*(float(wt(x))+.045),.895),(x,s*(float(wt(x))+.10),.935),(x,y,.985)],24),.009,10))
        H.append(lathe([(0,-.135),(.012,-.135),(.018,-.120),(.012,-.108),(.030,-.100),(.052,-.092),(.056,-.082),(.046,-.076),(0,-.076)],28,(x,y,z)))
        H.append(lathe([(0,.090),(.052,.090),(.064,.096),(.064,.104),(.050,.112),(.040,.128),(.030,.136),(.030,.150),(.040,.156),(.034,.166),(.016,.180),(.008,.188),(.013,.198),(.008,.210),(0,.214)],28,(x,y,z)))
        for i in range(6):
            a=(i+.5)/6*2*math.pi;H.append(tube(np.array([(x+math.cos(a)*.047,y+math.sin(a)*.047,z-.08),(x+math.cos(a)*.055,y+math.sin(a)*.055,z+.092)]),.0042,8))
        v,f=joinm(H);mesh(f'farol{s}',v,f,M['oro'],c=c)
        v,f=lathe([(.043,-.078),(.051,.092)],6,(x,y,z));mesh(f'vidrio{s}',v,f,M['vidrio'],c=c,smooth=False)
        v,f=lathe([(0,-.05),(.010,-.045),(.0145,-.025),(.011,.0),(.005,.024),(0,.040)],14,(x,y,z));mesh(f'llama{s}',v,f,M['llama'],c=c)
    return dict(top=top,bot=bot,yt=yt)
if __name__=='__main__':
    reset();c=coll('trineo');M=mats();build(c,M)
    bpy.ops.wm.save_as_mainfile(filepath=S+'sleigh.blend')
