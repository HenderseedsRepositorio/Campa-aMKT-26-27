# talla dorada del costado del trineo: volutas, hojas de acanto, filetes y la espiga de Henderseeds. Salida: mascara (oro) + altura (relieve)
import numpy as np,math
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from scipy.interpolate import splprep,splev
S='/tmp/claude-0/s/039252651263/scratchpad/b3d/'
X0,X1,Z0,Z1=-1.8,1.8,.3,1.9;PX=1700;W=int((X1-X0)*PX);H=int((Z1-Z0)*PX)
TOP=[(-1.62,1.60),(-1.54,1.69),(-1.40,1.70),(-1.20,1.59),(-.95,1.40),(-.65,1.21),(-.35,1.07),(0,.95),(.35,.875),(.65,.87),(.92,.96),(1.14,1.14),(1.32,1.38),(1.46,1.60),(1.62,1.72)]
BOT=[(-1.62,1.60),(-1.61,1.42),(-1.54,1.18),(-1.42,.94),(-1.24,.72),(-.98,.56),(-.62,.475),(0,.44),(.5,.45),(.84,.53),(1.09,.70),(1.27,.95),(1.41,1.25),(1.51,1.51),(1.62,1.72)]
def sp(p,n=400,k=3):
    p=np.array(p,float);t,_=splprep(p.T,s=0,k=min(k,len(p)-1));return np.array(splev(np.linspace(0,1,n),t)).T
def q(p):return [((x-X0)*PX,(Z1-z)*PX) for x,z in p]
def ribbon(P,w):
    P=np.asarray(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;N=np.stack([-T[:,1],T[:,0]],1);w=np.asarray(w)[:,None]/2
    return np.vstack([P+N*w,(P-N*w)[::-1]])
def leaf(b,a,l,wd,curl):
    """hoja: base, angulo, largo, ancho, curvatura"""
    t=np.linspace(0,1,40);an=a+curl*t**1.4;P=np.array(b)+np.cumsum(np.stack([np.cos(an),np.sin(an)],1)*l/40,0);w=wd*np.sin(np.pi*t**.62)**.9*(1-t*.25)+.0015
    return ribbon(P,w),P
def scroll(p0,ctrl,c,r0,turns,sgn,w0,w1):
    """tallo que sale de p0, pasa por ctrl y termina en espiral alrededor de c"""
    n=260;th=np.linspace(0,turns*2*math.pi,n);a0=math.atan2(ctrl[-1][1]-c[1],ctrl[-1][0]-c[0]);r=r0*np.exp(-th*.21)
    E=np.stack([c[0]+r*np.cos(a0+sgn*th),c[1]+r*np.sin(a0+sgn*th)],1)
    P=sp([p0,*ctrl[:-1],*E[0:60:20]],160)
    P=np.vstack([P[:-1],E[41:]]);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,d[-1],420);P=np.stack([np.interp(u,d,P[:,i]) for i in(0,1)],1);t=u/d[-1]
    w=w0*(.35+.65*np.sin(np.pi*np.clip(t*1.15,0,1))**.8)*(1-t)+w1*t;return P,w
parts=[]   # poligonos (cada uno con relieve propio)
def add(poly):parts.append(poly)
def acanto(P,w,n,l,wd,s0=.12,s1=.62,sides=(1,-1)):
    T=np.gradient(P,axis=0);an=np.arctan2(T[:,1],T[:,0])
    for i,t in enumerate(np.linspace(s0,s1,n)):
        k=int(t*(len(P)-1));s=sides[i%len(sides)];f=math.sin(math.pi*(i+1)/(n+1))**.5
        b=P[k]+np.array([-math.sin(an[k]),math.cos(an[k])])*s*w[k]*.3
        add(leaf(b,an[k]+s*.55,l*(.6+.4*f),wd*(.7+.3*f),s*1.25)[0])
def rosette(c,r,n=8):
    for i in range(n):
        a=i/n*2*math.pi;add(leaf((c[0]+math.cos(a)*r*.22,c[1]+math.sin(a)*r*.22),a,r*.8,r*.5,.0)[0])
    a=np.linspace(0,2*np.pi,60);add(np.stack([c[0]+np.cos(a)*r*.24,c[1]+np.sin(a)*r*.24],1))
def eje():
    top,bot=sp(TOP),sp(BOT);pan=np.vstack([top,bot[::-1]]);K=200;w,h=int((X1-X0)*K),int((Z1-Z0)*K)
    im=Image.new('L',(w,h),0);ImageDraw.Draw(im).polygon([((x-X0)*K,(Z1-z)*K) for x,z in pan],fill=255);d=edt(np.asarray(im)>0)/K
    # cresta de la distancia al borde: linea media del panel
    pts=[]
    for i in range(int((-1.44-X0)*K),int((1.30-X0)*K)):
        j=int(np.argmax(d[:,i]));pts.append((X0+i/K,Z1-j/K,d[j,i]))
    P=np.array(pts);k=np.ones(9)/9
    for c in(1,2):P[:,c]=np.convolve(np.pad(P[:,c],4,'edge'),k,'valid')
    return P
def fan(b,a,l,w,s,n=4):
    """hoja de acanto compuesta: gajos en abanico con punta enrulada"""
    for i in range(n-1,-1,-1):
        t=i/(n-1);add(leaf(b,a+s*(.95*t-.12),l*(1-.42*t),w*(1-.25*t),s*(1.0+.7*t))[0])
def bay(c,R,t0,side,w0,ros=True,lf=1.0):
    """una bahia del roleo: medio circulo que sigue la onda + espiral que entra. t0=angulo de entrada, side=+1 la onda pasa a la izquierda del avance"""
    a=np.linspace(0,math.pi,70);on=t0-side*a;arc=np.stack([c[0]+R*np.cos(on),c[1]+R*np.sin(on)],1)
    th=np.linspace(0,2.35*2*math.pi,300);r=R*np.exp(-th*.158);sa=t0+side*th;spi=np.stack([c[0]+r*np.cos(sa),c[1]+r*np.sin(sa)],1)
    t=th/th[-1];ws=w0*(.75+.45*np.sin(np.pi*np.clip(t*1.6,0,1)))*(1-t)**.75+w0*.20
    wa=w0*(.80+.35*np.sin(a));add(ribbon(arc,wa));add(ribbon(spi,ws))
    # hojas: por fuera de la onda y dentro de la espiral
    for f,k in((.20,.8),(.50,1.0),(.80,.8)):
        i=int(f*69);an=on[i]-side*math.pi/2;b=arc[i]+np.array([math.cos(on[i]),math.sin(on[i])])*wa[i]*.35;fan(b,an+side*.45,R*.50*k*lf,R*.20*k*lf,side,3)
    for f,k in((.075,1.0),(.155,.95),(.235,.85),(.32,.72),(.41,.55)):
        i=int(f*299);an=sa[i]+side*math.pi/2;b=spi[i]+np.array([math.cos(sa[i]),math.sin(sa[i])])*ws[i]*.3;fan(b,an-side*.55,R*.42*k,R*.17*k,-side,3)
    if ros:
        rosette(c,R*.20,8)
    return arc[-1],on[-1]
def roleo(P,x0,dirx,alpha,n,side0,w):
    i=int(np.argmin(abs(P[:,0]-x0)));Rof=lambda i:alpha*(P[i,2]-.066);R=Rof(i);cs=[]
    # primer centro a distancia R del arranque
    j=i
    start=P[i,:2]
    while 0<j<len(P)-1 and np.linalg.norm(P[j,:2]-start)<Rof(j):j+=dirx
    cs.append((P[j,:2],Rof(j)))
    while len(cs)<n:
        c,r=cs[-1];k=j
        while 0<k<len(P)-1 and np.linalg.norm(P[k,:2]-c)<r+Rof(k):k+=dirx
        if k in(0,len(P)-1) or Rof(k)<.018:break
        cs.append((P[k,:2],Rof(k)));j=k
    side=side0;prev=start
    for q,(c,r) in enumerate(cs):
        t0=math.atan2(prev[1]-c[1],prev[0]-c[0]);bay(c,r,t0,side,w*r/.2,r>.05,1.0 if r>.07 else .8);nx=cs[q+1][0] if q+1<len(cs) else 2*np.array(c)-np.array(prev);u=(np.array(nx)-c);u/=np.linalg.norm(u);prev=np.array(c)+u*r;side=-side
    # remate: tres hojas en la punta
    c,r=cs[-1];a=math.atan2(prev[1]-c[1],prev[0]-c[0]);
    for s in(1,-1):fan(prev,a+s*.25,r*1.0,r*.34,s,3)
    add(leaf(prev,a,r*1.35,r*.36,0)[0])
def compose():
    P=eje();roleo(P,-.185,-1,.80,6,1,.030);roleo(P,.150,1,.84,7,-1,.030)
    # moldura alrededor de la espiga
    for s in(1,-1):
        for k in(0,1):fan((-.02+s*.135,.665+(.01 if k else -.01)),(0 if s>0 else math.pi)+s*(1.25 if k else -1.25),.14,.045,(-s if k else s),3)
def main():
    compose();SS=1
    top,bot=sp(TOP),sp(BOT);pan=np.vstack([top,bot[::-1]])
    im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon(q(pan),fill=255);d=edt(np.asarray(im)>0)/PX
    h=np.zeros((H,W),'f4');m=np.zeros((H,W),'f4')
    def relief(mask,amp,rad):
        d2=edt(mask)/PX;t=np.clip(d2/rad,0,1);return amp*np.sqrt(np.clip(1-(1-t)**2,0,1))
    for p in parts:
        P=np.array(q(p));lo=np.maximum(np.floor(P.min(0)).astype(int)-4,0);hi=np.minimum(np.ceil(P.max(0)).astype(int)+4,[W,H]);w_,h_=hi-lo
        if w_<3 or h_<3:continue
        t=Image.new('L',(int(w_)*2,int(h_)*2),0);ImageDraw.Draw(t).polygon([tuple((a-lo)*2) for a in P],fill=255);t=np.asarray(t.resize((int(w_),int(h_)),Image.BOX)).astype('f4')/255
        r=relief(t>.5,.0065,.012);sl=(slice(lo[1],hi[1]),slice(lo[0],hi[0]));new=r>.0002
        # la hoja de arriba tapa a la de abajo con un surco
        h[sl]=np.where(new,np.maximum(h[sl]*.35,r)+.0008,h[sl]);m[sl]=np.maximum(m[sl],t)
    # espiga
    L=Image.open('/home/user/Campa-aMKT-26-27/brand/logo/henderseeds-navy-fondo-blanco.png').convert('RGBA');A=np.asarray(L).astype('f4');am=(A[...,3]>128)&(A[...,0]>180)&(A[...,2]<140);ys,xs=np.where(am);e=am[ys.min():ys.max()+1,xs.min():xs.max()+1]
    hh=.285;hp=int(hh*PX);wp=int(hp*e.shape[1]/e.shape[0]);e=np.asarray(Image.fromarray((e*255).astype('u1')).resize((wp,hp),Image.LANCZOS)).astype('f4')/255
    cx,cz=int((-.02-X0)*PX),int((Z1-.672)*PX);sl=(slice(cz-hp//2,cz-hp//2+hp),slice(cx-wp//2,cx-wp//2+wp));h[sl]=np.maximum(h[sl],relief(e>.5,.009,.02));m[sl]=np.maximum(m[sl],e)
    # filetes
    for a,b,k in((.040,.0475,.0032),(.056,.0585,.0015)):
        t=np.clip(np.minimum(d-a,b-d)*PX+.5,0,1);m=np.maximum(m,t);h=np.maximum(h,t*k)
    m*=(d>0);h=gf(h,1.0)
    cav=np.clip((gf(h,9)-h)/.0022,0,1);Image.fromarray((cav*255).astype('u1')).save(S+'tex/orn_c.png');Image.fromarray((m*255).clip(0,255).astype('u1')).save(S+'tex/orn_m.png');Image.fromarray((h/.011*65535).clip(0,65535).astype('u2')).save(S+'tex/orn_h.png')
    v=np.zeros((H,W,3),'f4')+np.array([.45,.02,.03]);gy,gx=np.gradient(h*PX);sh=np.clip(.75-gx*1.2-gy*1.2,0,1.5);v=v*(1-m[...,None])+m[...,None]*np.array([.95,.7,.28])*sh[...,None];v[d<=0]=.1
    Image.fromarray((v.clip(0,1)*255).astype('u1')).resize((W//4,H//4),Image.LANCZOS).save(S+'orn.jpg')
def main2():
    """tablero trasero: y en [-.7,.7], s en [0,1.4] desde la punta hacia abajo"""
    global X0,X1,Z0,Z1,W,H
    parts.clear();X0,X1,Z0,Z1=-.7,.7,0,1.4;W=H=2400;K=W/1.4
    def yb(s):return np.interp(s,[0,.12,.3,.6,1.0,1.4],[.60,.565,.51,.475,.48,.49])
    # espiga al centro, roleos simetricos (se dibuja un lado y se espeja)
    P=np.array([(.17,.0)])
    c0=(.0,.52)
    cs=[((.285,.50),.128),((.300,.79),.112),((.330,.215),.098)]
    bay(cs[0][0],cs[0][1],math.pi*1.02,-1,.026);bay(cs[1][0],cs[1][1],math.pi*.62,1,.023);bay(cs[2][0],cs[2][1],-math.pi*.62,-1,.021)
    fan((.12,.93),-.35,.20,.05,-1,4);fan((.13,.10),.35,.18,.045,1,4)
    q0=list(parts);parts[:]=q0+[p*np.array([-1,1]) for p in q0]
    # corona de laurel alrededor de la espiga
    for sd in(1,-1):
        a=np.linspace(-1.25,1.25,60);ar=np.stack([sd*.135*np.cos(a),.50+.19*np.sin(a)],1);add(ribbon(ar,np.full(60,.0065)))
        for i in range(9):
            t=-1.15+i*.29;b=np.array([sd*.135*math.cos(t),.50+.19*math.sin(t)]);T=np.array([-sd*.135*math.sin(t),.19*math.cos(t)]);an=math.atan2(T[1],T[0])
            for k in(1,-1):add(leaf(b,an+k*.55,.062,.021,-k*.5)[0])
    h=np.zeros((H,W),'f4');m=np.zeros((H,W),'f4')
    def Q(p):return [((x-X0)*K,(s_)*K) for x,s_ in p]
    def relief(mask,amp,rad):
        d2=edt(mask)/K;t=np.clip(d2/rad,0,1);return amp*np.sqrt(np.clip(1-(1-t)**2,0,1))
    for p in parts:
        P=np.array(Q(p));lo=np.maximum(np.floor(P.min(0)).astype(int)-4,0);hi=np.minimum(np.ceil(P.max(0)).astype(int)+4,[W,H]);w_,h_=hi-lo
        if w_<3 or h_<3:continue
        t=Image.new('L',(int(w_)*2,int(h_)*2),0);ImageDraw.Draw(t).polygon([tuple((a-lo)*2) for a in P],fill=255);t=np.asarray(t.resize((int(w_),int(h_)),Image.BOX)).astype('f4')/255
        r=relief(t>.5,.0065,.012);sl=(slice(lo[1],hi[1]),slice(lo[0],hi[0]));new=r>.0002;h[sl]=np.where(new,np.maximum(h[sl]*.35,r)+.0008,h[sl]);m[sl]=np.maximum(m[sl],t)
    L=Image.open('/home/user/Campa-aMKT-26-27/brand/logo/henderseeds-navy-fondo-blanco.png').convert('RGBA');A=np.asarray(L).astype('f4');am=(A[...,3]>128)&(A[...,0]>180)&(A[...,2]<140);ys,xs=np.where(am);e=am[ys.min():ys.max()+1,xs.min():xs.max()+1]
    hp=int(.27*K);wp=int(hp*e.shape[1]/e.shape[0]);e=np.asarray(Image.fromarray((e*255).astype('u1')).resize((wp,hp),Image.LANCZOS)).astype('f4')/255
    cx,cz=W//2,int(.50*K);sl=(slice(cz-hp//2,cz-hp//2+hp),slice(cx-wp//2,cx-wp//2+wp));h[sl]=np.maximum(h[sl],relief(e>.5,.009,.02));m[sl]=np.maximum(m[sl],e)
    yy,xx=np.mgrid[0:H,0:W].astype('f4');ss=yy/K;d=np.minimum(yb(ss)-np.abs(xx/K-.7),np.minimum(ss-.03,1.12-ss))
    for a,b,k in((.040,.0475,.0032),(.056,.0585,.0015)):
        t=np.clip(np.minimum(d-a,b-d)*K+.5,0,1);m=np.maximum(m,t);h=np.maximum(h,t*k)
    h=gf(h,1.0);cav=np.clip((gf(h,9)-h)/.0022,0,1)
    # la imagen de Blender tiene v=0 abajo y aca s=0 es la punta: se guarda dada vuelta
    for n_,a in(('c',(cav*255).astype('u1')),('m',(m*255).clip(0,255).astype('u1')),('h',(h/.011*65535).clip(0,65535).astype('u2'))):Image.fromarray(a[::-1].copy()).save(S+f'tex/orn2_{n_}.png')
    v=np.zeros((H,W,3),'f4')+np.array([.45,.02,.03]);gy,gx=np.gradient(h*K);sh=np.clip(.75-gx*1.2-gy*1.2,0,1.5);v=v*(1-m[...,None])+m[...,None]*np.array([.95,.7,.28])*sh[...,None];v[np.abs(xx/K-.7)>yb(ss)]=.1
    Image.fromarray((v.clip(0,1)*255).astype('u1')).resize((800,800),Image.LANCZOS).save(S+'orn2.jpg')
if __name__=='__main__':main();main2()
