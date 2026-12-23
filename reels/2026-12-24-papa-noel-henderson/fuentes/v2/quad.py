# cuadrupedo por campos de distancia + esqueleto + pesos + pelo + fases. genera npz para Blender
import numpy as np,math,sys,time
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix,diags
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/039252651263/scratchpad/b3d/'
A=np.array
class SDF:
    def __init__(s,lo,hi,h):
        s.lo=A(lo,float);s.h=h;s.n=np.ceil((A(hi)-s.lo)/h).astype(int)+1;g=[(s.lo[i]+np.arange(s.n[i])*h).astype('f4') for i in range(3)];s.X,s.Y,s.Z=np.meshgrid(*g,indexing='ij',sparse=True);s.d=np.full(s.n,9.,'f4')
    def box(s,lo,hi,m):
        a=np.clip(np.floor((A(lo)-m-s.lo)/s.h).astype(int),0,s.n);b=np.clip(np.ceil((A(hi)+m-s.lo)/s.h).astype(int)+1,0,s.n);sl=tuple(slice(p,q) for p,q in zip(a,b));return sl,s.X[sl[0]],s.Y[:,sl[1]],s.Z[:,:,sl[2]]
    def un(s,sl,d,k):
        a=s.d[sl]
        if k<=0:s.d[sl]=np.minimum(a,d);return
        h=np.clip(.5+.5*(a-d)/k,0,1);s.d[sl]=a*(1-h)+d*h-k*h*(1-h)
    def sub(s,c,r,k):
        c,r=A(c),A(r);m=max(r)+k*2;sl,X,Y,Z=s.box(c-m,c+m,0);q=np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2);d=-(q-1)*min(r);a=s.d[sl];h=np.clip(.5-.5*(a-d)/k,0,1);s.d[sl]=a*(1-h)+d*h+k*h*(1-h)
    def cone(s,a,b,r0,r1,k=.03,sy=1.0):
        """capsula conica; sy aplana en Y"""
        a,b=A(a,float),A(b,float);m=max(r0,r1)*max(1,sy)+k*3+.02;sl,X,Y,Z=s.box(np.minimum(a,b)-m,np.maximum(a,b)+m,0);ba=b-a;l=ba@ba;t=np.clip(((X-a[0])*ba[0]+(Y-a[1])*ba[1]+(Z-a[2])*ba[2])/l,0,1);r=r0+(r1-r0)*t
        d=np.sqrt((X-a[0]-ba[0]*t)**2+((Y-a[1]-ba[1]*t)/sy)**2+(Z-a[2]-ba[2]*t)**2)-r;s.un(sl,d,k)
    def ell(s,c,r,k=.03,rot=0):
        c,r=A(c,float),A(r,float);m=max(r)+k*3+.02;sl,X,Y,Z=s.box(c-m,c+m,0);x,z=X-c[0],Z-c[2];ca,sa=math.cos(rot),math.sin(rot);u=x*ca+z*sa;w=-x*sa+z*ca;y=Y-c[1];k0=np.sqrt((u/r[0])**2+(y/r[1])**2+(w/r[2])**2);k1=np.sqrt((u/r[0]**2)**2+(y/r[1]**2)**2+(w/r[2]**2)**2)+1e-6;s.un(sl,k0*(k0-1)/k1,k)
    def mesh(s,l=0):
        v,f,_,_=marching_cubes(s.d,l,spacing=(s.h,)*3);v=v+s.lo;c=v-v.mean(0);vol=(np.cross(c[f[:,0]],c[f[:,1]])*c[f[:,2]]).sum();return v,(f if vol>0 else f[:,::-1]).copy()
def lap(v,f):
    e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);n=len(v);L=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();L.data[:]=1;return diags(1/np.maximum(1,np.asarray(L.sum(1)).ravel()))@L
def taubin(v,f,it=8,a=.5,b=-.52):
    L=lap(v,f)
    for _ in range(it):v=v+a*(L@v-v);v=v+b*(L@v-v)
    return v
def vn(v,f):
    n=np.zeros_like(v);c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for j in range(3):np.add.at(n,f[:,j],c)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def weights(v,f,B,smooth=14):
    """B: nombre->(padre,cabeza,cola,radio)"""
    N=list(B);D=[]
    for k in N:
        _,a,b,r=B[k];a,b=A(a,float),A(b,float);ba=b-a;t=np.clip(((v-a)@ba)/(ba@ba+1e-9),0,1);D.append(np.linalg.norm(v-a-t[:,None]*ba,axis=1)/r)
    D=np.stack(D,1);near=D.argmin(1);par=[N.index(B[k][0]) if B[k][0] else -1 for k in N];adj=np.eye(len(N),dtype=bool)
    for i,p in enumerate(par):
        if p>=0:adj[i,p]=adj[p,i]=1
    W=np.exp(-2.2*(D**2-D.min(1,keepdims=True)**2))*adj[near];W/=W.sum(1,keepdims=True);L=lap(v,f)
    for _ in range(smooth):W=.5*W+.5*(L@W)
    W/=W.sum(1,keepdims=True);return W,N
def roty(a):
    a=math.radians(a);return A([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
def fk(B,ang,root=(0,0,0),rp=0):
    """ang: nombre->grados (rotacion local en Y; positivo = lleva la punta hacia adelante cuando el hueso cuelga)"""
    M={}
    for k,(p,a,b,r) in B.items():
        a=A(a,float);rt=ang.get(k,0);R=roty(-rt[0]) if isinstance(rt,tuple) else roty(-rt)
        if isinstance(rt,tuple):
            y,ro=math.radians(rt[1]),math.radians(rt[2]);R=A([[math.cos(y),-math.sin(y),0],[math.sin(y),math.cos(y),0],[0,0,1]])@A([[1,0,0],[0,math.cos(ro),-math.sin(ro)],[0,math.sin(ro),math.cos(ro)]])@R
        if p is None:M[k]=(roty(-rp)@R,a+A(root)-roty(-rp)@R@a)
        else:PR,Pt=M[p];Q=PR@R;M[k]=(Q,PR@a+Pt-Q@a)
    return M
def lbs(v,W,N,M):
    R=np.stack([M[k][0] for k in N]);T=np.stack([M[k][1] for k in N]);return np.einsum('nb,bij,nj->ni',W,R,v)+W@T
def lbsR(W,N,M):return np.einsum('nb,bij->nij',W,np.stack([M[k][0] for k in N]))
