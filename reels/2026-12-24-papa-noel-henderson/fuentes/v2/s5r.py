import sys;sys.path.insert(0,'/tmp/claude-0/s/039252651263/scratchpad/b3d')
import json
from s3 import *
import real,geo5 as V,pueblo_b as PB,gente_b as GB
def dentro(p,w,m=.4):
    """punto en poligono (o a menos de m metros del borde)"""
    w=np.array(w,float);A,B=w,np.roll(w,-1,0);o=np.zeros(len(p),bool);dm=np.full(len(p),1e9)
    for a,b in zip(A,B):
        e=b-a;k=(a[1]>p[:,1])!=(b[1]>p[:,1]);o^=k&(p[:,0]<e[0]*(p[:,1]-a[1])/(e[1]+1e-12)+a[0]);t=np.clip(((p-a)@e)/(e@e+1e-9),0,1);dm=np.minimum(dm,np.linalg.norm(p-a-t[:,None]*e,axis=1))
    return o|(dm<m)
def luces5(T,k=1.):
    # local del trineo: camara adelante-derecha (4.5,-3.6). principal calida, relleno, contraluz del cielo
    for ty,l,e,c,s in(('AREA',(5.2,-1.4,3.4),190,(1,.70,.42),1.8),('AREA',(3.2,-6.0,2.2),150,(1,.78,.56),2.4),('AREA',(-4.6,2.8,3.8),330,(.55,.68,1),2.2),('AREA',(-3.2,-2.8,2.4),95,(1,.58,.28),1.6),('AREA',(11.,-5.5,4.2),620,(1,.72,.46),3.6),('AREA',(9.5,5.5,5.0),620,(.55,.68,1),3.6)):
        o=light(ty,l,e*k,c,s,(l[0]*.35 if l[0]<9 else 9.5,0,1.25));o.parent=T.root;o.matrix_parent_inverse=Matrix.Identity(4)
def pasto(c,n=150000):
    """cesped real alrededor de la parada"""
    Tc=coll('v_pasto',False);ns=newmat('pasto');a=ns.attr('col');oi=ns('ObjectInfo').outputs['Random'];a=ns.mix(oi,ns.mix(1.,a,(.62,.72,.55),'MULTIPLY'),ns.mix(1.,a,(1.35,1.20,1.05),'MULTIPLY'));L,_=PB.lum(ns,0,0);d=ns('BsdfPrincipled',Base_Color=a,Roughness=.55,i={'Specular IOR Level':.35});PB.lit(ns,d,a,L,PB.LK*.8);t=ns('BsdfTranslucent',Color=ns.mix(1.,a,(1.2,1.5,.5),'MULTIPLY'));m=ns('MixShader',i={0:.30,1:d.outputs[0],2:t.outputs[0]});ns.m.cycles.emission_sampling='NONE';mt=ns.out(m)
    for v in range(5):
        r=np.random.default_rng(80+v);k=64;p=r.normal(size=(k,2))*.075;h=r.uniform(.035,.085,k)*(1 if v<4 else 1.5);an=r.random(k)*6.28;ln=r.uniform(.2,.75,k)*h;w=r.uniform(.0022,.0042,k);dx,dy=np.cos(an),np.sin(an);V_=[];F=[];C=[]
        for i in range(k):
            b=len(V_)
            for j,(u,ww) in enumerate(((0,1.),(.45,.85),(.8,.5),(1.,.06))):
                q=np.array([p[i,0]+dx[i]*ln[i]*u*u,p[i,1]+dy[i]*ln[i]*u*u,h[i]*u]);s=np.array([-dy[i],dx[i],0])*w[i]*ww;V_+=[q-s,q+s];g=np.array([.060,.105,.026]) if r.random()>.16 else np.array([.20,.165,.075]);C+=[g*(.45+.75*u)]*2
                if j:F.append([b+2*j-2,b+2*j-1,b+2*j+1,b+2*j])
        mesh(f'v{v}',np.array(V_),np.array(F),mt,smooth=False,attrs={'col':np.c_[np.array(C),np.ones(len(C))]},c=Tc)
    r=np.random.default_rng(7);c0=np.array([-375.5,391.]);d=np.minimum(r.exponential(13.,n)+r.random(n)*3,75);a=r.random(n)*6.28;p=c0+np.c_[np.cos(a),np.sin(a)]*d[:,None];osm=json.load(open(S+'../osm.json'));k=np.ones(n,bool)
    for w in json.load(open(S+'agua.json')):
        if len(w)>3:k&=~dentro(p,w)
    for rd in osm['roads']:
        q=np.array([(x,-y) for x,y in rd['p']])
        if np.abs(q-c0).max(1).min()>260:continue
        W={7:1.42,6:3.3}.get(rd['c'],6.)
        for A_,B_ in zip(q[:-1],q[1:]):e=B_-A_;t_=np.clip(((p-A_)@e)/(e@e+1e-9),0,1);k&=np.linalg.norm(p-A_-t_[:,None]*e,axis=1)>W
    p=p[k];d=d[k];sc_=r.uniform(.75,1.35,len(p))*(1+np.clip(d-20,0,40)/45);PB.scatter('pasto',np.c_[p,0*d],np.c_[r.normal(size=len(p))*.06,r.normal(size=len(p))*.06,r.random(len(p))*6.28],np.c_[sc_*1.15,sc_*1.15,sc_*.95],r.integers(0,5,len(p)),Tc,c);print('matas',len(p))
def escena5():
    bpy.ops.wm.open_mainfile(filepath=S+'pueblo.blend')
    for o in list(bpy.data.objects):
        if o.type=='CAMERA':bpy.data.objects.remove(o)
    for i in range(7):   # arbol_luz: el arbol alumbra la plaza
        a=i/7*6.283;light('POINT',(-405+math.cos(a)*5.3,417+math.sin(a)*5.3,2.2+2.2*(i%2)),330,(1,.62,.28),.7)
    T=Tren(parados=True);real.aplicar();world(S+'tex/dusk.exr',1.30,math.radians(150));luces5(T,.62);pasto(coll('PASTO'));sc=bpy.context.scene;sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2;T.gente=GB.Gente(V.GENTE,V.mira_gente);T.lz=[(o,o.data.energy) for o in T.root.children if o.type=='LIGHT' and o.data.type=='AREA'];return T
def cuadro5(T,K,f):
    t=f/24.;K.set(t+20.);T.gente.set(t);
    for o,e in T.lz:o.data.energy=e*(1-.25*V.ease((t-5.2)/2.6))
    yw,nd=V.mira5(t);T.set(t+4.,V.path5(t),yaw=yw,nod=nd,wave=1.0,bob=1-.93*V.ease((t-1.0)/1.2),paso=V.paso(t))
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=escena5();K=Coches();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        out=S+f'../fr/s5r_{f:04d}.exr'
        if len(a)>5 and os.path.exists(out):continue
        setup(W,H,spp,film=True);cuadro5(T,K,f);camera(*V.cam5(f));t0=time.time();exr(out);print('>>>',f,round(time.time()-t0,1),flush=True)
