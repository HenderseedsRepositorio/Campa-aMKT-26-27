from cloth import *
kind=sys.argv[1];reset();vm=H.morph(H.SANTA);v=H.ax(vm);_,vt,F,FT,G=H.base();bo,W=H.rig(v);bones=[b for b in W if b in bo];M=PO.pose(bo,1,kind);D=dense(W,len(v),bones);R,T=M['head']
fb,ub=compact(F[G=='body']);w=lbs(v[ub],D[ub],M,bones);k=w[:,2]>w[:,2].max()-.42;fb=fb[k[fb].all(1)];fb,u=compact(fb);b=mesh('cab',w[u],fb);b.modifiers.new('col','COLLISION');b.collision.thickness_outer=.006;b.collision.thickness_inner=.05;b.collision.cloth_friction=12
nt,nl=72,42;a=np.linspace(0,2*np.pi,nt,endpoint=False);s=np.linspace(0,1,nl)
cx,ax_,by=.050,.128,.100;ring=np.stack([cx+ax_*np.cos(a),by*np.sin(a),.897+.036*np.cos(a)],1)
ce=np.array([cx,0,.897+.011]);C=spline(np.array([(0,0,0),(-.008,-.004,.075),(-.022,-.022,.145),(-.050,-.075,.190),(-.080,-.135,.178),(-.098,-.176,.115),(-.103,-.190,.040)]),nl);r=np.interp(s,[0,.12,.27,.45,.62,.8,1],[1,.97,.82,.55,.36,.22,.12])
T_,N_,B_=frames(C,np.array([1.,0,0]));e1=N_;e2=np.cross(T_,N_)
P=ce+np.zeros((nl,nt,3));rr=ring-np.array([cx,0,.897])
for i in range(nl):
    k=min(1,i/9);loc=np.stack([rr[:,0],rr[:,1],rr[:,2]*(1-k)],1);w3=np.cos(a*7+i*.23)*.012*np.clip((s[i]-.12)*3,0,1)+np.cos(a*4-i*.31)*.010*np.clip((s[i]-.12)*3,0,1);q=(loc[:,:2]*(r[i]*(1+w3*6)[:,None]));P[i]=C[i]+np.array([cx,0,.897])+q[:,0:1]*e1[i]*np.sign(e1[i][0])+q[:,1:2]*(e2[i]*np.sign(e2[i][1]))+np.array([0,0,1.])*loc[:,2:3]
P=P.reshape(-1,3)@R.T+T;f=gridf(nl,nt,False,True);pin=np.zeros(len(P));pin[:nt*3]=1
h=mesh('gorro',P,f);sim(h,'g',[P,P],[1,2],pin,shrink=-.045,st=20,be=1.6,mass=.30,q=5,cq=2,self=False,dist=.004,air=.6,settle=45)
sc=bpy.context.scene;sc.frame_start=1;sc.frame_end=92;ga=sc.gravity
for fr in range(1,42):
    if fr%15==0:print('cuadro',fr,flush=True)
    sc.gravity=(-1.2,-1.6,-3.5);sc.frame_set(fr)
np.savez(S+f'sim_{kind}_h.npz',v=evalm(h),f=f,nt=nt,nl=nl);print('listo')
