from common import *
from scipy.interpolate import splprep,splev
NF=20
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def M4(R,t):m=np.eye(4);m[:3,:3]=R;m[:3,3]=t;return Matrix(m.tolist())
def rodr(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
LAY=[(4.35,.66),(4.35,-.66),(6.85,.66),(6.85,-.66),(9.35,.66),(9.35,-.66),(11.85,.66),(11.85,-.66),(14.35,0)]
class Tren:
    def __init__(s,santa='saluda',luces=True,warm=1.0,parados=False):
        def lib(f,names):
            with bpy.data.libraries.load(S+f) as (a,b):b.collections=[n for n in a.collections if n in names]
            return b.collections
        sc=bpy.context.scene.collection;s.root=bpy.data.objects.new('TREN',None);sc.objects.link(s.root)
        for c in lib('sleigh.blend',['trineo']):
            sc.children.link(c)
            for o in c.objects:
                if o.parent is None:o.parent=s.root
        for c in lib(f'santa_{santa}_todo.blend',['santa']):
            sc.children.link(c)
            for o in c.objects:
                if o.parent is None:o.parent=s.root
            s.st={o.name.split('.')[0]:o for o in c.objects}
        s.R={c.name:c for c in lib('renos.blend',[f'R{i:02d}' for i in range(NF)])}
        if parados:s.R.update({c.name:c for c in lib('renos_st.blend',[f'R{i:02d}' for i in range(20,24)])})
        # guarda todas las fases vivas lejos de camara
        s.park=[]
        for i in range(0 if os.environ.get('SINPARK') else len(s.R)):
            o=bpy.data.objects.new(f'park{i}',None);o.instance_type='COLLECTION';o.instance_collection=s.R[f'R{i:02d}'];o.scale=(1e-4,)*3;o.location=(0,0,-5000);sc.objects.link(o)
        s.ren=[]
        for i in range(9):
            o=bpy.data.objects.new(f'reno{i}',None);o.instance_type='COLLECTION';o.instance_collection=s.R['R00'];sc.objects.link(o);s.ren.append(o)
        I=np.load(S+'reno_info.npz');s.info={k:I[k] for k in I.files}
        if parados:J=np.load(S+'reno_info_st.npz');s.info.update({k:J[k] for k in J.files})
        Z=np.load(S+('reno_st.npz' if parados else 'reno.npz'));s.ih=list(Z['N']).index('cabeza');s.MR,s.MT=Z['MR'],Z['MT']
        v,f=sphere((1.309,0,1.200),(.026,.036,.027),20,14);n_=newmat('roja');s.nz=mesh('rodolfo',v*np.array([1,1.0,1.0]),f,n_.out(n_('BsdfPrincipled',Base_Color=(.8,.02,.01),Roughness=.22,i={'Emission Color':(1,.012,.004,1),'Emission Strength':1.5,'Coat Weight':.6})));pl_=light('POINT',(0,0,0),3.0,(1,.06,.03),.03);pl_.parent=s.nz;pl_.location=(1.39,0,1.20);Q=np.load(S+f'santa_{santa}.npz');b=list(Q['bones']);s.cv=Q['cv'];s.el=Q['el'];s.neck=Q['neck'];s.hand=Q['wristL'];s.wf=Q['cd'][:,[i for i,n in enumerate(b) if n.endswith('.R') and n.startswith(('lowerarm','wrist','metacarpal','finger'))]].sum(1);s.saco=s.st['saco']
        n=newmat('soga');f_=n.noise(60,3);s.ms=n.out(n('BsdfPrincipled',Base_Color=n.mix(f_,(.11,.035,.018),(.22,.080,.040)),Roughness=.5));s.sg=None;s.rng=np.random.default_rng(2);s.off=s.rng.random(9)
        s.pl=[]
        if luces:
            for y in(1,-1):
                l=light('POINT',(.50,y*.78,1.10),5.5*warm,(1,.50,.18),.035);l.parent=s.root;s.pl.append(l)
        s.key=[]
    def set(s,t,path,wave=1.0,yaw=0,T=NF/24.,bob=1.0,look=0,nod=0,paso=None):
        """path(d) -> (pos, R) a d metros adelante del trineo"""
        p,R=path(0.);b=bob*np.array([0,0,.035*math.sin(2*math.pi*t*.55)]);R0=R@ry(-math.radians(1.1*bob)*math.sin(2*math.pi*t*.55+.8))@rx(math.radians(1.3*bob)*math.sin(2*math.pi*t*.37));p=p+b;s.root.matrix_world=M4(R0,p)
        # saludo
        a=wave*(math.radians(17)*math.sin(2*math.pi*t*1.15)-math.radians(4));Q=rodr((1,.10,.12),a);r=s.st['RFA'];r.rotation_euler=Matrix(Q.tolist()).to_euler();v=s.cv+s.wf[:,None]*((s.cv-s.el)@(Q-np.eye(3)).T);s.saco.data.vertices.foreach_set('co',v.astype('f4').ravel());s.saco.data.update()
        h=s.st['HEAD'];Rh_=rodr((0,0,1),math.radians(yaw+look+3*math.sin(2*math.pi*t*.31)))@rodr((0,1,0),math.radians(nod+2.2*math.sin(2*math.pi*t*.8+1)))@rodr((1,0,0),math.radians(2.0*math.sin(2*math.pi*t*.57)));h.rotation_euler=Matrix(Rh_.tolist()).to_euler()
        # renos
        L=[];W=lambda q,Rr,pp:np.asarray(q)@Rr.T+pp;ends={}
        for i,(d,y) in enumerate(LAY):
            ph=(t/T+s.off[i])%1;k=int(ph*NF+1e-6)%NF;k=paso(i,s.off[i]) if paso else k;pp,Rr=path(d);bb=np.array([0,0,.05*bob*math.sin(2*math.pi*(t*.45+s.off[i]))]);pp=pp+Rr@np.array([0,y,0])+bb;s.ren[i].instance_collection=s.R[f'R{k:02d}'];s.ren[i].matrix_world=M4(Rr,pp)
            for sd in(1,-1):ends[(i,'t',sd)]=W(s.info[f'{k}_tiro_{sd}'],Rr,pp);ends[(i,'r',sd)]=W(s.info[f'{k}_riend_{sd}'],Rr,pp)
            if i==8:
                a_=np.eye(3);Rh,Th=s.MR[k][s.ih],s.MT[k][s.ih];s.nz.matrix_world=M4(Rr@Rh,Rr@Th+pp)
        def rope(a,b,sag,r=.0085,n=26,mid=None):
            q=np.linspace(0,1,n)[:,None];P=np.asarray(a)*(1-q)+np.asarray(b)*q;P[:,2]-=(4*q*(1-q))[:,0]*sag;L.append(tube(P,r,7))
        cen=lambda d,z=.86:(lambda pr:pr[0]+pr[1]@np.array([0,0,z]))(path(d));bar=W([2.14,0,.72],R0,p);prev=bar
        nodes=[bar]+[cen(d) for d in(3.35,5.85,8.35,10.85,13.35)]
        for a_,b_ in zip(nodes[:-1],nodes[1:]):rope(a_,b_,.03,.013)
        for j in range(4):
            for q,sd in((0,-1),(1,1)):rope(nodes[j+1],ends[(j*2+q,'t',sd)],.02);rope(nodes[j],ends[(j*2+q,'t',-sd)],.05) if j==-1 else None
        for sd in(1,-1):rope(nodes[5],ends[(8,'t',sd)],.01)
        hd=W(s.hand+np.array([.02,0,-.01]),R0,p)
        for q,sd in((0,1),(1,-1)):
            fr=W([1.50,sd*.20,1.70],R0,p);c=spline(np.array([hd+np.array([0,0,0]),W([.95,sd*.12,1.50],R0,p),fr,W([2.6,sd*.36,1.52],R0,p),ends[(q,'r',sd)]]),60);L.append(tube(c,.0075,6))
            for j in range(3):rope(ends[(j*2+q,'r',sd)],ends[(j*2+2+q,'r',sd)],.10,.006)
            rope(ends[(6+q,'r',sd)],ends[(8,'r',sd)],.10,.006)
        v,f=joinm(L);o=mesh('sogas',v,f,s.ms)
        if s.sg:
            m=s.sg.data;bpy.data.objects.remove(s.sg);bpy.data.meshes.remove(m)
        s.sg=o
        # lamparas titilan apenas
        for j,l in enumerate(s.pl):l.data.energy=5.5*(1+.10*math.sin(t*13+j*2)+.06*math.sin(t*29+j))
def recta(pos,yaw=0,pitch=0,roll=0,curva=0):
    """trayecto recto/curvo: curva = 1/radio (giro a la izquierda +)"""
    pos=np.array(pos,float)
    def f(d):
        a=curva*d;h=yaw+a
        if abs(curva)<1e-6:q=np.array([math.cos(yaw)*d,math.sin(yaw)*d,0])
        else:q=np.array([(math.sin(yaw+a)-math.sin(yaw))/curva,(-math.cos(yaw+a)+math.cos(yaw))/curva,0])
        q[2]=math.tan(pitch)*d;return pos+q,rz(h)@ry(-pitch)@rx(roll)
    return f
def exr(path,z=True):
    """salida EXR lineal con Z"""
    sc=bpy.context.scene;vl=bpy.context.view_layer;vl.use_pass_z=z;r=sc.render;r.image_settings.media_type='MULTI_LAYER_IMAGE' if z else 'IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER' if z else 'OPEN_EXR';r.image_settings.color_depth='16';r.image_settings.exr_codec='ZIP';r.filepath=path[:-4]+'.parcial.exr';t=time.time();bpy.ops.render.render(write_still=True);os.replace(path[:-4]+'.parcial.exr',path);print('>>',os.path.basename(path),round(time.time()-t,1),'s',[l.split()[1][:-3] for l in open('/proc/self/status') if 'VmRSS' in l][0],'MB',flush=True)
