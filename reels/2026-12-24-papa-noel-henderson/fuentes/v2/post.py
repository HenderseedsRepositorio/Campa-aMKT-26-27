import numpy as np,os,subprocess,math,sys
import OpenEXR,PyOpenColorIO as OCIO
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,zoom,map_coordinates as mc
S='/tmp/claude-0/s/039252651263/scratchpad/b3d/';ROOT='/tmp/claude-0/s/039252651263/scratchpad/'
def rexr(p):
    with OpenEXR.File(p) as f:
        o={}
        for P in f.parts:
            for k,c in P.channels.items():o[k]=np.asarray(c.pixels)
        return o
def wexr(p,a):
    OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':a.astype('f2')}).write(p)
_sky=None
def sky(d,rot=0,st=1):
    """d (...,3) direccion mundo -> radiancia de dusk.exr. rot en grados, misma convencion que world()"""
    global _sky
    if _sky is None:
        import sky as SK;_sky=SK.sky()
    r=math.radians(rot);x=d[...,0]*math.cos(r)-d[...,1]*math.sin(r);y=d[...,0]*math.sin(r)+d[...,1]*math.cos(r);z=d[...,2];H,W=_sky.shape[:2];u=(.5-np.arctan2(y,x)/(2*np.pi))%1  # equirect de Blender
    v=np.arccos(np.clip(z,-1,1))/np.pi;o=np.stack([mc(_sky[...,k],[np.clip(v*H-.5,0,H-1),(u*W-.5)%W],order=1,mode='grid-wrap') for k in range(3)],-1);return o*st
def cam(loc,tgt,lens,roll=0):
    f=np.array(tgt,float)-np.array(loc,float);f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f);c,s=math.cos(roll),math.sin(roll);r,u=r*c+u*s,u*c-r*s;return dict(o=np.array(loc,float),r=r,u=u,f=f,t=18/lens)
def rays(c,W,H):
    x=((np.arange(W)+.5)/W*2-1)*c['t']*W/H;y=(1-(np.arange(H)+.5)/H*2)*c['t'];X,Y=np.meshgrid(x,y);d=c['f']+X[...,None]*c['r']+Y[...,None]*c['u'];return d/np.linalg.norm(d,axis=2,keepdims=True)
_cpu={}
def view(a,exp=0,look='AgX - Medium High Contrast'):
    """lineal -> sRGB de pantalla con AgX de Blender"""
    if look not in _cpu:
        c=OCIO.Config.CreateFromFile(ROOT+'bl/lib/python3.13/site-packages/bpy/5.2/datafiles/colormanagement/config.ocio');t=OCIO.LookTransform(src='Linear Rec.709',dst='Linear Rec.709',looks=look);dv=OCIO.DisplayViewTransform(src='Linear Rec.709',display='sRGB',view='AgX');g=OCIO.LegacyViewingPipeline() if False else None
        vp=OCIO.GroupTransform([t,dv]) if look else dv;_cpu[look]=c.getProcessor(vp).getDefaultCPUProcessor()
    b=(np.maximum(a,0)*2**exp).astype('f4').copy();s=b.shape;b=np.ascontiguousarray(b.reshape(-1,3));_cpu[look].applyRGB(b);return b.reshape(s).clip(0,1)
def nubes(name,luz,capas,frames,paso=(.03,3)):
    """frames: lista (W,H,cam,off,zfile|None,out)"""
    p=ROOT+f'nub/{name}.txt';L=['luz '+' '.join(f'{x:.6g}' for x in luz),'paso '+' '.join(map(str,paso)),'capas0']+['capa '+' '.join(f'{x:.6g}' for x in c) for c in capas]
    for W,H,c,off,z,o in frames:L.append(f"cuadro {W} {H} "+' '.join(f'{x:.7g}' for x in [*c['o'],*c['r'],*c['u'],*c['f'],c['t'],*off])+f" {z or '-'} {o}")
    open(p,'w').write('\n'.join(L)+'\n');subprocess.run([ROOT+'nub/nubes',p],check=True,stdout=subprocess.DEVNULL)
def rnub(p,W,H):return np.fromfile(p,'f4').reshape(H,W,8)
