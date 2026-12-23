# toma final: de la plaza, por arriba del hospital, al galpon con el cartel de frente al pueblo
import numpy as np,math
from scipy.interpolate import PchipInterpolator,CubicSpline
from geo4 import Curva,ease,autos_mov,faros
N7=192;GX,GY,GT=-1316.,764.,math.radians(45)
RG=np.array([[math.cos(GT),-math.sin(GT),0],[math.sin(GT),math.cos(GT),0],[0,0,1.]]);GO=np.array([GX,GY,0.])
def L2W(p):return np.asarray(p,float)@RG.T+GO
C4=Curva([L2W(p) for p in((76,-262,51),(66,-221,43.6),(55,-180,36),(43,-135,29.5),(28,-84,24.),(18,-45,20.5),(11.5,-12,20.),(6,18,24),(2,45,33),(-5,80,52),(-15,120,76),(-28,170,108))],5.)
_yl=(C4.X-GO)@RG   # avance local de cada punto del recorrido
_Y=np.interp([-221,-180,-135,-86,-14,37,84,132],_yl[:,1],C4.l);_d=CubicSpline([0,1,2,3,4.3,5.4,6.6,8.],_Y,bc_type='natural')
def d4(t):return float(_d(min(8.5,t))) if t>=0 else float(_d(0))+t*float(_d(0,1))
FAR=np.array([(x+(1 if x>10 else -1)*max(0,(-y-60))*.10,y,.42) for y in np.arange(-72,-17,5.) for x in(5.2,15.4)])   # farolitos del camino de entrada
def pos4(t):return C4.at(d4(t))[0]
_K=np.array([0,1.6,3.0,4.2,5.3,6.6,8.0]);_O=np.array([(66,-236,47),(48.5,-172,33),(30,-108,19.5),(17.5,-60,8.2),(11.0,-32,3.1),(9.3,-23.2,1.85),(9.0,-21.6,1.70)],float);_G=np.array([(40,-140,27),(28,-80,22),(18,-25,17),(12.5,0,11.),(11,0,9.4),(10.5,0,9.3),(10.4,0,9.7)],float)
_o=CubicSpline(_K,_O,bc_type=('natural','clamped'));_g=CubicSpline(_K,_G,bc_type=('natural','clamped'))
def cam4(fr):t=fr/24;return tuple(L2W(_o(t))),tuple(L2W(_g(t))),26.-1.5*ease((t-3)/2.5)
def gira4(t):return 6.*(1-ease(t/3)),6.
