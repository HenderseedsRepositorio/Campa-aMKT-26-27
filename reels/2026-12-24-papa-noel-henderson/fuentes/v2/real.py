# Papa Noel mas real: piel con tono y poros, cejas visibles, pano de lana oscuro con uso, guantes mate, barba con canas
import bpy
def _mat(n):return [m for m in bpy.data.materials if m.name.split('.')[0]==n and m.node_tree]
def _bs(m):return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def _por(m,sock,col):
    """multiplica lo que entra a un color"""
    t=m.node_tree;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';I=[i for i in x.inputs if i.type=='RGBA'];x.inputs[0].default_value=1
    if sock.links:t.links.new(sock.links[0].from_socket,I[0])
    else:I[0].default_value=sock.default_value
    I[1].default_value=(*col,1);o=next(q for q in x.outputs if q.type=='RGBA');t.links.new(o,sock);return x,I[1]
def aplicar():
    for m in _mat('piel'):
        b=_bs(m);_por(m,b.inputs['Base Color'],(.80,.69,.66));b.inputs['Subsurface Weight'].default_value=.18;b.inputs['Specular IOR Level'].default_value=.5
        for q in m.node_tree.nodes:
            if q.type=='BUMP':q.inputs['Strength'].default_value=min(1,q.inputs['Strength'].default_value*2.4)
    for m in _mat('pano'):
        b=_bs(m);t=m.node_tree;x,c=_por(m,b.inputs['Base Color'],(1,1,1));n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.65
        co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],n.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.70;r.color_ramp.elements[0].color=(.30,.26,.28,1);r.color_ramp.elements[1].color=(.66,.60,.60,1);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],c)
        b.inputs['Sheen Weight'].default_value=.30;b.inputs['Sheen Tint'].default_value=(1,.18,.15,1);b.inputs['Roughness'].default_value=.92
    for m in _mat('cuero_n'):
        b=_bs(m);b.inputs['Coat Weight'].default_value=.0;b.inputs['Specular IOR Level'].default_value=.35
        for l in list(b.inputs['Roughness'].links):m.node_tree.links.remove(l)
        b.inputs['Roughness'].default_value=.52
    for nm,c in(('barba',(.80,.78,.76)),('pelo_b',(.84,.82,.80))):
        for m in _mat(nm):
            b=_bs(m);_por(m,b.inputs['Base Color'],c);b.inputs['Emission Strength'].default_value=0
            tr=next(q for q in m.node_tree.nodes if q.type=='BSDF_TRANSLUCENT');_por(m,tr.inputs['Color'],c)
    for o in bpy.data.objects:
        if o.name.split('.')[0]=='cejas':
            m=o.data.materials[0].copy();m.name='ceja_gris';_por(m,_bs(m).inputs['Base Color'],(.80,.78,.75));o.data.materials[0]=m
