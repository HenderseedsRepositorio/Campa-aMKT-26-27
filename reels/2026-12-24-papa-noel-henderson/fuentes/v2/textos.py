# textos en pantalla a 1080x1920. Tiempos en segundos del reel
import numpy as np,math,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/039252651263/scratchpad/data/';PAP=(250,245,232);AM=(255,190,66);W,H=1080,1920
def fuente(n,s,peso=None):
    f=ImageFont.truetype(D+n+'.ttf',s)
    if peso:
        try:f.set_variation_by_axes([peso])
        except Exception:pass
    return f
eO=lambda x:1-(1-min(1,max(0,x)))**3
seg=lambda t,a,b:min(1,max(0,(t-a)/(b-a)))
_c={}
def palabra(tx,f,s,col,ls=0,peso=None,rot=0,esc=1.):
    """parche RGBA (premultiplicado, float) con sombra; devuelve parche, ancho util y corrimientos"""
    k=(tx,f,s,col,ls,peso,rot)
    if k in _c:return _c[k]
    F=fuente(f,s,peso);w=sum(F.getlength(c)+ls for c in tx)-ls if ls else F.getlength(tx);m=int(s*.55)+24;h=int(s*1.7);im=Image.new('L',(int(w)+2*m,h+2*m),0);d=ImageDraw.Draw(im);x=m;base=m+int(s*1.25)
    if ls:
        for c in tx:d.text((x,base),c,font=F,fill=255,anchor='ls');x+=F.getlength(c)+ls
    else:d.text((x,base),tx,font=F,fill=255,anchor='ls')
    if rot:im=im.rotate(rot,resample=Image.BICUBIC,center=(im.width/2,base))
    a=np.asarray(im).astype('f4')/255;b1=cv2.GaussianBlur(a,(0,0),max(2.,s*.035));b2=cv2.GaussianBlur(a,(0,0),max(6.,s*.19));sh=1-(1-(b1*.62).clip(0,1))*(1-(b2*.72).clip(0,1));sh=np.roll(sh,int(s*.03),0);A=a+(1-a)*sh;C=np.array(col,'f4')/255*a[...,None]+np.array([3,7,22],'f4')/255*((1-a)*sh)[...,None];_c[k]=(np.dstack([C,A]),w,m,base);return _c[k]
def pega(o,P,x,y,al=1.,sc=1.):
    """o: imagen float 0-1. (x,y) = esquina del parche"""
    if al<=.003:return
    if abs(sc-1)>1e-3:h,w=P.shape[:2];cx,cy=x+w/2,y+h/2;P=cv2.resize(P,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR);x,y=cx-P.shape[1]/2,cy-P.shape[0]/2
    ix,iy=int(math.floor(x)),int(math.floor(y));fx,fy=x-ix,y-iy
    if fx>.01 or fy>.01:P=cv2.warpAffine(np.pad(P,((0,1),(0,1),(0,0))),np.float32([[1,0,fx],[0,1,fy]]),(P.shape[1]+1,P.shape[0]+1),flags=cv2.INTER_LINEAR)
    x0,y0,x1,y1=max(0,ix),max(0,iy),min(o.shape[1],ix+P.shape[1]),min(o.shape[0],iy+P.shape[0])
    if x1<=x0 or y1<=y0:return
    p=P[y0-iy:y1-iy,x0-ix:x1-ix]*al;o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-p[...,3:])+p[...,:3]
def renglon(o,t,palabras,y,s,ti,to,f='Anton',ls=1,peso=None,dt=.07,dur=.42,alza=46,rot=0,sal=.28,golpe=0):
    """palabras: [(texto,color)] centradas; entran de a una. y = linea de base"""
    F=fuente(f,s,peso);sp=F.getlength(' ')+ls+(s*.02);L=[palabra(tx,f,s,c,ls,peso,rot) for tx,c in palabras];tw=sum(l[1] for l in L)+sp*(len(L)-1);x=W/2-tw/2;q=1-seg(t,to-sal,to)
    for i,(P,w,m,b) in enumerate(L):
        u=seg(t,ti+i*dt,ti+i*dt+dur);e=eO(u)
        if u>0 and q>0:pega(o,P,x-m,y-b+(1-e)*alza-(1-q)*14,min(1,u*2.2)*q,1+golpe*(1-e))
        x+=w+sp
def franja(o,y0,y1,a):
    """oscurece apenas detras del texto"""
    if a<=.003:return
    y=np.arange(int(y0),int(y1));q=np.sin(np.pi*(y-y0)/(y1-y0))**1.2*a;s=o[int(y0):int(y1)];s*=(1-q)[:,None,None];s+=np.array([3,7,22],'f4')/255*q[:,None,None]
_lg=None
def logo(o,cx,cy,w,al):
    global _lg
    if al<=.003:return
    if _lg is None:
        im=Image.open('/home/user/Campa-aMKT-26-27/docs/assets/logo-hs-blanco.png').convert('RGBA');h=int(w*im.height/im.width);im=im.resize((w,h),Image.LANCZOS);a=np.asarray(im).astype('f4')/255;m=60;a=np.pad(a,((m,m),(m,m),(0,0)));A=a[...,3];sh=(cv2.GaussianBlur(A,(0,0),16)*.75).clip(0,1);C=a[...,:3]*A[...,None]+np.array([3,7,22],'f4')/255*((1-A)*sh)[...,None];_lg=np.dstack([C,A+(1-A)*sh])
    pega(o,_lg,cx-_lg.shape[1]/2,cy-_lg.shape[0]/2,al)
def textos(o,t,C):
    """C: cortes b,c,d,e (inicio de cada toma) y fin"""
    w=lambda s,hl=():[(q.replace('_',' '),AM if q in hl else PAP) for q in s.split()]
    b,d,e,h,fin=C['b'],C['d'],C['e'],C['h'],C['fin']
    a=lambda x,y:min(seg(t,x,x+.4),1-seg(t,y-.3,y))
    if t<b:franja(o,215,640,.26*a(0,b-1.0));renglon(o,t,w('¿VISTE ESO EN EL'),408,116,.02,b-1.0,dt=.05);renglon(o,t,w('CIELO DE HENDERSON?',('HENDERSON?',)),552,116,.20,b-.96,dt=.06)
    x,y=b+.45,d+.02
    if x-.1<t<y:franja(o,205,610,.30*a(x,y));renglon(o,t,w('PASÓ POR ARRIBA DE'),388,98,x,y);renglon(o,t,w('LOS QUE ESTÁN TRILLANDO',('TRILLANDO',)),512,98,x+.22,y)
    x,y=d+.55,d+5.2
    if x-.1<t<y:franja(o,205,610,.26*a(x,y));renglon(o,t,w('Y AHÍ ABAJO,'),388,116,x,y,dt=.10);renglon(o,t,w('HENDERSON',('HENDERSON',)),556,150,x+.30,y,ls=2)
    x,y=C['g']+.3,e-1.3
    if x-.1<t<y:franja(o,205,640,.30*a(x,y));renglon(o,t,w('Y DESPACITO, POR'),402,116,x,y,dt=.10);renglon(o,t,w('ARRIBA DE TU CASA',('TU','CASA')),546,116,x+.38,y,dt=.10)
    x,y=e+.45,e+2.95
    if x-.1<t<y:franja(o,1150,1500,.22*a(x,y));renglon(o,t,w('HASTA QUE BAJÓ'),1290,112,x,y,dt=.08);renglon(o,t,w('EN LA PLAZA',('PLAZA',)),1428,112,x+.26,y,dt=.08)
    x,y=e+5.7,h-.05
    if x-.1<t<y:franja(o,170,760,.34*a(x,y));renglon(o,t,w('FELIZ NAVIDAD,'),382,112,x,y,dt=.12);renglon(o,t,w('HENDERSON',('HENDERSON',)),590,200,x+.32,y,ls=3,dur=.55,golpe=.10,alza=30)
    x,y=h+.12,h+2.45
    if x-.1<t<y:franja(o,205,640,.30*a(x,y));renglon(o,t,w('Y SE FUE,'),402,116,x,y,dt=.09);renglon(o,t,w('PASANDO POR EL GALPÓN',('GALPÓN',)),540,104,x+.26,y,dt=.07)
    x=h+4.2
    if t>x-.1:
        franja(o,205,640,.30*seg(t,x,x+.5));renglon(o,t,w('MANDÁSELO AL QUE',('MANDÁSELO',)),402,112,x,99,dt=.09);renglon(o,t,w('ESTE AÑO NO PUDO VENIR'),540,100,x+.3,99,dt=.07);l=eO(seg(t,x+1.,x+1.5))
        for k,tx in enumerate(('Mapa: © OpenStreetMap · Overture','Copernicus · Meta/WRI')):P,wd,m,bs=palabra(tx,'DMMono',23,(226,232,246),0);pega(o,P,540-wd/2-m,1690+k*34-bs,l*.9)
    return o
if __name__=='__main__':
    C=dict(b=4.10,c=7.10,d=12.52,e=20.18,fin=30.4);R=[]
    for im,t in(('v1_0.png',.9),('v4.png',9.),('v3.png',14.5)):
        q=Image.open('/tmp/claude-0/s/039252651263/scratchpad/b3d/'+im).convert('RGB')
        if q.width>q.height:q=q.crop((0,0,int(q.height*9/16),q.height))
        o=np.asarray(q.resize((W,H),Image.LANCZOS)).astype('f4')/255;textos(o,t,C);R.append(cv2.resize((o.clip(0,1)*255).astype('u1'),(450,800),interpolation=cv2.INTER_AREA))
    q=Image.open('/tmp/claude-0/s/039252651263/scratchpad/b3d/v5.jpg').crop((0,0,450,800));o=np.asarray(q.resize((W,H),Image.LANCZOS)).astype('f4')/255;textos(o,21.6,C);R.append(cv2.resize((o.clip(0,1)*255).astype('u1'),(450,800),interpolation=cv2.INTER_AREA));Image.fromarray(np.concatenate(R,1)).save('/tmp/claude-0/s/039252651263/scratchpad/b3d/v.jpg',quality=92)
