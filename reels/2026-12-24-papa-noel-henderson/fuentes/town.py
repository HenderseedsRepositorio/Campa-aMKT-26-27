import json,math,numpy as np,struct
from shapely import wkt
from shapely.geometry import Polygon,Point,LineString
from shapely.strtree import STRtree
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(24)
osm=json.load(open('osm.json'));B=json.load(open('bld.json'))
la0,lo0=-36.301954,-61.7139204;kx=111320*math.cos(math.radians(la0));ky=110950
CX,CZ=-430,-120;HALF=1700;PX=4096
# --- casas
polys=[]
for w,h,nf,*_ in B:
    g=wkt.loads(w);g=g if g.geom_type=='Polygon' else max(g.geoms,key=lambda q:q.area)
    p=Polygon([((x-lo0)*kx,-(y-la0)*ky) for x,y in g.exterior.coords]).simplify(.5)
    if p.is_empty or p.geom_type!='Polygon' or p.area<12:continue
    polys.append((p.exterior.coords[:-1],p.area,h,nf))
out=[]
for c,a,h,nf in polys:
    c=[(round(x,1),round(y,1)) for x,y in c]
    if Polygon(c).exterior.is_ccw:c=c[::-1]
    x=sum(p[0] for p in c)/len(c);y=sum(p[1] for p in c)/len(c)
    d=math.hypot(x+330,y+100)
    H=h or (nf*3.2 if nf else None) or (3.1+rg.random()*1.3+(3.2 if d<450 and rg.random()<.18 else 0)+(2.5 if a>600 else 0))
    out.append([round(float(H),1),c])
print('casas',len(out))
# --- calles
roads=osm['roads'];W={0:14,1:13,2:11,3:8,4:8.5,5:5,6:6,7:2.6}
def T(x,y,n=PX):return ((x-CX+HALF)/(2*HALF)*n,(y-CZ+HALF)/(2*HALF)*n)
s=PX/(2*HALF)
near=Image.open('sat_near_b.png').convert('RGB')
c0=((CX-HALF+4096)/4,(CZ-HALF+4096)/4)
base=near.crop((int(c0[0]),int(c0[1]),int(c0[0]+2*HALF/4),int(c0[1]+2*HALF/4))).filter(ImageFilter.GaussianBlur(1.2)).resize((PX,PX),Image.BICUBIC)
b=np.asarray(base).astype('f4');
# adentro del pueblo la foto satelital ya trae los techos: ahi se oscurece hacia pasto/vereda para no duplicarlos
m=Image.new('L',(PX,PX),0);q=ImageDraw.Draw(m)
for h,c in out:
    q.polygon([T(*p) for p in c],fill=255)
dens=np.asarray(m.filter(ImageFilter.GaussianBlur(26))).astype('f4')/255
k=np.clip(dens*5,0,1)[...,None]
nz=gaussian_filter(rg.standard_normal((PX,PX)).astype('f4'),2);nz/=nz.std()
yard=np.array([70,74,48],'f4')+nz[...,None]*np.array([7,7,5],'f4')
b=b*(1-k)+yard*k
im=Image.fromarray(b.clip(0,255).astype('uint8'));q=ImageDraw.Draw(im)
PLZ=[(-534,-299),(-287,-299),(-287,-540),(-534,-540)]
q.polygon([T(*p) for p in PLZ],fill=(50,72,36))
for a in osm['areas']:
    if a['k'] in('park','pitch','grass','recreation_ground'):q.polygon([T(*p) for p in a['p']],fill=(54,78,38))
def line(p,w,col):
    pts=[T(*z) for z in p];q.line(pts,fill=col,width=max(1,round(w*s)),joint='curve')
    r=w*s/2
    for X,Y in pts:q.ellipse((X-r,Y-r,X+r,Y+r),fill=col)
def intown(p):x,y=p;t=T(x,y);return 0<=t[0]<PX and 0<=t[1]<PX and dens[int(t[1]),int(t[0])]>.03
for r in roads:
    if r['c'] in(1,2,4) and any(intown(p) for p in r['p']):line(r['p'],W[r['c']]+5,(112,108,100))
for r in roads:
    if r['c'] in(3,5,6):line(r['p'],W[r['c']]*.8,(120,104,80))
for r in roads:
    if r['c']==7:line(r['p'],3.2,(150,140,122))
for r in roads:
    if r['c'] in(0,1,2,4):line(r['p'],W[r['c']],(62,62,66) if r['c']<4 else (78,76,74))
for a in osm['areas']:
    if a['k']=='water' and abs(a['p'][0][0]+439)<200 and abs(a['p'][0][1]+427)<200:
        q.polygon([T(*p) for p in a['p']],fill=(26,44,58));print('agua plaza',a['p'][::6])
im=im.filter(ImageFilter.GaussianBlur(.6));im.save('data/town.jpg',quality=88)
# --- faroles
L=[]
seen=set()
def add(x,y,k):
    key=(round(x/14),round(y/14))
    if key in seen:return
    seen.add(key);L.append((round(x,1),round(y,1),k))
for x,y in osm['inter']:
    if intown((x,y)):add(x,y,1)
for r in roads:
    if r['c'] not in(0,1,2,3,4):continue
    ln=LineString(r['p']);n=int(ln.length//38)
    for i in range(1,n+1):
        p=ln.interpolate(i*38)
        if intown((p.x,p.y)) or r['c']<=1:add(p.x,p.y,1.15 if r['c']<=2 else .75)
for r in roads:
    if r['c']==7 and all(-534<p[0]<-287 and -540<p[1]<-299 for p in r['p']):
        ln=LineString(r['p'])
        for i in range(int(ln.length//22)+1):p=ln.interpolate(i*22);add(p.x,p.y,.6)
print('faroles',len(L))
n=2048;lm=np.zeros((n,n),'f4');sp=n/(2*HALF)
for x,y,k in L:
    X,Y=T(x,y,n)
    if 0<=X<n and 0<=Y<n:lm[int(Y),int(X)]+=k
R=60;g=np.mgrid[-R:R+1,-R:R+1]/sp;d2=(g**2).sum(0);ker=1/(1+d2/55)**1.7;ker[d2>(R/sp)**2]=0
from scipy.signal import fftconvolve
lm=fftconvolve(lm,ker,'same').clip(0)
print('lm max',lm.max(),np.percentile(lm,90));Image.fromarray((np.sqrt(lm/2.2).clip(0,1)*255).astype('uint8')).save('data/light.png')
# --- arboles
tree=STRtree([Polygon(c) for h,c in out]);TR=[]
def ok(x,y,r):return len(tree.query(Point(x,y).buffer(r)))==0
for r in roads:
    if r['c'] not in(2,4):continue
    ln=LineString(r['p'])
    for i in range(int(ln.length//13)):
        for sd in(-1,1):
            if rg.random()>.42:continue
            p=ln.interpolate(i*13+rg.random()*5);p2=ln.interpolate(min(ln.length,i*13+6));dx,dy=p2.x-p.x,p2.y-p.y;D=math.hypot(dx,dy) or 1
            o=W[r['c']]/2+2;x,y=p.x-dy/D*o*sd,p.y+dx/D*o*sd
            if intown((x,y)) and ok(x,y,1) and not(-520<x<-300 and -525<y<-312):TR.append((round(x,1),round(y,1),round(2+rg.random()*1.9,1)))
paths=[LineString(r['p']) for r in roads if r['c']==7]
wat=[Polygon(a['p']) for a in osm['areas'] if a['k']=='water']
LAND=(-372,-392)
for _ in range(900):
    x=rg.uniform(-524,-297);y=rg.uniform(-530,-309);p=Point(x,y)
    if any(q.distance(p)<4 for q in paths) or any(q.distance(p)<5 for q in wat):continue
    if math.hypot(x-LAND[0],y-LAND[1])<34 or any(math.hypot(x-a,y-b)<6.5 for a,b,c in TR[-500:]):continue
    TR.append((round(x,1),round(y,1),round(3+rg.random()*2.6,1)))
for _ in range(9000):
    x=rg.uniform(CX-1300,CX+1300);y=rg.uniform(CZ-1300,CZ+1300)
    if intown((x,y)) and ok(x,y,2) and all(1 for _ in[0]) and not(-534<x<-287 and -540<y<-299):
        t=T(x,y);c=im.getpixel((int(t[0]),int(t[1])))
        if c[1]>c[0] and rg.random()<.5:TR.append((round(x,1),round(y,1),round(1.8+rg.random()*2,1)))
print('arboles',len(TR))
json.dump({'b':out,'l':L,'t':TR,'paths':[r['p'] for r in roads if r['c']==7],'rail':0,'streets':[[r['n'],r['p']] for r in roads if r['n'] and r['c'] in(1,2,4)]},open('data/town.json','w'),separators=(',',':'))
Image.open('sat_far_b.png').save('data/far.jpg',quality=88);near.save('data/near.jpg',quality=90)
