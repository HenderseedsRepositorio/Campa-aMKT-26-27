# control de movimiento: tira de recortes y estabilidad entre cuadros
import sys,numpy as np,cv2
from post import rexr
from PIL import Image
S='/tmp/claude-0/s/039252651263/scratchpad/'
def L(t,f):
    e=rexr(f'{S}fr/{t}_{f:04d}.exr');q=next(v for k,v in e.items() if k.endswith('Combined')).astype('f4');return q
def tm(x):return (np.clip(1-np.exp(-x[...,:3]*1.6),0,1)**(1/2.2)*255).astype('u1')
if __name__=='__main__':
    t=sys.argv[1];F=[int(x) for x in sys.argv[2].split(',')];x0,y0,x1,y1=[float(v) for v in sys.argv[3].split(',')];o=[]
    for f in F:q=L(t,f);h,w=q.shape[:2];o.append(cv2.resize(tm(q[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]),None,fx=float(sys.argv[4]),fy=float(sys.argv[4]),interpolation=cv2.INTER_AREA))
    n=int(sys.argv[5]) if len(sys.argv)>5 else len(o);R=[np.concatenate(o[i:i+n]+[np.zeros_like(o[0])]*(n-len(o[i:i+n])),1) for i in range(0,len(o),n)];Image.fromarray(np.concatenate(R,0)).save(S+'b3d/v.jpg',quality=90)
