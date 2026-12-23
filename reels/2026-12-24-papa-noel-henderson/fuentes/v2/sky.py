# cielo de "hora azul" propio: equirectangular HDR. azimut 0 = +X (rumbo del vuelo en los modelos)
import numpy as np,sys
def sky(w=2048,az0=0.,moon=None,stars=True,k=1.):
    h=w//2;v,u=np.mgrid[0:h,0:w].astype('f4');el=(0.5-(v+.5)/h)*np.pi;az=(u+.5)/w*2*np.pi-np.pi
    e=np.degrees(el);d=np.cos(az-az0)*.5+.5  # 1 hacia el poniente
    def ramp(e,st):
        x=np.array([s[0] for s in st]);c=np.array([s[1] for s in st],'f4');return np.stack([np.interp(e,x,c[:,i]) for i in range(3)],-1)
    W=ramp(e,[(-1,(1.05,.36,.10)),(1.5,(1.15,.46,.15)),(4,(1.0,.50,.22)),(8,(.62,.42,.32)),(13,(.34,.34,.40)),(22,(.17,.23,.40)),(40,(.075,.125,.29)),(90,(.040,.070,.19))])
    A=ramp(e,[(-1,(.060,.085,.15)),(3,(.075,.10,.18)),(6,(.13,.125,.22)),(10,(.165,.14,.25)),(16,(.12,.135,.27)),(28,(.075,.11,.26)),(50,(.05,.085,.22)),(90,(.040,.070,.19))])
    t=(d**2.2)[...,None];c=A*(1-t)+W*t
    g=np.clip(-e/3,0,1)[...,None];c=c*(1-g)+np.array([.035,.036,.036],'f4')*g*(1+0*c)
    return (c*k).astype('f4')
if __name__=='__main__':
    import bpy
    S='/tmp/claude-0/s/039252651263/scratchpad/b3d/tex/'
    a=sky();h,w,_=a.shape;im=bpy.data.images.new('sky',w,h,float_buffer=True);im.colorspace_settings.name='Linear Rec.709'
    b=np.ones((h,w,4),'f4');b[...,:3]=a[::-1];im.pixels.foreach_set(b.ravel());im.filepath_raw=S+'dusk.exr';im.file_format='OPEN_EXR';im.save();print('ok',a.max())
