# gente de la plaza: cuerpos MakeHuman (CC0) vestidos, en ciclos de saludo, caminata y corrida -> gente.npz
import numpy as np,math,time
import mhuman as M
from pose import P,mr
from scipy.sparse import coo_matrix
from scipy.interpolate import CubicSpline
S='/tmp/claude-0/s/039252651263/scratchpad/b3d/';t0=time.time();A=np.array
v0,_,F,_,G=M.base();FB=F[G=='body'];FK=F[G=='helper-skirt'];FH=F[G=='helper-hair']
def ax(v):return np.stack([v[:,2],v[:,0],v[:,1]],1)*.1
MA='macrodetails/'
def cuerpo(sx,ed,peso='averageweight',mus='averagemuscle',extra={}):
    T={};
    for e,w in ed.items():T[f'{MA}caucasian-{sx}-{e}']=w;T[f'{MA}universal-{sx}-{e}-{mus}-{peso}']=w
    T.update(extra);v=ax(M.morph(T));z=v[np.unique(FB),2];v[:,2]-=z.min();return v
CH={'hombre':dict(b=('male',{'young':.75,'old':.25}),alto=1.76,rem=(.10,.18,.34),pan=(.075,.080,.10),largo=1,pelo=(.035,.022,.014),pl=0),
    'mujer':dict(b=('female',{'young':.85,'old':.15}),alto=1.64,rem=(.62,.60,.55),pan=(.05,.085,.17),largo=1,pelo=(.045,.024,.012),pl=2),
    'vestido':dict(b=('female',{'young':1.}),alto=1.62,rem=(.55,.035,.045),pan=(.55,.035,.045),largo=0,pelo=(.16,.085,.035),pl=2,falda=1),
    'abuelo':dict(b=('male',{'old':1.},'maxweight'),alto=1.70,rem=(.30,.40,.46),pan=(.16,.13,.09),largo=1,pelo=(.55,.54,.52),pl=0),
    'nena':dict(b=('female',{'child':1.}),alto=1.18,rem=(.70,.24,.34),pan=(.62,.60,.58),largo=0,pelo=(.085,.045,.02),pl=1),
    'nene':dict(b=('male',{'child':1.}),alto=1.24,rem=(.035,.26,.12),pan=(.055,.06,.085),largo=0,pelo=(.05,.03,.018),pl=0)}
SK=A([.50,.315,.225])
def lap(n,F):
    e=np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]);e=np.concatenate([e,e[:,::-1]]);m=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr();m.data[:]=1;d=A(m.sum(1)).ravel();return m,np.maximum(d,1)
def vn(v,F):
    n=np.zeros_like(v);c=np.cross(v[F[:,2]]-v[F[:,0]],v[F[:,3]]-v[F[:,1]])
    for j in range(4):np.add.at(n,F[:,j],c)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def viste(k):
    c=CH[k];v=cuerpo(*c['b']);v*=c['alto']/v[np.unique(FB),2].max();bo,W=M.rig(v);nm=list(W);D=np.zeros((len(v),len(nm)),'f4')
    for j,b in enumerate(nm):
        l=A(W[b])
        if len(l):D[l[:,0].astype(int),j]+=l[:,1]
    g=lambda *p:D[:,[i for i,b in enumerate(nm) if b.startswith(p)]].sum(1)
    tor=g('spine','clavicle','shoulder','breast','root');br=g('upperarm01');br2=g('upperarm02');pi=g('pelvis','upperleg01','upperleg02');pb=g('lowerleg');pie=g('foot','toe');cab=g('head','neck','jaw','eye','oris','orbi','levator','temporalis','risorius','tongue','special')
    cin=bo['spine05']['h'][2]-.01;x,y,z=v.T;ne=bo['neck01']['h'];nu=(z>ne[2]-.005)&(np.abs(y)<.075)
    rem=((tor+pi>.5)|(br+tor+.6*br2>.55))&(z>cin-(.115 if k not in('nena','nene') else .075))&~nu&(cab<.35);pan=(((pi+tor>.5)&(pie<.3))|((c['largo']==1)&(pi+pb>.45)&(pie<.35)))&~rem&(z<cin+.05);zap=pie>.45
    m,d=lap(len(v),FB);n=vn(v,FB);o=v.copy();ro=(rem|pan)
    for _ in range(9):q=(m@o)/d[:,None];o=np.where(ro[:,None],o*.45+q*.55,o)
    of=np.where(rem,.016,np.where(pan,.019,np.where(zap,.008,0.)));o=o+n*of[:,None];col=np.tile(SK,(len(v),1));rg=np.random.default_rng(3);
    pt=np.zeros(len(v),int);pt[rem]=1;pt[pan]=2;pt[zap]=3;col[rem]=c['rem'];col[pan]=c['pan'];col[zap]=(.42,.42,.41) if k in('nene','nena','mujer') else (.035,.028,.022)
    # pelo: casco sobre el craneo
    h=bo['head']['h'];top=v[np.unique(FB),2].max();hh=top-h[2];u=(z-h[2])/hh;fx=(x-h[0])/hh;hr=(cab>.6)&((u>.80-.10*(fx<.35))|((fx<.12)&(u>.10))|((fx<.32)&(u>.55)))&~((np.abs(y)>.32*hh)&(u<.62)&(fx>-.1));o[hr]+=n[hr]*(.020+.007*np.sin(v[hr]@A([[170.,60,90]]).T))*(c['alto']/1.7);col[hr]=c['pelo'];pt[hr]=4
    U=np.unique(FB);mp=np.full(len(v),-1);mp[U]=np.arange(len(U));Fs=[mp[FB]];Vs=[o[U]];Cs=[col[U]];Ps=[pt[U]];ids=[U];ext=[]
    if c.get('falda'):
        K=np.unique(FK);s=v.copy();s[K]+=0;zk=v[K,2];mq=np.full(len(v),-1);b=sum(len(q) for q in Vs);kp=K[zk>bo['lowerleg01.L']['h'][2]-.04];mq[kp]=np.arange(len(kp))+b;f=mq[FK];f=f[(f>=0).all(1)];Fs.append(f);Vs.append(v[kp]);Cs.append(np.tile(c['pan'],(len(kp),1)));Ps.append(np.full(len(kp),1));ids.append(kp)
    if c['pl']:  # pelo largo / colita: gota pegada a la cabeza
        th=np.linspace(0,math.pi,9);ph=np.linspace(0,2*math.pi,12,endpoint=False);L_=(.30 if c['pl']==2 else .17)*c['alto']/1.7;w=(.082 if c['pl']==2 else .036)*c['alto']/1.7;q=A([[math.sin(a)*math.cos(p)*w*.55,math.sin(a)*math.sin(p)*w,math.cos(a)*L_/2] for a in th for p in ph]);q+=[h[0]-(.62 if c['pl']==2 else .80)*hh*.62,0,h[2]+hh*(.50 if c['pl']==2 else .56)-L_/2+.05];f=A([[i*12+j,(i+1)*12+j,(i+1)*12+(j+1)%12,i*12+(j+1)%12] for i in range(8) for j in range(12)]);b=sum(len(a) for a in Vs);Fs.append(f+b);Vs.append(q);Cs.append(np.tile(c['pelo'],(len(q),1)));Ps.append(np.full(len(q),4));ids.append(np.full(len(q),-1))
    V=np.vstack(Vs);I=np.concatenate(ids);WW=np.zeros((len(V),len(nm)),'f4');WW[I>=0]=D[I[I>=0]];jh=nm.index('head');WW[I<0,jh]=1
    if c.get('falda'):
        k_=pt.size;a=len(U);b=a+len(ids[1]);pv=[i for i,q in enumerate(nm) if q.startswith('pelvis')] or [nm.index('root')];sk=WW[a:b];sk*=.55;sk[:,nm.index('root')]+=.45
    s_=WW.sum(1);WW[s_<1e-5,jh]=1;WW/=WW.sum(1,keepdims=True);return dict(V=V,F=np.vstack(Fs),C=np.vstack(Cs),P=np.concatenate(Ps),W=WW,nm=nm,bo=bo)
R_=lambda a:math.radians(a)
cs=lambda k,v:CubicSpline(k+[1.],v+[v[0]],bc_type='periodic')
KT=[0,.15,.30,.45,.60,.80];COR=(cs(KT,[46,32,6,-26,-14,28]),cs(KT,[62,18,36,16,88,104]));CAM=(cs(KT,[25,18,2,-18,-8,20]),cs(KT,[4,15,8,12,46,56]))
def pose(H,kind,ph):
    bo=H['bo'];p=P(bo);w=2*math.pi*ph
    if kind in('corre','camina'):
        T,K=COR if kind=='corre' else CAM;inc=11 if kind=='corre' else 3;p.R['spine05']=M.rot((0,1,0),inc)
        for s,sg,o in(('L',1,0),('R',-1,.5)):
            q=(ph+o)%1;a,k=float(T(q)),float(K(q));p.aim('upperleg01.'+s,'lowerleg01.'+s,(math.sin(R_(a)),sg*.03,-math.cos(R_(a))));b=a-k;p.aim('lowerleg01.'+s,'foot.'+s,(math.sin(R_(b)),sg*.01,-math.cos(R_(b))));ft=A([math.cos(R_(b*.45)),sg*.08,-.42+math.sin(R_(b*.45))]);p.aim('foot.'+s,'toe1-1.'+s,ft)
            ar=float(T((q+.5)%1))*(.85 if kind=='corre' else .75)-(8 if kind=='corre' else 2);eb=78 if kind=='corre' else 18;p.aim('upperarm01.'+s,'lowerarm01.'+s,(math.sin(R_(ar)),sg*.20,-math.cos(R_(ar))));p.aim('lowerarm01.'+s,'wrist.'+s,(math.sin(R_(ar+eb)),-sg*.12,-math.cos(R_(ar+eb))))
        p.add('neck02',(0,1,0),-inc*.9)
    else:
        for s,sg in(('L',1),('R',-1)):
            p.aim('upperleg01.'+s,'lowerleg01.'+s,(.02,sg*.055,-1));p.aim('lowerleg01.'+s,'foot.'+s,(-.03,sg*.015,-1));up=kind=='festeja' or (kind=='saludo' and s=='R')
            if up:
                a=(26*math.sin(w+(.8 if s=='L' else 0)));p.aim('clavicle.'+s,'upperarm01.'+s,(-.02,sg*.93,.34));p.aim('upperarm01.'+s,'lowerarm01.'+s,(.16,sg*(.58+.06*math.sin(w)),.80));p.aim('lowerarm01.'+s,'wrist.'+s,(.10,sg*(.10)+math.sin(R_(a)),math.cos(R_(a))));p.aim('wrist.'+s,'finger3-1.'+s,(.10,sg*.10+1.2*math.sin(R_(a)),1))
            else:p.aim('upperarm01.'+s,'lowerarm01.'+s,(.02,sg*.20,-.97));p.aim('lowerarm01.'+s,'wrist.'+s,(.24,sg*.02,-.97))
        p.add('spine03',(0,0,1),3*math.sin(w));p.add('head',(0,1,0),-9)
    Mx=p.fk((0,0,1.));nm=H['nm'];I=np.eye(3);Rm=A([Mx[b][0] if b in Mx else I for b in nm]);Tm=A([Mx[b][1] if b in Mx else np.zeros(3) for b in nm]);v=np.einsum('nb,bij,nj->ni',H['W'],Rm,H['V'],optimize=True)+H['W']@Tm;v[:,2]-=np.percentile(v[:,2],.15)
    if kind=='corre':v[:,2]+=.06*max(0,math.sin(4*math.pi*(ph-.44)))
    return v
SET={'hombre':dict(saludo=8,camina=10),'mujer':dict(saludo=8,camina=10),'vestido':dict(festeja=8,camina=10),'abuelo':dict(saludo=8,camina=10),'nena':dict(corre=10,festeja=8),'nene':dict(corre=10,festeja=8)}
if __name__=='__main__':
    O={}
    for k in CH:
        H=viste(k);O[k+'_F']=H['F'];O[k+'_C']=H['C'].astype('f4');O[k+'_P']=H['P']
        for s,n in SET[k].items():O[f'{k}_{s}']=A([pose(H,s,i/n) for i in range(n)],'f4')
        print(k,len(H['V']),'alto',H['V'][:,2].max().round(2),round(time.time()-t0,1),flush=True)
    np.savez(S+'gente.npz',**O)
