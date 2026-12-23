import numpy as np,math
import mhuman as H
def mr(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b
    if np.linalg.norm(v)<1e-8:return np.eye(3)
    return H.rot(v,math.degrees(math.atan2(np.linalg.norm(v),c)))
class P:
    """poser: apunta huesos a direcciones del mundo"""
    def __init__(s,bo):s.bo=bo;s.R={};s.t=np.zeros(3)
    def world(s,k):
        r=np.eye(3)
        ch=[]
        while k is not None:ch.append(k);k=s.bo[k]['p']
        for q in ch[::-1]:r=r@s.R.get(q,np.eye(3))
        return r
    def aim(s,k,child,d,tw=0):
        p=s.bo[k]['p'];pr=s.world(p) if p else np.eye(3);d0=s.bo[child]['h']-s.bo[k]['h'];d=np.array(d,float);r=mr(d0,pr.T@d)
        if tw:r=r@H.rot(d0,tw)
        s.R[k]=r@np.eye(3)
    def add(s,k,ax,deg):
        """rota en ejes del mundo sobre lo que haya"""
        p=s.bo[k]['p'];pr=s.world(p) if p else np.eye(3);s.R[k]=pr.T@H.rot(ax,deg)@pr@s.R.get(k,np.eye(3))
    def fk(s,hip):
        h=(s.bo['upperleg01.L']['h']+s.bo['upperleg01.R']['h'])/2;R=dict(s.R);M=H.fk(s.bo,R);r,t=M['root'];d=np.array(hip)-(r@h+t);return {k:(r,t+d) for k,(r,t) in M.items()}
def fist(p,sd,c):
    """cierra los dedos. c: 0..1"""
    q=lambda n:p.bo[n+'.'+sd]['h'];w=q('wrist');n=np.cross(q('finger2-1')-w,q('finger5-1')-w);n/=np.linalg.norm(n);n*=1 if sd=='L' else -1  # hacia el dorso o palma
    for f in range(2,6):
        d=q(f'finger{f}-2')-q(f'finger{f}-1');ax=np.cross(d,n);
        for j,a in((1,62),(2,78),(3,45)):p.R[f'finger{f}-{j}.{sd}']=H.rot(ax,a*c)
    d=q('finger1-2')-q('finger1-1');ax=np.cross(d,n)
    for j,a in((1,18),(2,30),(3,35)):p.R[f'finger1-{j}.{sd}']=H.rot(ax,a*c)
HIP=(-.17,0,1.12)
def pose(bo,k,kind='saluda'):
    """k 0: parado con brazos en A; k 1: sentado en el trineo"""
    p=P(bo);L=lambda a,b:np.array(a)*(1-k)+np.array(b)*k
    d=lambda a,c:bo[c]['h']-bo[a]['h']
    n=lambda v:v/np.linalg.norm(v)
    for s,sg in(('L',1),('R',-1)):
        u=n(d('upperleg01.'+s,'lowerleg01.'+s));f=n(d('lowerleg01.'+s,'foot.'+s));a=math.radians(88*k)
        t=np.array([math.sin(a)*.985,sg*(.05+.13*k),-math.cos(a)-.02*k]);p.aim('upperleg01.'+s,'lowerleg01.'+s,t)
        p.aim('lowerleg01.'+s,'foot.'+s,L(f,(.24,sg*.03,-.97)))
    p.R['spine05']=H.rot((0,1,0),-3*k);p.R['spine03']=H.rot((0,1,0),4*k);p.R['neck02']=H.rot((0,1,0),2*k)
    ua=n(d('upperarm01.L','lowerarm01.L'));fa=n(d('lowerarm01.L','wrist.L'));ha=n(d('wrist.L','finger3-1.L'));m=np.array([1,-1,1])
    # izquierda: riendas
    p.aim('upperarm01.L','lowerarm01.L',L(ua,(.42,.34,-.84)));p.aim('lowerarm01.L','wrist.L',L(fa,(.88,-.30,.10)),-55*k);p.aim('wrist.L','finger3-1.L',L(ha,(.93,-.22,.0)));fist(p,'L',.95*k)
    if kind=='saluda':
        p.aim('clavicle.R','upperarm01.R',L(n(d('clavicle.R','upperarm01.R')),(-.02,-.93,.30)));p.aim('upperarm01.R','lowerarm01.R',L(ua*m,(.34,-.86,.22)));p.aim('lowerarm01.R','wrist.R',L(fa*m,(.24,-.18,.95)),70*k);p.aim('wrist.R','finger3-1.R',L(ha*m,(.12,-.02,1)));fist(p,'R',.20*k)
        p.add('neck02',(0,0,1),-10*k);p.add('head',(0,0,1),-14*k)
    else:
        p.aim('upperarm01.R','lowerarm01.R',L(ua*m,(.46,-.36,-.80)));p.aim('lowerarm01.R','wrist.R',L(fa*m,(.88,.26,.16)),55*k);p.aim('wrist.R','finger3-1.R',L(ha*m,(.93,.20,.04)));fist(p,'R',.95*k)
    return p.fk(HIP)
