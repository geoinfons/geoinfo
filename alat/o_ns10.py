import planetary_computer as pc,pystac_client,rasterio,numpy as np,json
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from PIL import Image
n=json.load(open('izlaz/ns.json'));x0,y0=n['w'];x1,y1=x0+n['W'],y0+n['H'];W=n['W']//9;H=n['H']//9;T=from_bounds(x0,y0,x1,y1,W,H)
c=pystac_client.Client.open('https://planetarycomputer.microsoft.com/api/stac/v1',modifier=pc.sign_inplace)
s=[i for i in c.search(collections=['sentinel-2-l2a'],bbox=(19.74,45.19,19.95,45.31),datetime='2026-08-01/2026-08-31',query={'eo:cloud_cover':{'lt':5},'s2:mgrs_tile':{'eq':'34TDR'}}).items()];s.sort(key=lambda i:i.properties['eo:cloud_cover'])
for i in s:
    A=[]
    for k in ('B04','B03','B02'):
        o=np.zeros((H,W),'float32')
        with rasterio.open(i.assets[k].href) as d: reproject(rasterio.band(d,1),o,dst_transform=T,dst_crs='EPSG:32634',resampling=Resampling.cubic)
        A.append(o)
    if (A[0]>0).mean()<.999: continue
    a=np.stack(A,-1)-1000;a=np.clip((a-100)/2400,0,1)**.75*255*np.array([.97,.99,1.03]);Image.fromarray(np.clip(a,0,255).astype('uint8')).save('izlaz/slike/ns10.jpg',quality=82);print(i.id,W,H);break
