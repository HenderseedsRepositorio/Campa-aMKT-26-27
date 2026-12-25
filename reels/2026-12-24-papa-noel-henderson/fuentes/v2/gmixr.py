# junta la toma 5 con la pasada de gente: borra la gente vieja (rellena con el fondo) y pone la de ropa fija
import cv2,numpy as np
from comp import *
def gmix(f):
    rgb,a,z=load(ROOT+f'fr/s5r_{f:04d}.exr');g,ga,gz=load(ROOT+f'fr/s5g_{f:04d}.exr');g=np.maximum(g,0);ga=ga.clip(0,1)
    m=ga>.004
    if not m.any():return rgb,a,z
    k=cv2.dilate(m.astype('u1'),np.ones((5,5),'u1'))   # borde donde quedo color viejo
    fo=np.dstack([rgb,a]).astype('f4');w=1-k.astype('f4');ac=np.zeros_like(fo);pw=np.zeros_like(w)
    for s in(1.5,4,12):   # relleno por promedio de vecinos sin gente, de fino a grueso
        b=cv2.GaussianBlur(fo*w[...,None],(0,0),s);q=cv2.GaussianBlur(w,(0,0),s);u=(pw<.02)&(q>.02);ac[u]=(b/np.maximum(q,1e-6)[...,None])[u];pw[u]=1

    fo=np.where(k[...,None]>0,ac,fo);o=fo*(1-ga[...,None])+np.dstack([g,ga]);return o[...,:3],o[...,3],z
