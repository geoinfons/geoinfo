import planetary_computer as pc,pystac_client,rasterio,numpy as np
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from pyproj import Transformer
c=pystac_client.Client.open('https://planetarycomputer.microsoft.com/api/stac/v1',modifier=pc.sign_inplace)
def grid(b,W):
    t=Transformer.from_crs(4326,32634,always_xy=True);x0,y0=t.transform(b[0],b[1]);x1,y1=t.transform(b[2],b[3]);H=round(W*(y1-y0)/(x1-x0));return from_bounds(x0,y0,x1,y1,W,H),H,W,(x1-x0)/W
def rd(h,G,rs):
    T,H,W,_=G;o=np.zeros((H,W),'float32')
    with rasterio.open(h) as s: reproject(rasterio.band(s,1),o,dst_transform=T,dst_crs='EPSG:32634',resampling=rs)
    return o
A={'ns':((19.74,45.19,19.95,45.31),420),'fruska':((19.55,45.08,19.92,45.22),640),'kopaonik':((20.70,43.18,20.95,43.36),640),'uvac':((19.88,43.35,20.05,43.50),512)}
for n,(b,W) in A.items():
    G=grid(b,W);it=[]
    for per in ('2026-06-15/2026-09-10','2025-06-15/2025-09-10'):
        s=list(c.search(collections=['sentinel-2-l2a'],bbox=b,datetime=per,query={'eo:cloud_cover':{'lt':10}}).items())
        s.sort(key=lambda i:i.properties['eo:cloud_cover']);D={}
        for i in s: D.setdefault((i.datetime.date(),i.properties.get('sat:relative_orbit')),[]).append(i)
        for k,v in sorted(D.items(),key=lambda q:np.mean([i.properties['eo:cloud_cover'] for i in q[1]])):
            t=np.max([rd(i.assets['B04'].href,G,Resampling.average) for i in v],0);print(n,k,len(v),(t>0).mean())
            if (t>0).mean()>.998: it=v;break
        if it: break
    B=['B02','B03','B04','B08','B11','B12'] if n=='ns' else ['B02','B03','B04']
    print(n,[i.id for i in it],G[3]);x=np.stack([np.max([rd(i.assets[k].href,G,Resampling.average) for i in it],0) for k in B]);x=np.clip(x-1000,0,None);np.savez_compressed(f'izlaz/s2_{n}.npz',x=x.astype('uint16'),id=it[0].id)
    if n=='ns':
        w=[k for k in c.search(collections=['esa-worldcover'],bbox=b).items()];w.sort(key=lambda k:str(k.datetime or k.properties.get('start_datetime')));print([k.id for k in w]);np.save('izlaz/wc_ns.npy',rd(w[-1].assets['map'].href,G,Resampling.mode).astype('uint8'))
