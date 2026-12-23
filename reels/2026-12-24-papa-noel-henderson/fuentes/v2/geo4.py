import numpy as np,math
from scipy.interpolate import CubicSpline
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
class Curva:
    """recorrido suave por puntos de control, parametrizado por metros; se prolonga recto en las puntas"""
    def __init__(s,P,bank=6.,n=1200):
        P=np.array(P,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];cs=CubicSpline(u,P,bc_type='natural');q=np.linspace(0,u[-1],n);X=cs(q);T=cs(q,1);T/=np.linalg.norm(T,axis=1,keepdims=True);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];a=np.r_[X[:1]-T[:1]*40,X,X[-1:]+T[-1:]*60];s.X=a;s.T=np.r_[T[:1],T,T[-1:]];s.l=np.r_[-40,l,l[-1]+60];s.L=l[-1];s.k=bank
        h=np.unwrap(np.arctan2(s.T[:,1],s.T[:,0]));s.b=np.gradient(h,s.l)
    def at(s,d):
        p=np.array([np.interp(d,s.l,s.X[:,i]) for i in range(3)]);t=np.array([np.interp(d,s.l,s.T[:,i]) for i in range(3)]);t/=np.linalg.norm(t);l=np.cross([0,0,1.],t);l/=np.linalg.norm(l);u=np.cross(t,l);b=math.radians(s.k)*np.clip(np.interp(d,s.l,s.b)*18,-1.6,1.6);c,q=math.cos(b),math.sin(b);l,u=l*c+u*q,u*c-l*q;return p,np.stack([t,l,u],1)
    def path(s,s0):return lambda d:s.at(s0+d)
# --- toma 4: el galpon
N4=138;GX,GY,GT=-1280.,-180.,math.radians(-60)
RG=np.array([[math.cos(GT),-math.sin(GT),0],[math.sin(GT),math.cos(GT),0],[0,0,1.]]);GO=np.array([GX,GY,0.])
def L2W(p):return np.asarray(p,float)@RG.T+GO
C4=Curva([L2W(p) for p in((-31,35,15.2),(-12,16.5,12.5),(2,5.5,11.5),(14,-2.5,11.7),(30,-11,14.0),(48,-20,18.5))],5.)
V4=8.7;S4=20.5
def pos4(t):return C4.at(S4+V4*t)[0]
def cam4(fr):
    t=fr/24;e=ease(fr/(N4-1));o=np.array([8.4+.5*e,-22.3+1.5*e,1.42+.25*e]);g=np.array([10.1+.25*e,0,7.0+2.4*e]);return tuple(L2W(o)),tuple(L2W(g)),24.5
def gira4(t):
    """giro extra de cabeza para mirar a los perros/camara"""
    p,R=C4.at(S4+V4*t);d=R.T@(np.array(L2W((9.2,-15,1.)))-p);a=math.degrees(math.atan2(d[1],d[0]));return float(np.clip(a,-70,20))+24,float(np.clip(math.degrees(math.atan2(-d[2],math.hypot(d[0],d[1]))),0,24))
# --- autos en movimiento alrededor de la plaza y por la calle de llegada
def _ml(P):
    P=np.array(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return P,l
_PZ=_ml([(-540,533),(-528,546),(-293,546),(-281,533),(-281,305),(-293,293),(-528,293),(-540,305),(-540,533)])
_NE=_ml([(-281,546),(-60,775)]);_DO=_ml([(-287,299),(-55,38)]);_NO=_ml([(-540,546),(-760,775)]);_SO=_ml([(-540,293),(-745,95)])
AUT=[(_PZ,40,7.5,1,0),(_PZ,210,7.,1,1),(_PZ,330,8.,1,0),(_PZ,520,7.2,1,0),(_PZ,700,7.8,1,1),(_PZ,840,7.,1,0),(_NE,34,8.,1,0),(_NE,215,8.5,-1,1),(_NE,120,7.5,-1,0),(_DO,60,9.,1,0),(_DO,240,8.,-1,0),(_NO,80,8.,1,1),(_NO,260,8.,-1,0),(_SO,50,8.,1,0),(_SO,220,8.,-1,0)]
def autos_mov(t):
    o=[]
    for (P,l),s0,v,sg,k in AUT:
        s=s0+sg*v*t
        if P is _PZ[0]:s%=l[-1]
        elif s<0 or s>l[-1]:continue
        f=lambda q:np.array([np.interp(q,l,P[:,0]),np.interp(q,l,P[:,1])]);p=f(s);a=f(min(l[-1],s+3));b=f(max(0,s-3));d=(a-b)*sg;d/=np.linalg.norm(d)+1e-9;p=p+np.array([d[1],-d[0]])*2.0;o.append((p,math.atan2(d[1],d[0]),k))
    return o
def faros(t):
    """(pos, color, tamanio, direccion) de luces de autos para la composicion"""
    o=[]
    for p,a,k in autos_mov(t):
        L=2.6 if k else 2.15;c,s=math.cos(a),math.sin(a);W=.68
        for y in(W,-W):o.append((p[0]+c*L-s*y,p[1]+s*L+c*y,.68,1.,.90,.72,.13,c,s));o.append((p[0]-c*(L+.02)-s*y,p[1]-s*(L+.02)+c*y,.80,1.,.05,.02,.10,-c,-s))
    return np.array(o)
