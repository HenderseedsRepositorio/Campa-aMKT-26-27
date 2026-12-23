import sys,rasterio,numpy as np,math
from rasterio.warp import transform
from rasterio.windows import Window
from scipy.ndimage import map_coordinates
from PIL import Image
l,tag=sys.argv[1:3]
lat0,lon0=-36.301954,-61.7139204
with rasterio.open('https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/20/H/PE/'+l+'/TCI.tif') as d:
  a=d.read(window=Window(0,0,3300,3700))
  B=d.bounds;C=d.crs
for name,H,px in(('far',16000,16),('near',4096,4)):
    n=2*H//px;g=(np.arange(n)+.5)*px-H;E,Sx=np.meshgrid(g,g)
    lon=lon0+E/(111320*math.cos(math.radians(lat0)));la=lat0-Sx/110950
    X,Y=transform('EPSG:4326',C,lon.ravel().tolist(),la.ravel().tolist())
    cx=(np.array(X)-B.left)/10-.5;ry=(B.top-np.array(Y))/10-.5
    o=np.stack([map_coordinates(b.astype('f4'),[ry,cx],order=3 if px<10 else 1,mode='reflect').reshape(n,n) for b in a],-1).clip(0,255).astype('uint8')
    Image.fromarray(o).save(f'sat_{name}_{tag}.png')
