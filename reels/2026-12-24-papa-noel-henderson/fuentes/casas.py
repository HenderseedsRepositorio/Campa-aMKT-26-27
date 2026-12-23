import requests,re,json,time,struct,io
from concurrent.futures import ThreadPoolExecutor
import pyarrow.parquet as pq, pyarrow as pa, shapely.wkb as W
t0=time.time();B='https://overturemaps-us-west-2.s3.amazonaws.com/';ss=requests.Session()
ks=[];tok=''
while True:
    x=ss.get(B,params={'list-type':'2','prefix':'release/2026-12-16.0/theme=buildings/type=building/',**({'continuation-token':tok} if tok else {})}).text
    ks+=list(zip(re.findall('<Key>(.*?)</Key>',x),map(int,re.findall('<Size>(.*?)</Size>',x))))
    m=re.search('<NextContinuationToken>(.*?)</Next',x)
    if not m:break
    tok=m[1]
print(len(ks),'archivos')
class F(io.RawIOBase):
    def __init__(s,k,n):s.k=k;s.n=n;s.p=0
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def read(s,n=-1):
        if n<0:n=s.n-s.p
        if n==0:return b''
        for a in range(4):
            r=requests.get(B+s.k,headers={'Range':f'bytes={s.p}-{s.p+n-1}'},timeout=60)
            if r.status_code==206:break
        s.p+=len(r.content);return r.content
X0,X1,Y0,Y1=-61.76,-61.67,-36.345,-36.265
def meta(kn):
    f=pq.ParquetFile(F(*kn));md=f.metadata;hit=[]
    names=[md.schema.column(i).path for i in range(md.num_columns)]
    ix={n:names.index('bbox.'+n) for n in('xmin','xmax','ymin','ymax')}
    for g in range(md.num_row_groups):
        st={n:md.row_group(g).column(i).statistics for n,i in ix.items()}
        if st['xmin'].min<X1 and st['xmax'].max>X0 and st['ymin'].min<Y1 and st['ymax'].max>Y0:hit.append(g)
    return kn,hit
out=[]
with ThreadPoolExecutor(24) as ex:hits=[h for h in ex.map(meta,ks) if h[1]]
print(hits,time.time()-t0)
def rd(a):
    kn,g=a;return pq.ParquetFile(F(*kn)).read_row_group(g,columns=['geometry','bbox','height','num_floors','names','class','sources']).to_pylist()
with ThreadPoolExecutor(8) as ex:
    for rows in ex.map(rd,[(k,g) for k,h in hits for g in h]):
        for r in rows:
            b=r['bbox']
            if b['xmin']>X0 and b['xmax']<X1 and b['ymin']>Y0 and b['ymax']<Y1:
                out.append([W.loads(r['geometry']).wkt,r['height'],r['num_floors'],(r['names'] or {}).get('primary'),r['class'],r['sources'][0]['dataset']])
json.dump(out,open('bld.json','w'));from collections import Counter
print(len(out),Counter(o[5] for o in out),[o[3] for o in out if o[3]],time.time()-t0)
