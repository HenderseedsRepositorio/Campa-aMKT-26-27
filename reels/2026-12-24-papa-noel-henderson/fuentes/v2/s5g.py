# segunda pasada de la toma 5: SOLO la gente, con ropa fija por persona (el resto de la escena tapa, no se ve). s5g.py W H spp ini:fin seguir
import sys;from s5 import *
def ropa(T):
    nt=bpy.data.materials['gente'].node_tree;ri=next(n for n in nt.nodes if n.type=='OBJECT_INFO');r=ri.outputs['Random']
    def at(k):a=nt.nodes.new('ShaderNodeAttribute');a.attribute_type='INSTANCER';a.attribute_name=k;return a.outputs['Fac']
    rem=[n for n in nt.nodes if n.type=='VALTORGB'];A,B=at('remera'),at('panta')
    con=[l.to_socket for l in r.links]
    for s in con:nt.links.new(A,s)
    fr=next(n for n in nt.nodes if n.type=='MATH' and n.operation=='FRACT');out=[l.to_socket for l in fr.outputs[0].links]
    for s in out:nt.links.new(B,s)
    for i,o in enumerate(T.gente.o):o['remera']=((i*4+2)%9+.5)/9;o['panta']=((i*3+1)%5+.5)/5
    for c in bpy.data.collections:
        if c.name.startswith('PASTO'):c.hide_render=True
def tapa(T):
    P={p.name for p in T.gente.o}
    for o in bpy.data.objects:
        if o.name.startswith('vidrio'):o.hide_render=True
        if not((o.type=='MESH' and any(m and m.name=='gente' for m in o.data.materials)) or o.name in P):o.is_holdout=True
if __name__=='__main__':
    a=sys.argv;W,H,spp=int(a[1]),int(a[2]),int(a[3]);T=escena5();ropa(T);K=Coches();FR=[int(x) for x in a[4].split(',')] if ':' not in a[4] else list(range(*[int(x) for x in a[4].split(':')]))
    for f in FR:
        out=S+f'../fr/s5g_{f:04d}.exr'
        if len(a)>5 and os.path.exists(out):continue
        setup(W,H,spp,film=True);cuadro5(T,K,f);tapa(T);camera(*V.cam5(f));t0=time.time();exr(out);print('>>>',f,round(time.time()-t0,1),flush=True)
