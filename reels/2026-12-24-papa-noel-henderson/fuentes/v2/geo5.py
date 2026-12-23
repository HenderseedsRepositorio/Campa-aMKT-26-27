# toma 5: baja sobre la laguna, aterriza en la plaza y la camara sube
import numpy as np,math
from geo4 import Curva,ease
def ease5(x):x=min(1,max(0,x));return x*x*x*(x*(x*6-15)+10)
N5=246;TD=2.2;TS=4.2;V0=13.;T1=4.75;T2=8.7
_P=[(-520,446),(-495,439.5),(-470,431.5),(-448,421.5),(-428,411.5),(-408,403.2),(-392,397.6),(-378,394),(-362,391.4),(-346,389.4),(-330,387.6),(-314,386)]
_a=Curva([(x,y,0) for x,y in _P],0.);_m=(_a.l>0)&(_a.l<_a.L);_X,_l=_a.X[_m],_a.l[_m];_q=_l[np.argmin(np.linalg.norm(_X[:,:2]-[-378,394],axis=1))]
_ls=np.arange(1,_l[-1]-1,2.);_D=np.maximum(0,_q-13-_ls);_z=.46*_D**2/(_D+13.)
C5=Curva(np.c_[np.interp(_ls,_l,_X[:,0]),np.interp(_ls,_l,_X[:,1]),_z],7.,3000)
_i=np.argmin(np.linalg.norm(C5.X[:,:2]-[-378,394],axis=1));SQ=C5.l[_i];Q,RQ=C5.at(SQ);Q[2]=0
def L5(t):
    if t<TD:return 13+V0*(TD-t)
    if t<TS:return 13*(1-(t-TD)/(TS-TD))**2
    return 0.
def vel(t):return V0 if t<TD else V0*max(0,1-(t-TD)/(TS-TD))
def _ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def at5(t,d=0.):
    p,R=C5.at(SQ-L5(t)+d)
    if d<.01:
        if t>TD:u=t-TD;p=p+np.array([0,0,.075*math.exp(-4.2*u)*abs(math.sin(8.5*u))]);R=R@_ry(-math.radians(1.7)*math.exp(-3*u)*math.sin(8*u))
        if t>TS:u=t-TS;R=R@_ry(math.radians(1.1)*math.exp(-3.2*u)*math.sin(7.5*u))
    return p,R
def path5(t):return lambda d:at5(t,d)
def galope(t):
    """reloj del galope: afloja con la velocidad"""
    if t<TD:return t
    u=min(1,(t-TD)/(TS-TD));return TD+(TS-TD)*(u-u*u/2 if u<.45 else .45-.10125+.55*(u-.45))
PAR=3.62
def paso(t):
    g=galope(t)
    def f(i,off):
        if t>=PAR:return 20+(3 if i==8 else [0,2,1,0,2,0,1,2][i])
        return int((((g+4.)/(20/24.)+off)%1)*20+1e-6)%20
    return f
D1=np.array([math.cos(math.radians(140.5)),math.sin(math.radians(140.5)),0])
O1=RQ.T@(np.array([Q[0],Q[1],0])-D1*37.+np.array([0,0,17.5])-Q)
def cam5(fr):
    t=fr/24.;a=ease(t/3.8);o=np.array([6.0-1.05*a,-4.35+.55*a,.66+.36*a]);e=ease5((t-T1)/(T2-T1));e=e*.985+.015*max(0,min(1,(t-T1)/(N5/24.-T1)))
    p0=Q+RQ@o;p1=Q+RQ@O1;p=p0+(p1-p0)*e;p[2]=p0[2]+(p1[2]-p0[2])*e**.86
    pt,Rt=at5(t);k=ease((t-.3)/3.3);tg=pt+Rt@np.array([5.0*(1-k)+.80*k,5.4*(1-k)**1.5,0])+np.array([0,0,3.4*(1-k)**1.3+1.52*k]);d0=tg-p;d0/=np.linalg.norm(d0)
    pit=math.radians(-8.5);d1=D1*math.cos(pit)+np.array([0,0,math.sin(pit)]);e2=ease((e-.10)/.86)**1.25;d=d0*(1-e2)+d1*e2;d/=np.linalg.norm(d)
    if TD<t<TD+.8:u=t-TD;q=.010*math.exp(-5*u);d=d+np.array([0,0,q*math.sin(60*u)]);d/=np.linalg.norm(d)
    le=35-3.0*ease(t/3.9)-2.4*e;return tuple(p),tuple(p+d*10),le
def mira5(t):
    """cabeza de Papa Noel hacia la camara"""
    p,R=at5(t);c=np.array(cam5(t*24)[0]);d=R.T@(c-p-np.array([0,0,1.85]));return float(np.clip(math.degrees(math.atan2(d[1],d[0])),-62,20))+24,float(np.clip(math.degrees(math.atan2(-d[2],math.hypot(d[0],d[1]))),-16,20))
# --- gente: a los pies del arbol saludando; los chicos corren hasta el trineo
def _l(x,y):p=Q+RQ@np.array([x,y,0.]);return (float(p[0]),float(p[1]))
GENTE=[dict(q='hombre',a=(-398.6,411.6),b=_l(-6.5,5.2),t0=5.0,v=1.5,ini='saludo'),dict(q='mujer',a=(-397.3,412.6),b=_l(-5.0,6.0),t0=5.1,v=1.45),
 dict(q='nena',a=(-396.6,410.2),b=_l(-1.3,2.5),t0=4.2,v=4.3,ini='festeja',fin='festeja'),dict(q='vestido',a=(-393.6,413.2),ini='festeja'),dict(q='abuelo',a=(-394.8,414.6)),
 dict(q='nene',a=(-392.4,411.6),b=_l(.35,2.7),t0=4.0,v=4.4,ini='festeja',fin='festeja'),dict(q='mujer',a=(-390.6,415.4),b=_l(-2.0,8.2),t0=5.4,v=1.5),dict(q='hombre',a=(-389.4,416.6),b=_l(-.6,8.8),t0=5.5,v=1.5),
 dict(q='nene',a=(-391.0,413.9),b=_l(1.5,2.9),t0=4.4,v=4.2,ini='festeja',fin='festeja'),dict(q='hombre',a=(-400.6,424.5)),dict(q='mujer',a=(-399.4,425.4)),
 # desde la diagonal del sur
 dict(q='nena',a=(-392.5,379.0),b=_l(-1.7,-2.4),t0=3.0,v=4.3,fin='festeja'),dict(q='nene',a=(-393.6,380.6),b=_l(-.5,-2.7),t0=2.9,v=4.5,fin='festeja'),dict(q='nene',a=(-391.0,377.0),b=_l(.8,-2.5),t0=3.1,v=4.6,fin='festeja'),
 dict(q='nena',a=(-395.4,378.6),b=_l(-2.8,-3.2),t0=3.4,v=4.0,fin='festeja'),dict(q='vestido',a=(-394.6,382.4),b=_l(-4.6,-4.8),t0=3.0,v=2.0,fin='festeja'),dict(q='hombre',a=(-392.6,382.0),b=_l(-3.0,-5.6),t0=3.6,v=1.7),
 dict(q='mujer',a=(-390.6,380.8),b=_l(-1.4,-6.2),t0=3.7,v=1.6),dict(q='abuelo',a=(-388.6,383.2),b=_l(-6.2,-5.4),t0=4.2,v=1.0),dict(q='hombre',a=(-386.2,378.4),b=_l(1.0,-7.4),t0=4.0,v=1.6),
 # del lado de la laguna chica y de la diagonal norte
 dict(q='mujer',a=(-384.0,412.0),b=_l(2.6,5.8),t0=4.6,v=1.7),dict(q='nena',a=(-383.0,413.0),b=_l(2.9,2.6),t0=4.3,v=4.2,ini='festeja',fin='festeja'),dict(q='hombre',a=(-382.0,414.4),b=_l(4.4,6.6),t0=4.9,v=1.6),
 dict(q='abuelo',a=(-371.5,403.6)),dict(q='mujer',a=(-370.2,404.4)),dict(q='nene',a=(-370.8,402.4),b=_l(5.2,2.4),t0=5.0,v=3.9,ini='festeja',fin='festeja'),dict(q='hombre',a=(-412.5,424.0)),dict(q='vestido',a=(-413.6,425.2),ini='festeja')]
def mira_gente(t):p,_=at5(t);return p
if __name__=='__main__':
    print('Q',Q,'O1',O1)
    for f in range(0,N5,19):
        t=f/24;c,g,l=cam5(f);p,_=at5(t);q,_=at5(t,14.35);print(f,'tren',p.round(1),'rodolfo',q.round(1),'cam',np.round(c,1),'lente',round(l,1),'mira',np.round(mira5(t),0))
