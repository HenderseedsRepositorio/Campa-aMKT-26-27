# Henderson real -> geometria. Entradas: Overture (huellas), OSM (calles, plaza), Meta/WRI (alturas de arboles), Sentinel-2 (color). Salida: npz
import numpy as np,json,math,time
from shapely.geometry import Polygon,LineString,Point
from shapely.strtree import STRtree
import mapbox_earcut as me
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,maximum_filter,map_coordinates as mc
S='/tmp/claude-0/s/039252651263/scratchpad/';D=S+'b3d/';t0=time.time();rg=np.random.default_rng(24)
town=json.load(open(S+'data/town.json'));osm=json.load(open(S+'osm.json'));roads=osm['roads'];WD={0:14,1:13,2:11,3:8,4:8.5,5:5,6:6,7:2.6}
la0,lo0=-36.301954,-61.7139204;kx=111320*math.cos(math.radians(la0));ky=110950
CX,CY,HF,N=-250,250,1250,8192      # centro y media extension del mapa fino (Blender: y norte +)
G=lambda x,y:((x-CX+HF)/(2*HF)*N-.5,(CY+HF-y)/(2*HF)*N-.5)
mpp=2*HF/N
# --- mapa de distancias: calles
import os
R8=[(r['c'],[(x,-y) for x,y in r['p']]) for r in roads]
B=[(h,[(x,-y) for x,y in c]) for h,c in town['b']]
if os.path.exists(D+'mapas.npz'):
    q_=np.load(D+'mapas.npz');sd,bd=q_['sd'].astype('f4'),q_['bd'].astype('f4')
else:
    sd=np.full((N,N),40.,'f4');dirt=np.zeros((N,N),bool);cen=np.full((N,N),40.,'f4')
    R8=[(r['c'],[(x,-y) for x,y in r['p']]) for r in roads]
    for c,p in sorted(R8,key=lambda q:-q[0]):
        w=WD[c]/2+(-.6 if c==4 else 0)
        for a,b in zip(p[:-1],p[1:]):
            m=w+16;ix0,iy1=G(min(a[0],b[0])-m,min(a[1],b[1])-m);ix1,iy0=G(max(a[0],b[0])+m,max(a[1],b[1])+m);x0,x1,y0,y1=max(0,int(ix0)),min(N,int(ix1)+1),max(0,int(iy0)),min(N,int(iy1)+1)
            if x1<=x0 or y1<=y0:continue
            X=(np.arange(x0,x1)+.5)*mpp+CX-HF;Y=CY+HF-(np.arange(y0,y1)+.5)*mpp;X,Y=np.meshgrid(X,Y);d=np.array(b)-a;l=d@d+1e-9;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/l,0,1);q=np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]);s=sd[y0:y1,x0:x1];n=q-w;k=n<s
            dirt[y0:y1,x0:x1][k]=c in(3,5,6,7);cen[y0:y1,x0:x1]=np.where(k,q,cen[y0:y1,x0:x1]);sd[y0:y1,x0:x1]=np.minimum(s,n)
    sd=gf(sd,1.3/mpp*.6);print('calles',round(time.time()-t0,1))
    # --- casas
    B=[(h,[(x,-y) for x,y in c]) for h,c in town['b']];bm=Image.new('L',(N,N),0)
    from PIL import ImageDraw
    dr=ImageDraw.Draw(bm)
    for h,c in B:dr.polygon([G(*p) for p in c],fill=255)
    bd=edt(np.asarray(bm)==0)*mpp;tx=np.zeros((N,N,4),'u1');tx[...,0]=np.clip((sd/28+.5)*255,0,255);tx[...,1]=np.clip(bd/12*255,0,255);tx[...,2]=np.clip(cen/12*255,0,255);tx[...,3]=255
    Image.fromarray(np.dstack([tx[...,0],tx[...,1],dirt.astype('u1')*255])).save(D+'tex/suelo.png',compress_level=1);print('mapa',round(time.time()-t0,1))
    np.savez(D+'mapas.npz',sd=sd.astype('f2'),bd=bd.astype('f2'))
PK=[[(x,-y) for x,y in a['p']] for a in osm['areas'] if a['k'] in('park','pitch','grass','recreation_ground')]+[[(-534,299),(-287,299),(-287,540),(-534,540)]]
pk=Image.new('L',(4096,4096),0);dk=ImageDraw.Draw(pk) if 'ImageDraw' in globals() else None
if dk is None:
    from PIL import ImageDraw;dk=ImageDraw.Draw(pk)
for a in PK:dk.polygon([tuple(v/2 for v in G(*q)) for q in a],fill=255)
pk.save(D+'tex/parque.png');PKA=np.asarray(pk)>0
AG=[[(x,-y) for x,y in a['p']] for a in osm['areas'] if a['k']=='water'];json.dump(AG,open(D+'agua.json','w'))
# color satelital
near=np.asarray(Image.open(S+'sat_near_b.png').convert('RGB')).astype('f4')/255;lin=np.where(near<.04045,near/12.92,((near+.055)/1.055)**2.4)
def sat(x,y):
    sc_=np.ndim(x)==0;p=[(4096-np.atleast_1d(np.asarray(y,float)))/4-.5,(np.atleast_1d(np.asarray(x,float))+4096)/4-.5];o=np.stack([mc(lin[...,k],p,order=1,mode='nearest') for k in range(3)],-1);return o[0] if sc_ else o
V=[];Fq=[];C=[];M=[];UV=[];nv=0
def quad(p,col,mat,uv=None):
    """p (n,4,3)"""
    global nv
    p=np.asarray(p,'f4').reshape(-1,4,3);n=len(p);V.append(p.reshape(-1,3));Fq.append(np.arange(4*n).reshape(-1,4)+nv);c=np.broadcast_to(np.asarray(col,'f4'),(n,3));C.append(np.repeat(c,4,0));M.append(np.full(n,mat));UV.append(np.zeros((4*n,2),'f4') if uv is None else np.asarray(uv,'f4').reshape(-1,2));nv+=4*n
def tris(p,col,mat,uv=None):
    p=np.asarray(p,'f4').reshape(-1,3,3);quad(np.concatenate([p,p[:,2:3]],1),col,mat,None if uv is None else np.concatenate([np.asarray(uv,'f4').reshape(-1,3,2),np.asarray(uv,'f4').reshape(-1,3,2)[:,2:3]],1))
WALL=np.array([(.70,.68,.63),(.66,.60,.48),(.60,.56,.50),(.74,.73,.70),(.52,.47,.40),(.36,.17,.11),(.40,.21,.14),(.62,.50,.36),(.50,.55,.52),(.68,.56,.44),(.46,.46,.47),(.58,.36,.24)]);WP=np.array([.17,.12,.10,.17,.07,.09,.05,.07,.03,.06,.04,.03])
EAV=[];wins=[];wc=[];tanks=[];boxes=[];dish=[];antes=[]
def ccw(c):
    c=np.asarray(c,float);a=np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1]);return c if a>0 else c[::-1]
ncount=dict(plano=0,dos=0,cuatro=0,galpon=0)
for h,c in B:
    cc=np.mean(c,0)
    if abs(cc[0]-CX)>HF+250 or abs(cc[1]-CY)>HF+250:continue
    pg=Polygon(c)
    if not pg.is_valid:pg=pg.buffer(0)
    if pg.is_empty or pg.geom_type!='Polygon':continue
    c=ccw(np.array(pg.exterior.coords)[:-1]);A=pg.area;mr=np.array(pg.minimum_rotated_rectangle.exterior.coords)[:4];rect=A/max(1e-6,Polygon(mr).area);e1=mr[1]-mr[0];e2=mr[2]-mr[1]
    if np.linalg.norm(e1)<np.linalg.norm(e2):mr=np.roll(mr,-1,0);e1,e2=mr[1]-mr[0],mr[2]-mr[1]
    L,W=np.linalg.norm(e1),np.linalg.norm(e2);wc_=WALL[rg.choice(12,p=WP)]*(1+rg.normal()*.05);u=rg.random();big=A>330;H=float(h)
    kind='galpon' if big and rect>.80 else 'dos' if rect>.84 and u<.34 and W<13 else 'cuatro' if rect>.86 and u<.46 and W<13 else 'plano';ncount[kind]+=1
    if kind!='plano':
        o=0 if kind=='galpon' else .38;x,y=e1/L,e2/W;P=lambda a,b,z:np.array([*(mr[0]+x*a+y*b),z]);pc=math.tan(math.radians(9 if kind=='galpon' else rg.uniform(17,27)));rh=W/2*pc;H=max(H,4.6) if kind=='galpon' else min(H,3.4) if H<4.6 else H
        if kind=='galpon':
            s_=sat(cc[0],cc[1]);base=np.clip(s_*.9,.10,.62);col=base*.55+np.array([.46,.47,.48])*.45;mat=3;wcol=np.array([.52,.52,.51])*(1+rg.normal()*.08)
        else:
            q=rg.random();wcol=wc_
            if q<.40:col,mat=np.array([.36,.115,.055])*(1+rg.normal()*.16),2
            elif q<.76:col,mat=np.array([.44,.45,.46])*(1+rg.normal()*.13),3
            else:col,mat=np.array([(.13,.045,.035),(.055,.085,.060),(.12,.13,.15),(.10,.105,.11)][rg.integers(4)]),3
        a0,a1,b0,b1=-o,L+o,-o,W+o;ze=H-o*pc;sl=math.hypot(W/2+o,(W/2+o)*pc);zr=H+rh;hp=0 if kind!='cuatro' else (W/2+o)
        quad([[P(a0,b0,ze),P(a1,b0,ze),P(a1-hp,W/2,zr),P(a0+hp,W/2,zr)],[P(a1,b1,ze),P(a0,b1,ze),P(a0+hp,W/2,zr),P(a1-hp,W/2,zr)]],col,mat,[[(0,0),(L,0),(L-hp,sl),(hp,sl)]]*2)
        if hp:tris([[P(a1,b0,ze),P(a1,b1,ze),P(a1-hp,W/2,zr)],[P(a0,b1,ze),P(a0,b0,ze),P(a0+hp,W/2,zr)]],col,mat,[[(0,0),(W,0),(W/2,sl)]]*2)
        else:tris([[P(L,0,H),P(L,W,H),P(L,W/2,zr)],[P(0,W,H),P(0,0,H),P(0,W/2,zr)]],wcol,0)
        w4=[P(0,0,0),P(L,0,0),P(L,W,0),P(0,W,0)];T4=[P(0,0,H),P(L,0,H),P(L,W,H),P(0,W,H)];quad([[w4[i],w4[(i+1)%4],T4[(i+1)%4],T4[i]] for i in range(4)],wcol,0);ring=np.array([q[:2] for q in w4]);wh=H
        if kind!='galpon' and rg.random()<.55:t_=P(L*rg.uniform(.15,.85),W*rg.choice([.2,.8]),H+.25);tanks.append((*t_,rg.integers(4)))
        if kind!='galpon' and rg.random()<.5:q_=P(L*rg.uniform(.2,.8),W*rg.uniform(.38,.62),zr-.3);boxes.append((*q_,.42,.42,1.1,math.atan2(x[1],x[0]),*(wc_*.8)))
    else:
        q=rg.random();s_=sat(cc[0],cc[1])
        col=np.array([(.50,.51,.52),(.42,.41,.39),(.32,.145,.095),(.105,.105,.11),(.30,.19,.13),(.62,.61,.58)][rg.choice(6,p=[.30,.24,.18,.08,.08,.12])])*(1+rg.normal()*.10);mat=1
        if A>250:col=col*.4+np.clip(s_,.08,.6)*.6
        pr=.45 if rg.random()<.8 else .15;T=H+pr;n=len(c);nx=np.roll(c,-1,0);z=lambda q,v:np.c_[q,np.full(len(q),v)];quad(np.stack([z(c,0),z(nx,0),z(nx,T),z(c,T)],1),wc_,0)
        inn=None
        if pr>.2:
            b=pg.buffer(-.18,join_style=2)
            if b.geom_type=='Polygon' and not b.is_empty and len(b.exterior.coords)-1==n:
                i_=ccw(np.array(b.exterior.coords)[:-1]);k=np.argmin(np.linalg.norm(i_-c[0],axis=1));i_=np.roll(i_,-k,0)
                if np.linalg.norm(i_-c,axis=1).max()<.6:inn=i_
        if inn is not None:ni=np.roll(inn,-1,0);quad(np.stack([z(c,T),z(nx,T),z(ni,T),z(inn,T)],1),wc_*.9,0);quad(np.stack([z(ni,H),z(inn,H),z(inn,T),z(ni,T)],1),wc_*.85,0);rp=inn
        else:rp=c;
        zr_=H if inn is not None else T;ix=me.triangulate_float64(rp,np.array([len(rp)],'u4')).reshape(-1,3);tris(np.c_[rp,np.full(len(rp),zr_)][ix],col,mat,rp[ix]);ring=c;wh=H
        def inside():
            for _ in range(12):
                p=rg.uniform(c.min(0),c.max(0))
                if pg.contains(Point(p).buffer(.9)):return p
        if A>45 and rg.random()<.72:
            p=inside()
            if p is not None:tanks.append((*p,zr_,rg.integers(4)))
        for _ in range(rg.poisson(.9+A/260)):
            p=inside()
            if p is not None:
                r_=rg.random()
                if r_<.45:boxes.append((*p,zr_,*( (.85,.35,.65) if rg.random()<.5 else (.5,.5,.9)),rg.random()*3.1,.62,.62,.60))
                elif r_<.75:dish.append((*p,zr_,rg.random()*.8+2.2))
                else:boxes.append((*p,zr_,1.2+rg.random()*1.6,1.2+rg.random()*1.8,2.3,math.atan2(e1[1],e1[0]),*(wc_*.95)))
    # ventanas y puertas
    nr=len(ring);hid=rg.random()
    if hid<.24:
        for i in range(nr):
            a,b=ring[i],ring[(i+1)%nr];m_=(a+b)/2;l=np.linalg.norm(b-a);no=np.array([(b-a)[1],-(b-a)[0]])/max(l,1e-6);gx,gy=G(*(m_+no*2))
            if l>3 and 0<gx<N-1 and 0<gy<N-1 and sd[int(gy),int(gx)]<9:EAV.append((*a,*b,wh+(-.12 if kind!='plano' else .40),hid/.24))
    for i in range(nr):
        a,b=ring[i],ring[(i+1)%nr];l=np.linalg.norm(b-a)
        if l<2.6:continue
        d=(b-a)/l;no=np.array([d[1],-d[0]]);nfl=2 if wh>5.6 else 1;k=int(l//3.4)
        for f in range(nfl):
            for j in range(k):
                if rg.random()<.42:continue
                x_=(j+.5+rg.uniform(-.15,.15))*l/k;w2,z0,z1=(.62,1.0+f*3,2.15+f*3) if rg.random()<.8 or f else (.48,.05,2.1);p=a+d*x_+no*.035;q=p-d*w2,p+d*w2;wins.append([[*q[0],z0],[*q[1],z0],[*q[1],z1],[*q[0],z1]]);lit=rg.random()<.36;wc.append((np.array([1.0,.56,.22]) if rg.random()<.72 else np.array([.92,.88,.78]) if rg.random()<.7 else np.array([.45,.62,1.0]))*rg.uniform(.35,1.5) if lit else np.array([0,0,0]))
print('casas',ncount,'caras',sum(map(len,Fq)),'ventanas',len(wins),'tanques',len(tanks),'cajas',len(boxes),round(time.time()-t0,1))
out=dict(v=np.concatenate(V),f=np.concatenate(Fq),c=np.concatenate(C).clip(.01,.9),m=np.concatenate(M),uv=np.concatenate(UV),win=np.array(wins,'f4'),wc=np.array(wc,'f4'),tank=np.array(tanks,'f4'),box=np.array(boxes,'f4'),dish=np.array(dish,'f4'))
# --- arboles reales (mapa de alturas de copa)
chm=np.load(S+'chm.npy').astype('f4');ox,oy,res=-6875091.7514,-4337146.4967,1.1943285667
x3=lambda lon:lon*111319.49079;y3=lambda lat:6378137*np.log(np.tan(np.pi/4+np.radians(lat)/2))
def topx(x,y):lon=lo0+np.asarray(x)/kx;lat=la0+np.asarray(y)/ky;return (x3(lon)-ox)/res-.5,(oy-y3(lat))/res-.5
g=np.arange(-2600,2600,1.0);X,Y=np.meshgrid(g+CX,CY-g);px,py=topx(X,Y);H=mc(chm,[py,px],order=1,mode='constant');Hs=gf(H,1.0);loc=(maximum_filter(Hs,size=5)==Hs)&(Hs>2.3);iy,ix=np.where(loc);tx_,ty_=X[iy,ix],Y[iy,ix];th=np.maximum(H[iy,ix],Hs[iy,ix]*1.15);print('arboles candidatos',len(tx_),'pueblo',int(((np.abs(tx_-CX)<HF)&(np.abs(ty_-CY)<HF)).sum()),np.percentile(th,[10,50,90,99]))
# fuera de calles y de casas
gx,gy=G(tx_,ty_);ins=(gx>0)&(gx<N-1)&(gy>0)&(gy<N-1);a=np.full(len(tx_),9.);b=a.copy();a[ins]=sd[gy[ins].astype(int),gx[ins].astype(int)];b[ins]=bd[gy[ins].astype(int),gx[ins].astype(int)];ok=(a>.6)&(b>.7);tx_,ty_,th=tx_[ok],ty_[ok],th[ok]
# arboles de vereda y de fondo de manzana (los chicos que el mapa de alturas no separa): vereda cada ~9 m, fondos donde el satelite se ve verde oscuro
EX=[]
for c_,p_ in R8:
    if c_ not in(2,4):continue
    ln=LineString(p_);w_=WD[c_]/2+(-.6 if c_==4 else 0)
    for s_ in np.arange(6,max(6.1,ln.length-6),8.5):
        for sg in(1,-1):
            if rg.random()>.46:continue
            q_=ln.interpolate(s_+rg.normal());r_=ln.interpolate(min(ln.length,s_+1.5));d_=np.array([r_.x-q_.x,r_.y-q_.y]);d_/=np.linalg.norm(d_)+1e-9;pp_=np.array([q_.x,q_.y])+np.array([d_[1],-d_[0]])*sg*(w_+1.25);gx,gy=G(*pp_)
            if 0<gx<N-1 and 0<gy<N-1 and .7<sd[int(gy),int(gx)]<2.2 and bd[int(gy),int(gx)]>1.0:EX.append((*pp_,rg.uniform(3.4,6.4)))
nv_=len(EX);q_=np.c_[rg.uniform(CX-HF,CX+HF,26000),rg.uniform(CY-HF,CY+HF,26000)];sc3=sat(q_[:,0],q_[:,1]);gr=(sc3[:,1]>sc3[:,0]*1.02)&(sc3.sum(1)<.20);gx,gy=G(q_[:,0],q_[:,1]);gi,gj=gy.astype(int).clip(0,N-1),gx.astype(int).clip(0,N-1);k_=gr&(bd[gi,gj]>1.6)&(bd[gi,gj]<26)&(sd[gi,gj]>4)&~PKA[gi//2,gj//2]
for a_ in q_[k_]:EX.append((*a_,rg.uniform(2.6,7.5)))
print('vereda',nv_,'fondos',len(EX)-nv_);EX=np.array(EX);tx_=np.r_[tx_,EX[:,0]];ty_=np.r_[ty_,EX[:,1]];th=np.r_[th,EX[:,2]]
# raleo: distancia minima segun altura
o=np.argsort(-th);from scipy.spatial import cKDTree
T=cKDTree(np.c_[tx_,ty_]);dead=np.zeros(len(tx_),bool);keep=[]
for i in o:
    if dead[i]:continue
    keep.append(i)
    for j in T.query_ball_point((tx_[i],ty_[i]),1.2+.26*th[i]):dead[j]=1
keep=np.array(keep);TR=np.c_[tx_[keep],ty_[keep],th[keep]]
# --- arboleda plaza: rellena las manchas reales de copa (cada mancha son varios arboles) y los verdes oscuros del satelite
pz=lambda x,y:(x>-524)&(x<-296)&(y>309)&(y<530)
TR=TR[~pz(TR[:,0],TR[:,1])|(TR[:,2]<2.2)];gx_,gy_=np.meshgrid(np.arange(-524,-296,1.),np.arange(309,530,1.));q_=np.c_[gx_.ravel(),gy_.ravel()]+rg.uniform(-.5,.5,(gx_.size,2));px,py=topx(q_[:,0],q_[:,1]);h_=mc(chm,[py,px],order=1);s_=sat(q_[:,0],q_[:,1]).sum(1);LAG=[Polygon([(x,-y) for x,y in a['p']]) for a in osm['areas'] if a['k']=='water' and len(a['p'])>3]
gi,gj=G(q_[:,0],q_[:,1]);lib=sd[gj.astype(int),gi.astype(int)]>1.0
clave=np.where(h_>2.6,h_+3,np.where(s_<np.percentile(s_,38),rg.uniform(1.,2.6,len(s_)),0));o_=np.argsort(-(clave+rg.uniform(0,2.5,len(clave))));NW=[]
def libre(x,y):
    if math.hypot(x+405,y-417)<10.5:return False
    # pista de aterrizaje y encuadre: corredor laguna -> parada, y cono de camara
    a_=np.array([-452.,414.]);b_=np.array([-350.,388.]);d_=b_-a_;t_=np.clip(((x-a_[0])*d_[0]+(y-a_[1])*d_[1])/(d_@d_),0,1);w_=11. if t_>.25 else 6.
    if math.hypot(x-a_[0]-t_*d_[0],y-a_[1]-t_*d_[1])<w_:return False
    if -405<x<-340 and 366<y<417 and math.hypot(x+372,y-390)<26:return False
    return not any(l_.buffer(1.5).contains(Point(x,y)) for l_ in LAG)
for i in o_:
    if clave[i]<=0 or not lib[i]:continue
    x,y=q_[i];re_=h_[i]>2.6;H_=float(np.clip(h_[i]*1.18+rg.normal()*.8,4.5,19)) if re_ else rg.uniform(4.2,8.5)
    if not re_ and rg.random()<.45:continue
    if any((x-a)**2+(y-b)**2<(.21*(H_+c)+1.0)**2 for a,b,c in NW) or not libre(x,y):continue
    NW.append((x,y,H_))
    if len(NW)>330:break
NW=np.array(NW);print('arboleda plaza',len(NW),'altos',int((NW[:,2]>9).sum()));TR=np.vstack([TR,NW]);out['tree']=TR.astype('f4');print('arboles',len(TR),round(time.time()-t0,1))
# --- autos estacionados
cars=[]
for c,p in R8:
    if c not in(1,2,4):continue
    w=WD[c]/2+(-.6 if c==4 else 0);ln=LineString(p)
    s=8.
    while s<ln.length-8:
        for sg in(1,-1):
            if rg.random()<(.30 if c<4 else .20):
                q=ln.interpolate(s);r=ln.interpolate(s+1);d=np.array([r.x-q.x,r.y-q.y]);d/=np.linalg.norm(d)+1e-9;n=np.array([d[1],-d[0]])*sg;pp=np.array([q.x,q.y])+n*(w-1.15);gx,gy=G(*pp)
                if 0<gx<N-1 and 0<gy<N-1 and -1.6<sd[int(gy),int(gx)]<-.7:cars.append((*pp,math.atan2(d[1],d[0])+(math.pi if sg<0 else 0)+rg.normal()*.02,rg.integers(2),rg.integers(8)))
        s+=6.2
out['cars']=np.array(cars,'f4')
# --- faroles: posicion real aproximada por cuadra; brazo hacia la calle
lp=np.array([(x,-y,k) for x,y,k in town['l']]);R=[]
seg=[(np.array(a),np.array(b),WD[c]/2+(-.6 if c==4 else 0)) for c,p in R8 if c in(0,1,2,3,4,7) for a,b in zip(p[:-1],p[1:])];SA=np.array([s[0] for s in seg]);SB=np.array([s[1] for s in seg]);SW=np.array([s[2] for s in seg])
for i,(x,y,k) in enumerate(lp):
    d=SB-SA;t=np.clip(((np.array([x,y])-SA)*d).sum(1)/((d*d).sum(1)+1e-9),0,1);q=SA+d*t[:,None];j=np.argmin(np.hypot(*(q-[x,y]).T));dd=d[j]/(np.linalg.norm(d[j])+1e-9);n=np.array([dd[1],-dd[0]])*(1 if i%2 else -1);R.append((x+n[0]*(SW[j]+.7),y+n[1]*(SW[j]+.7),math.atan2(-n[1],-n[0]),k))
out['lamp']=np.array(R,'f4');out['eav']=np.array(EAV,'f4');print('guirnaldas',len(EAV));out['meta']=np.array([CX,CY,HF],'f4');np.savez(D+'pueblo.npz',**out);print('autos',len(cars),'faroles',len(R),round(time.time()-t0,1))
