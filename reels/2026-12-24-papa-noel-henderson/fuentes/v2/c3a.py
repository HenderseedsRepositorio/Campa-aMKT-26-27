from comp import *
_s=open(S+'c3.py').read();exec(_s[_s.index('import geo4'):_s.index("if __name__")].replace("fr/s3_{f:04d}.exr","fr/s3a_{f+NA:04d}.exr").replace("9500,.94,.80","9500+20000*ease(-t/5),.94-.22*ease(-t/5),.80").replace("chispas(x,c,z,t,pose3,R)","chispas(x,c,z,t,lambda q:pose3(t)+R@np.array([V3*(q-t),0,0]),R)"))
_f3=frame
def nub3a(F,W,H,tag='s3a'):nub3([f-NA for f in F],W,H,tag)
def frame(f,W,H,nw,nh,ow=OW,oh=OH,tag='s3a'):return _f3(f-NA,W,H,nw,nh,ow,oh,tag)
if __name__=='__main__':
    F=[int(v) for v in sys.argv[1].split(',')];W,H=int(sys.argv[2]),int(sys.argv[3]);nub3a(F,540,960);out=[]
    for f in F:out.append(cv2.resize(final(frame(f,W,H,540,960,W,H),.55,seed=f),(540,960),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.concatenate(out,1)).save(S+'v.jpg',quality=92)
