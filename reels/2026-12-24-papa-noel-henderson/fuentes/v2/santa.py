from cloth import *
from hair import *
def Emp(name,loc,c,par=None):
    o=bpy.data.objects.new(name,None);c.objects.link(o);o.location=loc;o.empty_display_size=.05
    if par:o.parent=par
    return o
def par(o,p):
    o.parent=p;o.matrix_parent_inverse=Matrix.Translation(-Vector(p.location));return o
def gs(p,c,r):
    d=(p-np.array(c))/np.array(r);return np.exp(-(d**2).sum(1))
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mats():
    M={}
    n=newmat('piel');t=n.img(H.PK+'skins/old_caucasian_male/textures/old_lightskinned_male_diffuse.png',n('UVMap').outputs[0],ext='EXTEND').outputs[0]
    ro=n.attr('rosa','Fac');c=n.mix(.45,t,(.72,.42,.31));c=n.mix(n.math('MULTIPLY',ro,.62),c,(.78,.17,.115));sp=n.noise(230,3,.6);c=n.mix(n.ramp(sp,[(.45,0),(.75,.22)]),c,(.52,.20,.13))
    g=n('RGBToBW',Color=t).outputs[0];po=n('TexVoronoi');po.inputs['Scale'].default_value=620;n.set(po,'Vector',n.obj())
    bp=n.bump(po.outputs[0],.14,.0010,n.bump(g,.38,.006))
    M['piel']=n.out(n('BsdfPrincipled',Base_Color=c,Roughness=n.math('ADD',.36,n.math('MULTIPLY',sp,.16)),Normal=bp,i={'Subsurface Weight':.28,'Subsurface Radius':(1,.32,.16),'Subsurface Scale':.007,'Specular IOR Level':.45}))
    n=newmat('ojo');t=n.img(H.PK+'proxies/eyes/HighPolyEyes/textures/blue_eye.png',n('UVMap').outputs[0],ext='EXTEND');M['ojo']=n.out(n('BsdfPrincipled',Base_Color=t.outputs[0],Roughness=.05,Alpha=t.outputs[1],i={'Coat Weight':1,'Coat Roughness':.02}))
    n=newmat('pano');f=n.noise(420,3,.7);g=n.noise(7,4,.55);c=n.mix(g,(.37,.0065,.010),(.56,.014,.018));c=n.mix(n.ramp(f,[(.35,.35),(.7,0)]),c,(.16,.002,.004))
    M['pano']=n.out(n('BsdfPrincipled',Base_Color=c,Roughness=.82,Normal=n.bump(f,.30,.0016),i={'Sheen Weight':.55,'Sheen Roughness':.38,'Sheen Tint':(1,.32,.28,1),'Specular IOR Level':.25}))
    M['blanco']=pbr('blanco',(.78,.76,.72),.9)
    M['pelo']=hairmat('pelo_b',(.95,.93,.89),.5,.07,.40,glow=.05);M['barba']=hairmat('barba',(.955,.935,.90),.40,.07,.42,glow=.05);M['nucleo']=pbr('nucleo',(.60,.57,.53),.95)
    n=newmat('cuero_n');v=n('TexVoronoi');v.inputs['Scale'].default_value=330;n.set(v,'Vector',n.obj());f=n.noise(14,4)
    M['negro']=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(.012,.010,.009),(.030,.024,.021)),Roughness=n.math('ADD',.26,n.math('MULTIPLY',f,.22)),Normal=n.bump(v.outputs[0],.18,.0016,n.bump(n.noise(24,5,.65),.35,.004)),i={'Coat Weight':.2,'Coat Roughness':.2}))
    n=newmat('oro2');f=n.noise(40,4,.6);M['oro']=n.out(n('BsdfPrincipled',Base_Color=n.mix(f,(1,.68,.26),(.86,.52,.17)),Metallic=1,Roughness=n.math('ADD',.14,n.math('MULTIPLY',f,.2))))
    n=newmat('lente');g=n('BsdfGlossy',Roughness=.02);n.set(g,'Color',(1,1,1));M['lente']=n.out(n('MixShader',i={0:n.math('MULTIPLY',n('LayerWeight',i={'Blend':.25}).outputs[0],.55),1:n('BsdfTransparent').outputs[0],2:g.outputs[0]}))
    return M
def ring_from(v,loop):return v[loop]
def smooth_loop(P,k=3,n=160,closed=True):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([P,P[:1]]) if closed else P,axis=0),axis=1))];Q=np.vstack([P,P[:1]]) if closed else P;u=np.linspace(0,d[-1],n,endpoint=not closed);X=np.stack([np.interp(u,d,Q[:,j]) for j in range(3)],1)
    for _ in range(k):
        if closed:X=X*.5+(np.roll(X,1,0)+np.roll(X,-1,0))*.25
        else:X[1:-1]=X[1:-1]*.5+(X[2:]+X[:-2])*.25
    return X
def build(kind='saluda',c=None,M=None,dens=1.0,full=True):
    c=c or coll('santa');M=M or mats();rng=np.random.default_rng(7)
    vm=H.morph(H.SANTA);v=H.ax(vm);_,vt,F,FT,G=H.base();bo,W=H.rig(v);v=H.panza(v);bones=[b for b in W if b in bo];Mk=PO.pose(bo,1,kind);D=dense(W,len(v),bones);w=lbs(v,D,Mk,bones);R,T=Mk['head'];hd=lambda p:np.asarray(p)@R.T+T
    root=Emp('SANTA',(0,0,0),c);neck=hd(np.array([.03,0,.80]));HE=Emp('HEAD',neck,c,root);el=Mk['lowerarm01.R'][0]@bo['lowerarm01.R']['h']+Mk['lowerarm01.R'][1];RF=Emp('RFA',el,c,root)
    Zs={k:dict(np.load(S+f'sim_{kind}_{k}.npz')) for k in'sfpbh'}
    # --- cabeza
    b=G=='body';ce=v[F].mean(1);hf=b&(ce[:,2]>.735)&(np.abs(ce[:,1])<.13)&(ce[:,2]>.80-.5*np.clip(ce[:,0],0,.13)-0)
    hf=b&(ce[:,2]>.742)&(np.abs(ce[:,1])<.105);f,u=compact(F[hf]);p0=v[u];ro=1.15*gs(p0,(.138,.056,.836),(.030,.026,.022))+gs(p0,(.138,-.056,.836),(.030,.026,.022))+1.05*gs(p0,(.184,0,.826),(.016,.018,.014))+.5*gs(p0,(.04,.095,.85),(.03,.02,.03))+.5*gs(p0,(.04,-.095,.85),(.03,.02,.03))+.35*gs(p0,(.165,0,.795),(.02,.03,.007))
    o=mesh('cabeza',w[u],f,M['piel'],c=c,attrs={'rosa':np.clip(ro,0,1)});l=o.data.uv_layers.new(name='UVMap');l.data.foreach_set('uv',vt[FT[hf]].reshape(-1,2).astype('f4').ravel());mod(o,'SUBSURF',levels=1,render_levels=2);par(o,HE)
    p,fe,uvv,U=H.proxy(H.PK+'proxies/eyes/HighPolyEyes/HighPolyEyes.json',vm);p=hd(H.ax(p));e=mesh('ojos',p,fe,M['ojo'],c=c);l=e.data.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.array([uvv[k] for q in U for k in q],'f4').ravel());par(e,HE)
    # --- barba
    co=Zs['s'];tree=bvh(co['v'],co['f']);htree=bvh(w[u],f)
    x,y,z=v[:,0],v[:,1],v[:,2];ay=np.abs(y)
    zu=np.interp(x,[.030,.050,.070,.100,.125,.145,.17],[.862,.852,.836,.814,.804,.797,.790]);zl=np.interp(x,[.03,.06,.10,.13,.17],[.775,.760,.725,.735,.75])
    lip=(x>.135)&(ay<.040)&(z>.774)&(z<.806);mk=((z<zu)&(z>zl)&(x>.022)&(ay<.10)&~lip).astype(float);mk*=np.where(x<.05,.7,1)
    Fh=F[b&(ce[:,2]>.70)&(np.abs(ce[:,1])<.12)]
    N=int(66000*dens);P0,ti,bw=surf_sample(v,Fh,N,mk,rng);nn=vnorm(v,F[b]);n0=(nn[ti]*bw[...,None]).sum(1);
    if ((P0-np.array([.03,0,.85]))*n0).sum()<0:n0=-n0
    X=P0[:,0];Z=P0[:,2];Y=P0[:,1];fr=np.clip((X-.03)/.12,0,1);L=(.070+.135*fr**1.25)*(.78+.36*rng.random(N))*np.where(Z<.752,.80,1);L*=1-.40*np.clip((Z-.80)/.05,0,1)
    root_p=hd(P0);d0=n0@R.T;down=np.array([.0,0,-1.]);fw=R@np.array([1.,0,0]);sd=R@np.array([0,1.,0]);y0=Y.copy()
    def fld(p,t,d):
        yy=((p-T-R@np.array([.12,0,.75]))@sd);o_=d0*(1.25*(1-t)**2.2+.10)[:,None] if np.ndim(t) else d0*(1.25*(1-t)**2.2+.06)
        return d*.9+(o_+down*(.22+1.05*t)+fw*(.12*(1-t))-sd*(yy*(5.0*t**1.2))[:,None])*.62
    B=grow(root_p,d0,L,15,fld);B=push(B,tree,.012+.030*rng.random(N)[:,None]*np.linspace(0,1,15)[None]);B,_=clump(B,int(760*dens**.5),.74,11,.0052,.080,.9);B,_=clump(B,int(6200*dens),.50,12,.0016,.034,.8);B=frizz(B,.008,48);par(curves('barba',B,.00036,.00010,M['barba'],c),HE)
    # --- bigote
    mk=((z<.8185)&(z>.8015)&(x>.143)&(ay<.044)).astype(float);N=int(11000*dens);P0,ti,bw=surf_sample(v,Fh,N,mk,rng);n0=(nn[ti]*bw[...,None]).sum(1);n0*=np.sign((n0*[1,0,0]).sum(1).mean());s=np.sign(P0[:,1]+rng.normal(size=N)*.0025);s[s==0]=1
    L=(.034+.046*np.clip(np.abs(P0[:,1])/.04,0,1)**.8)*(.75+.4*rng.random(N));d0=n0@R.T;rp=hd(P0);sg=s[:,None]*sd
    def fld(p,t,d):return d*.8+(d0*(.62*(1-t)**2)+sg*(1.05-.15*t)+down*(.42+.42*t-2.4*max(0,t-.62))+fw*.06)*.75
    B=grow(rp,d0+sg*.5,L,12,fld);B,_=clump(B,120,.80,21,.0028,.05,.8);B,_=clump(B,1100,.45,22,.0010,.02);B=frizz(B,.003,70);par(curves('bigote',B,.00038,.00011,M['barba'],c),HE)
    # --- cejas
    ZC=.8925+.0060
    mk=(np.exp(-((z-(ZC+.22*np.clip(ay-.016,0,.022)-.42*np.clip(ay-.044,0,.03)))/.0042)**2)*(ay>.015)*(ay<.068)*(x>.10));N=int(2300*dens);P0,ti,bw=surf_sample(v,Fh,N,mk,rng);n0=(nn[ti]*bw[...,None]).sum(1);n0*=np.sign((n0*[1,0,0]).sum(1).mean());s=np.sign(P0[:,1]);d0=n0@R.T;sg=s[:,None]*sd;upv=R@np.array([0,0,1.])
    def fld(p,t,d):return d+(sg*.8+upv*(.42-.95*t)+d0*(.35*(1-t)))*.5
    B=grow(hd(P0),d0+sg*.5+upv*.6,.021*(.6+.7*rng.random(N)),7,fld);B,_=clump(B,130,.55,31,.0008,.02);par(curves('cejas',B,.00042,.00012,M['barba'],c),HE)
    # --- pelo de la nuca y patillas
    mk=((z<.905)&(z>np.interp(x,[-.1,-.02,.03,.075],[.785,.80,.842,.845]))&(x<.072)&(ay>.0)).astype(float);mk*=~((ay>.092)&(x>.0)&(x<.06)&(z<.888)&(z>.80))
    N=int(21000*dens);P0,ti,bw=surf_sample(v,F[b&(ce[:,2]>.76)&(ce[:,0]<.09)],N,mk,rng);n0=(nn[ti]*bw[...,None]).sum(1);n0*=np.sign(((P0-np.array([.03,0,.86]))*n0).sum(1).mean());d0=n0@R.T;bk=-fw
    def fld(p,t,d):return d+(d0*(.75*(1-t)**2+.05)+bk*(.60-.2*t)+down*(.35+.75*t))*.5
    B=grow(hd(P0),d0+bk*.4,.085*(.65+.6*rng.random(N)),11,fld);B,_=clump(B,190,.78,41,.0058,.052,.8);B,_=clump(B,1700,.5,42,.0018,.022);B=frizz(B,.004,60);par(curves('melena',B,.00038,.00011,M['barba'],c),HE)
    # --- gorro
    h=Zs['h'];nt,nl=int(h['nt']),int(h['nl']);g=mesh('gorro',h['v'],h['f'],M['pano'],c=c);mod(g,'SOLIDIFY',thickness=.004);mod(g,'SUBSURF',levels=1,render_levels=2);par(g,HE)
    hv=h['v'].reshape(nl,nt,3);band=smooth_loop(hv[1],2,140);ax=np.cross(band[35]-band[0],band[70]-band[0]);ax/=np.linalg.norm(ax);ax*=np.sign(ax@upv)
    for q in fur_tube('vincha',band+ax*.007,.029,.021,int(22000*dens),.018,M['pelo'],up=ax,closed=True,seed=5,c=c,core=M['nucleo'],curl=.014):par(q,HE)
    tip=hv[-1].mean(0);dr=tip-hv[-6].mean(0);dr/=np.linalg.norm(dr);pc=tip+dr*.030;N=int(9500*dens);q=rng.normal(size=(N,3));q/=np.linalg.norm(q,axis=1,keepdims=True)
    B=grow(pc+q*.014,q+rng.normal(size=q.shape)*.25,.034*(.7+.5*rng.random(N)),6,lambda p,t,d:d+noise3(p,40,9)*.5+np.array([0,0,-.06]));B,_=clump(B,300,.6,51,.004,.025);par(curves('pompon',B,.00048,.0002,M['pelo'],c),HE);a_,f_=sphere(pc,.026,20,14);par(mesh('pompon_n',a_,f_,M['nucleo'],c=c),HE)
    # --- lentes
    G_=[];gl=[]
    for s in(1,-1):
        cc=np.array([.181,s*.0335,.853]);a=np.linspace(0,2*np.pi,48,endpoint=False);yaw=s*.16;e1=np.array([-math.sin(yaw)*1.0*s*s,math.cos(yaw),0]);e1=np.array([-abs(math.sin(yaw))*s,math.cos(yaw),0]);e2=np.array([-.10,0,1.]);e2/=np.linalg.norm(e2);rg=cc+np.cos(a)[:,None]*e1*.0225+np.sin(a)[:,None]*e2*.0190;G_.append(tube(hd(rg),.00095,8,closed=True))
        gl.append((hd(np.vstack([cc,rg])),np.stack([np.zeros(48,int),1+np.arange(48),1+(np.arange(48)+1)%48,1+(np.arange(48)+1)%48],1)))
        G_.append(tube(hd(spline([(.174,s*.0555,.858),(.15,s*.078,.868),(.09,s*.094,.872),(.04,s*.099,.872)],24)),.0010,8))
    G_.append(tube(hd(spline([(.1825,.0115,.856),(.1885,.004,.8595),(.1885,-.004,.8595),(.1825,-.0115,.856)],14)),.0010,8));a_,f_=joinm(G_);par(mesh('lentes',a_,f_,M['oro'],c=c),HE);a_,f_=joinm(gl);par(mesh('vidrios',a_,f_,M['lente'],c=c,smooth=False),HE)
    if not full:return dict(HE=HE,RF=RF,root=root,M=M)
    # --- saco
    cv=co['v'];cf=co['f'];ck=mesh('saco',cv,cf,M['pano'],c=c);ck.parent=root;mod(ck,'SOLIDIFY',thickness=.006);mod(ck,'SUBSURF',levels=1,render_levels=1);bl=boundary(cf);x0=co['x0'];info=sorted(bl,key=lambda l:x0[l].mean(0)[2])
    cuffs=[l for l in bl if abs(x0[l].mean(0)[1])>.2];mid=[l for l in bl if abs(x0[l].mean(0)[1])<=.2];belt=min(mid,key=lambda l:x0[l].mean(0)[2]);col=max(mid,key=lambda l:x0[l].mean(0)[2])
    sk=Zs['f'];sv=sk['v'];nt2=176;nl2=len(sv)//nt2;fo=mesh('faldon',sv,sk['f'],M['pano'],c=c);fo.parent=root;mod(fo,'SOLIDIFY',thickness=.007);mod(fo,'SUBSURF',levels=1,render_levels=1);sg_=sv.reshape(nl2,nt2,3)
    tp=Zs['p'];pv=tp['v'].copy();pn=vnorm(pv,tp['f']);kz=ss(bo['lowerleg01.L']['h'][2]+.02,bo['lowerleg01.L']['h'][2]+.12,tp['x0'][:,2]);
    if ((pv-pv.mean(0))*pn).sum()<0:pn=-pn
    pv-=pn*(kz*.030)[:,None];tr=mesh('pantalon',pv,tp['f'],M['pano'],c=c);tr.parent=root;mod(tr,'SUBSURF',levels=1,render_levels=1)
    # ribetes
    for l in cuffs:
        P=smooth_loop(cv[l],4,90);s_='R' if x0[l].mean(0)[1]<0 else 'L';ax=(Mk['wrist.'+s_][0]@bo['wrist.'+s_]['h']+Mk['wrist.'+s_][1])-(Mk['lowerarm01.'+s_][0]@bo['lowerarm01.'+s_]['h']+Mk['lowerarm01.'+s_][1]);ax/=np.linalg.norm(ax)
        for q in fur_tube('puno'+s_,P-ax*.012,.042,.027,int(15000*dens),.018,M['pelo'],up=ax,closed=True,seed=61+(s_=='R'),c=c,core=M['nucleo'],curl=.012):
            if s_=='R':par(q,RF)
            else:q.parent=root
    P=smooth_loop(cv[col],6,120);P[:,2]-=.012
    for q in fur_tube('cuello',P,.036,.030,int(15000*dens),.024,M['pelo'],up=(0,0,1),closed=True,seed=63,c=c,core=M['nucleo'],curl=.012):q.parent=root
    hem=smooth_loop(sg_[-1],3,220);hem2=smooth_loop(sg_[-4],3,220);ud=hem-hem2;ud/=np.linalg.norm(ud,axis=1,keepdims=True)
    for q in fur_tube('ruedo',hem,.040,.022,int(32000*dens),.019,M['pelo'],up=ud,closed=True,seed=64,c=c,core=M['nucleo'],curl=.012):q.parent=root
    # frente
    an=np.linspace(-np.pi,np.pi,nt2,endpoint=False);j=int(np.abs(an).argmin());col_=sg_[1:,j-1:j+2].mean(1);m=(np.abs(x0[:,1])<.010)&(x0[:,0]>x0[belt].mean(0)[0]+.03);o=np.argsort(x0[m][:,2]);ft_=smooth_loop(cv[m][o],14,60,False)
    cn=vnorm(cv,cf);cn*=np.sign(((cv-cv.mean(0))*cn).sum());kk=np.array([np.argmin(((cv-p)**2).sum(1)) for p in ft_]);nf=cn[kk]
    for nm,P,N_ in(('frente',ft_+nf*.006,nf),('frente2',smooth_loop(col_,8,50,False)+np.array([0,0,.008]),np.tile([.15,0,1.],(50,1)))):
        side=np.cross(np.gradient(P,axis=0),N_);side/=np.linalg.norm(side,axis=1,keepdims=True)
        for q in fur_tube(nm,P,.036,.022,int(15000*dens),.019,M['pelo'],up=side,seed=65,c=c,core=M['nucleo'],curl=.012):q.parent=root
    # cinturon
    P=smooth_loop(cv[belt],10,200);ce_=P.mean(0);A=np.linalg.svd(P-ce_)[2][2];A*=np.sign(A[2]);e1=np.array([1.,0,0])-A[0]*A;e1/=np.linalg.norm(e1);e2=np.cross(A,e1)
    q=np.vstack([cv,sv]);q=q[(np.abs((q-ce_)@A)<.040)&(np.linalg.norm(q-ce_,axis=1)<.34)&(np.abs(q[:,1])<.30)]-ce_;aq=np.arctan2(q@e2,q@e1);rq=np.hypot(q@e2,q@e1);th=np.linspace(-np.pi,np.pi,200,endpoint=False);rr=np.array([rq[np.abs((aq-t+np.pi)%(2*np.pi)-np.pi)<.05].max(initial=0) for t in th])
    rr=np.where(rr<.05,np.median(rr),rr);rm=np.max([np.roll(rr,k) for k in range(-7,8)],0)
    for _ in range(40):rm=np.maximum(rm*.5+(np.roll(rm,1)+np.roll(rm,-1))*.25,rr)
    for _ in range(6):rm=rm*.5+(np.roll(rm,1)+np.roll(rm,-1))*.25
    out=np.cos(th)[:,None]*e1+np.sin(th)[:,None]*e2;P=ce_+out*(rm+.009)[:,None]
    a_,f_=sweep(P,rrect(.070,.009,.003,3),1,up=A,closed=True);q=mesh('cinto',a_,f_,M['negro'],c=c,sharp=50);q.parent=root
    i=int(np.argmax(P[:,0]-np.abs(P[:,1])*2));pc=P[i]+out[i]*.010;s1=np.cross(A,out[i]);bk_=[]
    rc=rrect(.108,.090,.014,8);bk_.append(sweep(pc+rc[:,0:1]*s1+rc[:,1:2]*A,rrect(.014,.009,.003,3),1,up=out[i],closed=True));bk_.append(tube(pc+np.array([[-.050],[.052]])*s1+out[i]*.004,.0042,10));a_,f_=joinm(bk_);q=mesh('hebilla',a_,f_,M['oro'],c=c);q.parent=root
    # guantes
    bn=np.array(bones)[D.argmax(1)]
    for s_ in'LR':
        wr=bo['wrist.'+s_]['h'];ela=bo['lowerarm01.'+s_]['h'];ax=(wr-ela)/np.linalg.norm(wr-ela);hm=np.array([q.endswith('.'+s_) and q.startswith(('wrist','metacarpal','finger','lowerarm')) for q in bn])&(((v-wr)@ax)>-.075)
        fk=F[b&hm[F].all(1)];fk,uu=compact(fk);pv=w[uu];nh=vnorm(pv,fk);nh*=np.sign(((pv-pv.mean(0))*nh).sum());pv=pv+nh*.0042;q=mesh('guante'+s_,pv,fk,M['negro'],c=c);mod(q,'SUBSURF',levels=1,render_levels=2)
        par(q,RF) if s_=='R' else setattr(q,'parent',root)
    # botas
    for s_ in'LR':
        fo_=bo['foot.'+s_]['h'];hm=np.array([q.endswith('.'+s_) and q.startswith(('foot','toe','lowerleg')) for q in bn])&(v[:,2]<fo_[2]+.20);fk,uu=compact(F[b&hm[F].all(1)]);pv=w[uu];nh=vnorm(pv,fk);nh*=np.sign(((pv-pv.mean(0))*nh).sum());pv=pv+nh*.014
        for _ in range(6):
            nb=np.zeros_like(pv);cn_=np.zeros(len(pv))
            for j_ in range(4):np.add.at(nb,fk[:,j_],pv[fk[:,(j_+1)%4]]+pv[fk[:,(j_+3)%4]]);np.add.at(cn_,fk[:,j_],2)
            pv=pv*.5+nb/cn_[:,None]*.5
        q=mesh('bota'+s_,pv,fk,M['negro'],c=c);q.parent=root;mod(q,'SUBSURF',levels=1,render_levels=1);l=max(boundary(fk),key=len);P=smooth_loop(pv[l],3,60)
        for q in fur_tube('bfur'+s_,P,.034,.022,int(4500*dens),.018,M['pelo'],up=(0,0,1),closed=True,seed=70,c=c,core=M['nucleo']):q.parent=root
    np.savez(S+f'santa_{kind}.npz',cv=cv,cf=cf,cd=co['d'],bones=np.array(bones),el=el,neck=neck,wristL=Mk['wrist.L'][0]@bo['finger3-1.L']['h']+Mk['wrist.L'][1])
    return dict(HE=HE,RF=RF,root=root,M=M)
if __name__=='__main__':
    kind=sys.argv[1];md=sys.argv[2];reset();build(kind,full=md!='cab',dens=float(sys.argv[3]) if len(sys.argv)>3 else 1.0);bpy.ops.wm.save_as_mainfile(filepath=S+f'santa_{kind}_{md}.blend')
