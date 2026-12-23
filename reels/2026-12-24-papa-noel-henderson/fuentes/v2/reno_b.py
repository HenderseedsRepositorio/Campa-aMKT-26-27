from hair import *
def matsR():
    M={}
    n=newmat('piel_r');M['base']=n.out(n('BsdfPrincipled',Base_Color=n.mix(.35,n.attr('col'),(.02,.014,.010)),Roughness=.8))
    M['fur']=hairmat('pelaje',None,.48,.26,.22,attr='cp')
    n=newmat('asta');f=n.noise(30,5,.65);s=n('Mapping',Vector=n.obj(),i={'Scale':(9,9,9)});g=n.noise(9,5,.7,v=s.outputs[0],dist=1.2);z=n('SeparateXYZ',Vector=n.obj()).outputs[2]
    M['asta']=n.out(n('BsdfPrincipled',Base_Color=n.mix(n.ramp(f,[(.3,0),(.75,1)]),(.095,.055,.030),(.33,.225,.135)),Roughness=.52,Normal=n.bump(g,.55,.006)))
    M['pez']=pbr('pezuna',(.022,.018,.015),.38);M['ojo_r']=pbr('ojo_r',(.012,.007,.005),.04,0,Coat_Weight=1.0,Coat_Roughness=.02);M['nariz']=pbr('nariz',(.030,.022,.020),.34);M['roja']=None
    n=newmat('roja');M['roja']=n.out(n('BsdfPrincipled',Base_Color=(.8,.02,.01),Roughness=.25,i={'Emission Color':(1,.035,.012,1),'Emission Strength':7.0}));n.m.cycles.emission_sampling='NONE'
    n=newmat('correa');v=n('TexVoronoi');v.inputs['Scale'].default_value=260;n.set(v,'Vector',n.obj());f=n.noise(12,4);M['correa']=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(.30,.010,.010),(.42,.022,.018)),Roughness=n.math('ADD',.32,n.math('MULTIPLY',f,.2)),Normal=n.bump(v.outputs[0],.16,.002),i={'Coat Weight':.2,'Coat Roughness':.2}))
    n=newmat('oro_r');f=n.noise(40,4,.6);M['oro']=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(1,.68,.26),(.86,.52,.17)),Metallic=1,Roughness=n.math('ADD',.13,n.math('MULTIPLY',f,.2))))
    return M
def build(phases=range(20),N=95000,hair=True,M=None,seed=1,src='reno.npz',dst='reno_info.npz'):
    M=M or matsR();Z=np.load(S+src);v,f,W=Z['v'],Z['f'],Z['W'].astype(float);nm=list(Z['N']);MR,MT=Z['MR'],Z['MT'];col,ln,n,man=Z['col'],Z['len'],Z['n'],Z['man'];ih=nm.index('cabeza');rng=np.random.default_rng(seed)
    leg=W[:,[i for i,q in enumerate(nm) if q[:3] in('br2','br3','br4','pt3','pt4')]].sum(1);hd=W[:,ih];neck=W[:,nm.index('cuello')]
    F4=np.c_[f,f[:,2]];wt=1+1.6*leg+2.2*hd+.9*man
    T=np.concatenate([f]);a=v[T];nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);A=np.linalg.norm(nn,axis=1)*wt[T].mean(1);A/=A.sum();i=rng.choice(len(T),N,p=A);r=rng.random((N,2));s=np.sqrt(r[:,0]);b=np.stack([1-s,s*(1-r[:,1]),s*r[:,1]],1);g=lambda q:(q[T[i]]*b.reshape(N,3,*([1]*(q.ndim-1)))).sum(1)
    p,no,L,c,w,mn,lg,h_=g(v),g(n),g(ln),g(col),g(W),g(man),g(leg),g(hd);no/=np.linalg.norm(no,axis=1,keepdims=True)
    # correas: sacan el pelo de abajo
    keep=np.ones(N,bool)
    from scipy.spatial import cKDTree
    for k,d in(('collar',.024),('cincha',.024),('hocico',.011),('nuca',.011)):
        q,_=cKDTree(Z['st_'+k]).query(p);keep&=q>d
    keep&=~((np.linalg.norm((p-np.array([1.080,0,1.342]))*[1,0,1],axis=1)<.017)&(np.abs(p[:,1])>.03))&~((p[:,0]>1.296)&(np.abs(p[:,2]-1.20)<.022))
    p,no,L,c,w,mn,lg,h_=(q[keep] for q in(p,no,L,c,w,mn,lg,h_));N=len(p);L=L*(.65+.6*rng.random(N))
    # sentido del pelo: hacia atras y abajo; en patas hacia abajo; cara hacia atras
    fl=np.tile([-1.,0,-.30],(N,1));fl=fl*(1-lg)[:,None]+np.array([-.10,0,-1.])*lg[:,None];fl=fl*(1-mn)[:,None]+np.array([-.28,0,-1.0])*mn[:,None];fl=fl*(1-h_)[:,None]+np.array([-.9,0,.45])*h_[:,None];fl-=(fl*no).sum(1,keepdims=True)*no;fl/=np.linalg.norm(fl,axis=1,keepdims=True)+1e-6
    lay=(.62*(1-mn)+.35*mn)[:,None];d0=no*(1-lay)+fl*lay+rng.normal(size=no.shape)*.13
    def fld(P,t,d):return d*.75+(fl*(.35+.5*t)+no*.22*(1-t)+np.array([0,0,-1.])*((.10+.75*mn)*t)[:,None])*.6
    K=6;P=grow(p,d0,L,K,fld);P,_=clump(P,N//26,.50,3,.0022,.05);P=frizz(P,.0028,45)
    cp=c*(1+rng.normal(size=(N,1))*.16)*(1+noise3(p,5,8)[:,:1]*.14);cp=np.clip(cp,0,1);rad=np.where(lg>.5,.00062,np.where(h_>.5,.0005,.0008))[:,None]*np.linspace(1,.25,K)[None]
    loc=P-p[:,None];straps={k:(Z['st_'+k],Z['stW_'+k].astype(float),Z['stn_'+k]) for k in('collar','cincha','hocico','nuca')}
    info={}
    for ph in phases:
        R,Tt=MR[ph],MT[ph];C=coll(f'R{ph:02d}',False);q=lambda x,w_:np.einsum('nb,bij,nj->ni',w_,R,x)+w_@Tt;H=lambda x:np.asarray(x)@R[ih].T+Tt[ih]
        mesh(f'cuerpo{ph}',q(v,W),f,M['base'],attrs={'col':np.c_[col,np.ones(len(col))]},c=C)
        if hair:
            Rr=np.einsum('nb,bij->nij',w,R);Pp=np.einsum('nij,nkj->nki',Rr,loc)+q(p,w)[:,None];curves(f'pelo{ph}',Pp,mat=M['fur'],c=C,attrs={'cp':cp},rad=rad)
        mesh(f'pez{ph}',q(Z['hoof_v'],Z['hoof_W'].astype(float)),Z['hoof_f'],M['pez'],c=C)
        a=mesh(f'astas{ph}',Z['ant_v'],Z['ant_f'],M['asta'],c=C);X=np.eye(4);X[:3,:3]=R[ih];X[:3,3]=Tt[ih];a.matrix_world=Matrix(X.tolist())
        E=joinm([sphere((1.076,y*.0625,1.342),(.0175,.0150,.0165),18,12) for y in(1,-1)]);mesh(f'ojos{ph}',H(E[0]),E[1],M['ojo_r'],c=C)
        a_,b_=sphere((1.306,0,1.200),(.020,.030,.021),18,12);mesh(f'nariz{ph}',H(a_),b_,M['nariz'],c=C)
        # orejas
        O=[]
        for y in(1,-1):
            u=np.linspace(0,1,16);t=np.linspace(-1,1,11);ax=np.array([-.62,y*.74,.26]);ax/=np.linalg.norm(ax);sd=np.array([.45,y*.10,-.88]);sd-=sd@ax*ax;sd/=np.linalg.norm(sd);up=np.cross(ax,sd);wd=.034*np.sin(np.pi*np.clip(u*.90+.10,0,1))**.75;V=np.array([.942,y*.062,1.385])+u[:,None,None]*ax*.125+(t[None]*wd[:,None])[...,None]*sd+((t[None]**2)*wd[:,None]*.62)[...,None]*up*1.0;O.append((V.reshape(-1,3),gridf(16,11)))
        a_,b_=joinm(O);o=mesh(f'orejas{ph}',H(a_),b_,M['base'],attrs={'col':np.tile([.20,.145,.10,1],(len(a_),1))},c=C);mod(o,'SOLIDIFY',thickness=.004)
        # arneses
        G=[];Au=[]
        for k,(sp_,sw,nr) in straps.items():
            q0=q(sp_,sw);ce=q0.mean(0);T_=np.roll(q0,-1,0)-np.roll(q0,1,0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);nr_=np.cross(q0[18]-q0[0],q0[36]-q0[0]);nr_/=np.linalg.norm(nr_);out=np.cross(T_,nr_);out*=np.sign(((q0-ce)*out).sum());of=.016 if k in('collar','cincha') else .006;pp=q0+out*of;wd=.046 if k in('collar','cincha') else .017
            G.append(sweep(pp,rrect(wd,.008 if wd>.02 else .004,.002,2),1,up=nr_,closed=True))
            if k in('collar','cincha'):
                m=13 if k=='collar' else 7;ang_=np.linspace(.18,.82,m) if k=='collar' else np.linspace(.26,.74,m)
                lo=int(np.argmin(pp[:,2]));
                for j in np.linspace(-22 if k=='collar' else -13,22 if k=='collar' else 13,m):
                    i_=int(round(lo+j))%72;b0=pp[i_]+out[i_]*.020+np.array([0,0,-.012]);Au.append(sphere(b0,(.0185,)*3,14,10));Au.append(sphere(b0-np.array([0,0,.0185]),(.004,.012,.005),8,6))
                for i_ in range(0,72,3):Au.append(sphere(pp[i_]+out[i_]*.005,(.0052,)*3,6,5))
            info[(ph,k)]=pp
        # lomo: une collar y cincha, y tiros laterales
        cA,cB=info[(ph,'collar')],info[(ph,'cincha')];tA,tB=cA[np.argmax(cA[:,2])],cB[np.argmax(cB[:,2])];G.append(sweep(spline(np.array([tA,(tA+tB)/2+[0,0,-.004],tB]),20),rrect(.034,.007,.002,2),1,up=(0,1,0)))
        for s in(1,-1):
            a1=cA[np.argmin(np.abs(cA[:,2]-(cA[:,2].min()*.45+cA[:,2].max()*.55))+(cA[:,1]*s<0)*9)];b1=cB[np.argmin(np.abs(cB[:,2]-(cB[:,2].min()*.45+cB[:,2].max()*.55))+(cB[:,1]*s<0)*9)];G.append(sweep(spline(np.array([a1,(a1+b1)/2+[0,s*.022,0],b1]),20),rrect(.034,.007,.002,2),1,up=(0,0,1)));Au.append(sphere(b1+[0,s*.008,0],(.020,.007,.020),14,8));info[(ph,'tiro',s)]=b1
            h1,h2=info[(ph,'hocico')],info[(ph,'nuca')];p1=h1[np.argmax(h1[:,1]*s)];p2=h2[np.argmin(np.abs(h2[:,2]-h2[:,2].mean())+(h2[:,1]*s<0)*9)];G.append(sweep(spline(np.array([p1,(p1+p2)/2+[0,s*.012,0],p2]),16),rrect(.015,.004,.001,2),1,up=(0,0,1)));Au.append(sphere(p1+[0,s*.004,0],(.012,.004,.012),12,6));info[(ph,'riend',s)]=p1
        a_,b_=joinm(G);mesh(f'correas{ph}',a_,b_,M['correa'],c=C,sharp=40);a_,b_=joinm(Au);mesh(f'campanas{ph}',a_,b_,M['oro'],c=C)
    np.savez(S+dst,**{'_'.join(map(str,k)):v_ for k,v_ in info.items() if k[1] in('tiro','riend')});return M
if __name__=='__main__':
    reset();ph=[int(q) for q in sys.argv[1].split(',')] if len(sys.argv)>1 else range(20);build(ph,int(sys.argv[2]) if len(sys.argv)>2 else 95000,**(dict(src='reno_st.npz',dst='reno_info_st.npz') if min(ph)>=20 else {}))
    for c in bpy.data.collections:c.use_fake_user=True
    bpy.ops.wm.save_as_mainfile(filepath=S+(sys.argv[3] if len(sys.argv)>3 else 'renos.blend'))
