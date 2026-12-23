# llegada desde lejos: mismos cuadros que s3 pero antes del 0 (engancha sin corte). s3a.py W H spp ini:fin [seguir]
from s3 import *
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=escena();K=Coches();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        out=S+f'../fr/s3a_{f:04d}.exr'
        if len(a)>5 and os.path.exists(out):continue
        t=(f-NA)/24.;setup(W,H,spp,film=True);K.set(t);T.set(t+2.1,path3(t),yaw=-6,nod=8);camera(*cam3(f-NA));t0=time.time();exr(out);print('>>>',f,round(time.time()-t0,1),flush=True)
