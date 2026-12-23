from hair import *
import pueblo_b as PB
SHI=[(.62,.60,.55),(.035,.10,.26),(.50,.030,.035),(.70,.42,.05),(.05,.20,.11),(.10,.10,.11),(.55,.26,.33),(.16,.33,.42),(.60,.55,.40)];PAN=[(.045,.075,.15),(.075,.078,.09),(.17,.13,.085),(.030,.032,.040),(.34,.31,.26)]
def mat_gente():
    n=newmat('gente');a=n.attr('col');p=n('SeparateColor',Color=n.attr('par'));r=n('ObjectInfo').outputs['Random'];r2=n.math('FRACT',n.math('MULTIPLY',r,7.31))
    def rmp(x,L):
        c=n.ramp(x,[(i/len(L),q) for i,q in enumerate(L)]);n.m.node_tree.nodes[-1].color_ramp.interpolation='CONSTANT';return c
    c=n.mix(p.outputs[0],a,rmp(r,SHI));c=n.mix(p.outputs[1],c,rmp(r2,PAN));f=n.noise(9,3,.6,v=n.obj());c=n.mix(.45,c,n.mix(f,(.66,)*3,(1.3,)*3),'MULTIPLY');L,_=PB.lum(n,0,0);b=n('BsdfPrincipled',Base_Color=c,Roughness=.82,i={'Specular IOR Level':.25});PB.lit(n,b,c,L,PB.LK*.5);n.m.cycles.emission_sampling='NONE';return n.out(b)
def carga(fases=None):
    Z=np.load(S+'gente.npz');m=mat_gente();o={}
    for k in Z.files:
        q=k.rsplit('_',1)
        if q[1] in('F','C','P'):continue
        F,C,P=Z[q[0]+'_F'],Z[q[0]+'_C'],Z[q[0]+'_P'];pa=np.c_[(P==1)&(q[0] not in('vestido',)),(P==2)&(q[0] not in('vestido','nena')),0*P,1+0*P].astype('f4')
        for i,v in enumerate(Z[k]):c=coll(f'G_{k}_{i}',False);mesh(f'g_{k}_{i}',v,F,m,attrs={'col':np.c_[C,np.ones(len(C))],'par':pa},c=c);o[(q[0],q[1],i)]=c
    return o
NP={'saludo':8,'festeja':8,'camina':10,'corre':10};HZ={'saludo':1.05,'festeja':1.5,'camina':.95,'corre':1.85}
class Gente:
    """L: lista de dict(q=personaje, a=(x,y) inicio, b=(x,y) destino o None, t0, v, fin=estado final, ini=estado inicial)"""
    def __init__(s,L,mira):
        s.L=L;s.C=carga();s.o=[];s.mira=mira;r=np.random.default_rng(6);s.f=r.random(len(L));s.e=r.uniform(.95,1.06,len(L));sc=bpy.context.scene.collection
        for i in range(len(L)):o=bpy.data.objects.new(f'per{i}',None);o.instance_type='COLLECTION';sc.objects.link(o);s.o.append(o)
    def set(s,t):
        for i,(o,p) in enumerate(zip(s.o,s.L)):
            a=np.array(p['a'],float);PF='festeja' if p['q'] in('nena','nene','vestido') else 'saludo';st=p.get('ini',PF);pos=a;m=np.array(s.mira(t));d=m[:2]-a;z=0.
            if p.get('b') is not None and t>p['t0']:
                b=np.array(p['b'],float);l=np.linalg.norm(b-a);q=p['v']*(t-p['t0']-.25*(1-math.exp(-4*(t-p['t0']))));st='corre' if p['v']>2.6 else 'camina'
                if q<l:pos=a+(b-a)*q/l;d=b-a
                else:pos=b;st=p.get('fin',PF);d=m[:2]-b
            ph=(t*HZ[st]*(1+.12*(s.f[i]-.5))+s.f[i])%1
            if st=='festeja' and p['q'] in('nena','nene'):z=.20*abs(math.sin(math.pi*(t*1.9+s.f[i])))
            o.instance_collection=s.C[(p['q'],st,int(ph*NP[st])%NP[st])];o.location=(pos[0],pos[1],z);o.rotation_euler=(0,0,math.atan2(d[1],d[0]));o.scale=(s.e[i],)*3
if __name__=='__main__':
    reset();setup(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]));world(S+'tex/dusk.exr',1.6,0);light('AREA',(6,-6,5),700,(1,.75,.5),3,(0,0,1));v=np.array([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],float);mesh('p',v,[[0,1,2,3]],pbr('p',(.06,.09,.03),.95),smooth=False);C=carga();sc=bpy.context.scene.collection
    K=[('hombre','saludo',1),('mujer','saludo',3),('vestido','festeja',2),('abuelo','saludo',5),('nena','festeja',1),('nene','festeja',4),('hombre','camina',1),('mujer','camina',6),('nena','corre',1),('nena','corre',4),('nene','corre',7),('nene','corre',2)]
    for i,k in enumerate(K):o=bpy.data.objects.new(f'x{i}',None);o.instance_type='COLLECTION';o.instance_collection=C[k];sc.objects.link(o);o.location=(-(i//6)*2.2,(i%6-2.5)*-1.05+(i//6)*.4,0);o.rotation_euler=(0,0,math.radians(-25 if i<6 else -60))
    camera((7.5,-1.5,1.6),(0,0,.95),42);shoot(S+'v.png')
