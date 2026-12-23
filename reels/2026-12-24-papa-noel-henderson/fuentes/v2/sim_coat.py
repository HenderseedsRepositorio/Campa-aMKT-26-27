from cloth import *
kind=sys.argv[1];PZ=sys.argv[2]   # prenda: s saco, f faldon, p pantalon
reset();vm=H.morph(H.SANTA);v=H.ax(vm);_,vt,F,FT,G=H.base();bo,W=H.rig(v);v=H.panza(v);bones=[b for b in W if b in bo]
D=dense(W,len(v),bones);KEYS=np.linspace(0,1,9);FR=[1+int(round(q*5.5)) for q in range(9)]
sm=lambda t:t*t*(3-2*t)
Ms=[PO.pose(bo,sm(k),kind) for k in KEYS]
def fou(P,h=3,hz=2):
    """cintura prolija: anillo suave (pocos armonicos)"""
    c=P.mean(0);a=np.arctan2(P[:,1]-c[1],P[:,0]-c[0]);r=np.hypot(P[:,1]-c[1],P[:,0]-c[0]);A=np.stack([np.ones_like(a)]+[f(k*a) for k in range(1,h+1) for f in(np.cos,np.sin)],1);B=A[:,:1+2*hz];r=A@np.linalg.lstsq(A,r,rcond=None)[0];z=B@np.linalg.lstsq(B,P[:,2],rcond=None)[0];return np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a),z],1)
# colisionador
fb,ub=compact(F[G=='body']);nb=vnorm(v[ub],fb);cb=[lbs(v[ub],D[ub],M,bones) for M in Ms];body=mesh('cuerpo',cb[0],fb);sim(body,'b',cb,FR,None,dist=.004)
# saco
ft,ut=compact(F[G=='helper-tights']);vt_=v[ut];Dt=D[ut];bn=np.array(bones);main=bn[Dt.argmax(1)]
zb=v[ub][:,2];hip=(bo['upperleg01.L']['h']+bo['upperleg01.R']['h'])/2;ZB=hip[2]+.200   # altura del cinturon en reposo
print('cinturon z',ZB,'cadera',hip,'cabeza',v[ub][:,2].max())
ce=vt_[ft].mean(1);arm=np.isin(main,[b for b in bones if b.startswith(('upperarm','lowerarm','shoulder','clavicle','wrist','metacarpal','finger'))]);farm=arm[ft].mean(1)>.5
up=(ce[:,2]>ZB-.012)|farm;lo=~up
def garment(fs,off,levels):
    f,u=compact(ft[fs]);vv=vt_[u];d=Dt[u];n=vnorm(vv,f)
    # la direccion de las normales: hacia afuera
    c=vv.mean(0)
    if ((vv-c)*n).sum()<0:n=-n;f=f[:,::-1]
    A=identity(len(u),format='csr')
    for _ in range(levels):f,a=subdiv(f,A.shape[0]);A=a@A
    vv=A@vv;d=A@d;n=vnorm(vv,f)
    if ((vv-c)*n).sum()<0:n=-n
    return f,vv,d,n
f,x,d,n=garment(up,0,2);mb=bn[d.argmax(1)]
arm_l=np.zeros(len(x));
for s in('L','R'):
    el,wr,sh=(bo[b+'.'+s]['h'] for b in('lowerarm01','wrist','upperarm01'))
    for a,b,o0,o1 in((sh,el,0,.6),(el,wr,.6,1.0)):
        t=((x-a)@(b-a))/((b-a)@(b-a));m=np.isin(mb,[q for q in bones if q.endswith('.'+s) and q.startswith('upperarm' if o0==0 else ('lowerarm','wrist','metacarpal','finger'))]);arm_l[m]=(o0+(o1-o0)*np.clip(t,0,1))[m]
isarm=arm_l>0
# largo de manga: hasta la muneca
wr_t=np.zeros(len(x))
for s in('L','R'):
    el,wr=(bo[b+'.'+s]['h'] for b in('lowerarm01','wrist'));t=((x-el)@(wr-el))/((wr-el)@(wr-el));m=np.isin(mb,[q for q in bones if q.endswith('.'+s) and q.startswith(('lowerarm','wrist','metacarpal','finger'))]);wr_t[m]=t[m]
keep=(wr_t[f].max(1)<1.0)&(x[f][:,:,2].min(1)>-9);f,u=compact(f[keep]);x=x[u];d=d[u];n=n[u];arm_l=arm_l[u];wr_t=wr_t[u]
off=.016+.026*np.clip(arm_l*1.6,0,1)-.004*np.clip((arm_l-.6)/.4,0,1);x0=x+n*off[:,None]
# suavizado de la prenda en reposo (borra musculos)
from scipy.sparse import diags
E=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]);L=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(len(x),len(x))).tocsr();L.data[:]=1;L=diags(1/np.asarray(L.sum(1)).ravel())@L
bl=boundary(f);isb=np.zeros(len(x),bool)
for l in bl:isb[l]=1
for _ in range(12):y=L@x0;x0=np.where(isb[:,None],x0,x0*.4+y*.6)
print('bordes',[(len(l),x0[l].mean(0).round(2).tolist()) for l in bl])
pin=np.zeros(len(x))
for l in bl:pin[l]=1.0
P=[lbs(x0,d,M,bones) for M in Ms];belt=min([l for l in bl if abs(x0[l].mean(0)[1])<.05],key=lambda l:x0[l].mean(0)[2])
for q in P:q[belt]=fou(q[belt])

if PZ=='s':g=mesh('saco',P[0],f);sim(g,'s',P,FR,pin,shrink=-.075,st=22,be=2.2,mass=.35,q=5,cq=2,self=False);OUT=dict(f=f,d=d,arm=arm_l,wr=wr_t,x0=x0)
# faldon
B=x0[belt];a=np.arctan2(B[:,1],B[:,0]-B[:,0].mean());o=np.argsort(a);nt=176;an=np.linspace(-np.pi,np.pi,nt,endpoint=False)
Bi=np.stack([np.interp(an,np.r_[a[o]-2*np.pi,a[o],a[o]+2*np.pi],np.tile(B[o,j],3)) for j in range(3)],1);Di=d[belt][o][np.abs((an[:,None]-a[o][None]+np.pi)%(2*np.pi)-np.pi).argmin(1)]
nl=34;LEN=.41;s=np.linspace(0,1,nl);cx=B[:,0].mean();rad=Bi-np.array([cx,0,0]);rad[:,2]=0;rn=rad/np.linalg.norm(rad,axis=1,keepdims=True)
K=Bi[None]+rn[None]*(s[:,None,None]*(.085+.028*np.cos(an*11)[None,:,None]))+np.array([0,0,-1.])*s[:,None,None]*LEN;K=K.reshape(-1,3);fk=gridf(nl,nt,False,True)
DK=np.tile(Di,(nl,1));pk=np.zeros(len(K));pk[:nt*2]=1
Pk=[lbs(K,DK,M,bones) for M in Ms]
for q in Pk:
    g0=q[:nt].copy();g1=fou(g0);q[:nt]=g1;q[nt:2*nt]+=g1-g0

if PZ=='f':g=mesh('faldon',Pk[0],fk);sim(g,'f',Pk,FR,pk,shrink=-.02,st=20,be=2.0,mass=.45,fr=3,q=5,cq=3,self=False);OUT=dict(f=fk,d=DK)
# pantalon
f2,x2,d2,n2=garment(lo,0,2)
kn=x2[:,2]>bo['foot.L']['h'][2]+.16;f2,u=compact(f2[kn[f2].all(1)]);x2=x2[u]+n2[u]*.018;d2=d2[u];pin2=np.zeros(len(x2))
for l in boundary(f2):pin2[l]=1
P2=[lbs(x2,d2,M,bones) for M in Ms];
if PZ=='p':g=mesh('pantalon',P2[0],f2);sim(g,'p',P2,FR,pin2,shrink=-.06,st=20,be=1.8,mass=.3,q=5,cq=2,self=False);OUT=dict(f=f2,d=d2,x0=x2)
# asiento: sube hasta su lugar
hy=PO.HIP;v_,fs=np.array([(x,y,z) for x in(-.60,.20) for y in(-.52,.52) for z in(-.30,0)]),np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]])
def grid_box():
    x=np.linspace(-.62,.20,20);y=np.linspace(-.52,.52,24);X,Y=np.meshgrid(x,y,indexing='ij');return np.stack([X,Y,0*X],-1).reshape(-1,3),gridf(20,24)
sv,sf=grid_box();SE=[sv+np.array([-.45*(1-min(1,k*1.15)),0,.975-.55*(1-min(1,k*1.15))]) for k in KEYS];seat=mesh('asiento',SE[0],sf);sim(seat,'a',SE,FR,None,dist=.004)
sc=bpy.context.scene;sc.gravity=(0,0,-9.8);end=FR[-1]+26;sc.frame_start=1;sc.frame_end=end;t=time.time()
for fr in range(1,end+1):
    sc.frame_set(fr);bpy.context.view_layer.update()
    if fr%15==0:print('cuadro',fr,round(time.time()-t,1),flush=True)
np.savez(S+f'sim_{kind}_{PZ}.npz',v=evalm(g),bones=np.array(bones),**OUT)
if PZ=='s':np.savez(S+f'sim_{kind}_b.npz',v=evalm(body),f=fb,u=ub,d=D[ub],bones=np.array(bones))
print('listo',round(time.time()-t,1))
