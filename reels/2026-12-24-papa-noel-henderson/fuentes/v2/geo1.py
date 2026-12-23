# toma 1: primer plano que se sostiene, despues retrocede por el costado de los renos con el trineo siempre en cuadro
import numpy as np,math
from geo4 import ease
N1=124;TH=1.45
_BX=np.array([(x,y,z) for x in(-1.25,1.2) for y in(-.85,.85) for z in(.05,1.75)])
def _ray(d):
    f=d/np.linalg.norm(d);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);return f,r,np.cross(r,f)
def cam1(fr):
    t=fr/24.;D=N1/24.-1/24.;h=min(1,t/TH);u=max(0,min(1,(t-TH*.72)/(D-TH*.72)));e=.022*ease(h)*1.+.978*(u**1.85*(1+.85*(1-u)));e=min(1,e)
    o=np.array([2.70+(21.4-2.70)*e,-1.92+.10*h-2.85*math.sin(min(1,e*1.25)*math.pi/2)+1.15*max(0,e-.45)/.55,2.06+.05*h+3.55*e**.8]);tg=np.array([.12+8.2*e**.85,-.05+.35*e,1.80-.32*e+.35*e*e]);le=51-1.*h-15*min(1,e*1.4)
    d=tg-o;w=ease((e-.05)/.10)
    if w>0:   # gira para que la cola del trineo quede a un margen fijo del borde izquierdo
        mg=.045+.155*ease((e-.25)/.7);tn=18/le*9/16.;yaw=math.atan2(d[1],d[0]);pit=math.asin(d[2]/np.linalg.norm(d));y2=yaw
        for _ in range(12):
            f,r,q=_ray(np.array([math.cos(y2)*math.cos(pit),math.sin(y2)*math.cos(pit),math.sin(pit)]));v=_BX-o;x=((v@r)/(v@f)/tn*.5+.5).min();y2-=(x-mg)*2*math.atan(tn)*.9*-1 if False else -(x-mg)*2*math.atan(tn)*-.9
        yaw=yaw*(1-w)+y2*w;d=np.array([math.cos(yaw)*math.cos(pit),math.sin(yaw)*math.cos(pit),math.sin(pit)])
    d=d/np.linalg.norm(d);return tuple(o),tuple(o+d*8),le
if __name__=='__main__':
    from PIL import Image,ImageDraw
    from tren_lay import LAY
    F=[0,17,34,44,54,64,76,90,106,123];im=Image.new('RGB',(180*len(F),320),(20,30,60));dr=ImageDraw.Draw(im)
    for i,fr in enumerate(F):
        o,g,le=cam1(fr);o=np.array(o);f,r,q=_ray(np.array(g)-o);tn=18/le
        def P(p):v=np.array(p)-o;return (90+(v@r)/(v@f)/tn*160+i*180,160-(v@q)/(v@f)/tn*160),v@f
        def bx(a,b,c):
            C=[P((x,y,z)) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]
            if min(k[1] for k in C)<.2:return
            X=[min(max(k[0][0],i*180),i*180+179) for k in C];Y=[k[0][1] for k in C];dr.rectangle((min(X),min(Y),max(X),max(Y)),outline=c)
        bx((-1.2,-.8,0),(2.0,.8,1.9),(255,60,50));bx((-.1,-.15,1.7),(.25,.15,2.15),(255,220,200))
        for d,y in LAY:bx((d-.9,y-.25,0),(d+1.3,y+.25,2.2),(150,200,120))
        dr.line((i*180,0,i*180,320),fill=(255,255,255));dr.text((i*180+4,4),str(fr),fill=(255,255,0))
    im.save('v.jpg')
