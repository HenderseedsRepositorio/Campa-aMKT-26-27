# toma 2: sobre la trilla, rumbo al pueblo
import numpy as np,math
from geo4 import Curva,ease
N2=80;FX,FY=-2050.,-640.;AH=math.radians(52.);UH=np.array([math.cos(AH),math.sin(AH)]);LH=np.array([-UH[1],UH[0]])   # rumbo de las maquinas y su izquierda
def F2W(u,l,z=0.):p=np.array([FX,FY])+UH*u+LH*l;return np.array([p[0],p[1],z])
VM=1.9;MAQ=[('c',16.,0.),('c',2.,-9.1),('t',2.6,6.9)]   # tipo, avance, corrimiento (izquierda +); la tolva va al lado de la primera
def maq(i,t):k,u,l=MAQ[i];return F2W(u+VM*t+(13.4 if k=='t' else 0.),l),AH
AT=math.radians(31.);DT=np.array([math.cos(AT),math.sin(AT),0]);V2=16.5
_c=F2W(10,-3.5);_p=[]
for s,z in((-150,52),(-110,43.5),(-75,34),(-45,26),(-18,20.5),(10,18),(40,19),(75,23),(120,30)):
    q=_c+DT*s+np.array([-DT[1],DT[0],0])*(7.*math.sin((s+60)/62.));q[2]=z;_p.append(q)
C2=Curva(_p,6.);S2=97.
def path2(t):return C2.path(S2+V2*t)
def pos2(t):return C2.at(S2+V2*t)[0]
def cam2(fr):
    t=fr/24;e=ease(fr/(N2-1));p,_=C2.at(S2+V2*t);h=DT;l=np.array([-DT[1],DT[0],0]);o=h*(-12.8-3.4*e)+l*(-4.6+1.2*e)+np.array([0,0,5.6+2.4*e]);g=p+h*(17.+3*e)+l*(1.8-1.*e)+np.array([0,0,-3.0-3.4*e]);return tuple(p+o),tuple(g),28.
if __name__=='__main__':
    for f in(0,26,53,79):
        t=f/24;c,g,le=cam2(f);print(f,'tren',pos2(t).round(1),'cam',np.round(c,1),'maq',[np.round(maq(i,t)[0],0)[:2].tolist() for i in range(3)],'dist',[round(float(np.linalg.norm(maq(i,t)[0]-np.array(c)))) for i in range(3)])
