# compone los cuadros ya renderizados de una toma a 1080x1920: montaje1.py toma ini fin [paso]
import sys,os,time
T=sys.argv[1];M={'8':('c8','nub8',.45,.010,'s8'),'5r':('c5r','nub5',.50,.010,'s5r'),'1c':('c1c','nub1',.35,.012,'s1c'),'7':('c7','nub7',.45,.010,'s7'),'3a':('c3a','nub3a',.55,.010,'s3a'),'1b':('c1b','nub1',.35,.012,'s1b'),'2':('c2','nub2',.55,.010,'s2'),'3':('c3','nub3',.55,.010,'s3'),'4':('c4','nub4',.45,.010,'s4'),'5':('c5','nub5',.50,.010,'s5')}[T]
s=open(M[0]+'.py').read();exec(compile(s[:s.rindex("if __name__")],M[0],'exec'));cv2.setNumThreads(2);os.makedirs(ROOT+'fin',exist_ok=True)
for f in range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1):
    o=f'{ROOT}fin/{M[4]}_{f:04d}.png'
    if os.path.exists(o) or not os.path.exists(f'{ROOT}fr/{M[4]}_{f:04d}.exr') or (T[0]=='5' and not os.path.exists(f'{ROOT}fr/s5g_{f:04d}.exr')):continue
    t0=time.time();globals()[M[1]]([f],540,960);a=final(frame(f,1080,1920,540,960),M[2],grano=M[3],seed=f+1000*ord(T[0]));cv2.imwrite(o+'.p.png',a[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,2]);os.rename(o+'.p.png',o)
    for q in(f'{M[4]}_{f}.bin',f'{M[4]}z{f}.bin'):
        if os.path.exists(ROOT+'nub/'+q):os.remove(ROOT+'nub/'+q)
    print(f,round(time.time()-t0,1),flush=True)
