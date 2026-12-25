# cierre: el trineo pasa por delante del galpon, la camara lo acompana de costado, y sigue de largo hacia la luna
import numpy as np,math
from scipy.interpolate import CubicSpline
from geo4 import Curva,ease
from geo7 import GX,GY,GT,RG,GO,L2W,FAR
N8=228
_T=np.array([0,1.6,3.2,4.6,5.8,7.2,9.5])
_P=[(-36,-10,14.2),(-21,-10,12.9),(-6,-10,12.2),(7.5,-10,12.4),(20,-6.5,15.2),(33,8,23),(46,50,45)]
C4=Curva([L2W(p) for p in [(-66,-11,18)]+_P+[(58,90,64)]],5.)
_l=[float(C4.l[np.argmin(((C4.X-L2W(p))**2).sum(1))]) for p in _P]
_d=CubicSpline(_T,_l,bc_type='natural')
def d4(t):return float(_d(min(9.8,t))) if t>=0 else float(_d(0))+t*float(_d(0,1))
def pos4(t):return C4.at(d4(t))[0]
_O=np.array([(-29,-40,9.5),(-16.5,-38,7.4),(-3,-36.5,5.8),(8.5,-36,5.1),(14.5,-36.3,5.2),(18,-36.8,5.6),(20,-37.2,6.2)],float)
_G=np.array([(-30.5,-8,10.5),(-17.5,-6,9.6),(-3.5,-4,9.2),(9.0,-3,9.6),(17.5,1,13.2),(33,24,24.5),(47,62,41)],float)
_o=CubicSpline(_T,_O,bc_type=('natural','clamped'));_g=CubicSpline(_T,_G,bc_type='natural')
def cam4(fr):t=fr/24;return tuple(L2W(_o(t))),tuple(L2W(_g(t))),26.
def gira4(t):return 0.,0.
