# une las tomas con fundidos cortos, pone los textos y codifica. armar.py salida.mp4 [solo=t1,t2,...]
import sys,os,subprocess,numpy as np,cv2
from textos5 import *
R='/tmp/claude-0/s/039252651263/scratchpad/';FPS=24;H=722/24;C=dict(a=(.4,4.0),v=(15.4,20.4),l=(H+.4,H+3.3),F=H+6.35);X=8
N=dict(s1c=124,s2=80,s3a=168,s3=192,s5=190,s8=228);ini={};k=0
for q in('s1c','s2','s3a','s3','s5','s8'):ini[q]=k;k+=N[q]-(0 if q=='s3a' else X)   # s3a y s3 son la misma toma: sin fundido
TOT=k+X
S5=os.environ.get('S5','s5')
def img(q,f):
    q=S5 if q=='s5' else q
    p=f'{R}fin/{q}_{f:04d}.png';i=cv2.imread(p)
    if i is None:raise SystemExit('FALTA '+p)
    return i[...,::-1].astype('f4')/255
def cuadro(n):
    L=[(q,n-ini[q]) for q in ini if 0<=n-ini[q]<N[q]];o=img(*L[0])
    if len(L)>1:u=(L[1][1]+1)/(X+1);u=u*u*(3-2*u);o=o*(1-u)+img(*L[1])*u
    t=n/FPS;textos(o,t,C);o*=min(1,.55+t/.35)*1.;return (o.clip(0,1)*255+.5).astype('u1')
if __name__=='__main__':
    print('inicios',{q:round(v/FPS,2) for q,v in ini.items()},'total',TOT,TOT/FPS)
    if len(sys.argv)>2:
        Image.fromarray(np.concatenate([cv2.resize(cuadro(int(float(t)*FPS)),(540,960),interpolation=cv2.INTER_AREA) for t in sys.argv[2].split(',')],1)).save(R+'b3d/v.jpg',quality=92);raise SystemExit
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r {FPS} -i - -i {R}mus3.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset slow -crf 19 -maxrate 13M -bufsize 20M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -t {TOT/FPS} -movflags +faststart {sys.argv[1]}'.split(),stdin=subprocess.PIPE)
    for n in range(TOT):p.stdin.write(cuadro(n).tobytes())
    p.stdin.close();print('ffmpeg',p.wait())
