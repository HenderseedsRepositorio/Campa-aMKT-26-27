# vista rapida de EXR sueltos (con cielo) para revisar
from comp import *
import importlib
def main(tag,F,ex,geo,camf,rot,out):
    g=importlib.import_module(geo);o=[]
    for f in F:
        c=cam(*getattr(g,camf)(f));rgb,a,z=load(ROOT+f'fr/{tag}_{f:04d}.exr');W,H=540,960;d=rays(c,W,H);bg=sky(d,rot,1.).astype('f4');x=up(rgb,W,H).clip(0)+(1-up(a,W,H).clip(0,1)[...,None])*bg;o.append(final(bloom(x),ex,grano=0))
    Image.fromarray(np.concatenate(o,1)).save(S+out,quality=92)
if __name__=='__main__':a=sys.argv;main(a[1],[int(x) for x in a[2].split(',')],float(a[3]),a[4],a[5],float(a[6]),a[7] if len(a)>7 else 'v.jpg')
