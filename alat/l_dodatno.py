import planetary_computer as pc,pystac_client,rasterio,numpy as np,osmnx as ox,json,requests,io
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from PIL import Image
c=pystac_client.Client.open('https://planetarycomputer.microsoft.com/api/stac/v1',modifier=pc.sign_inplace)
# udeo izgradjenog u Vojvodini, celije ~500 m
b=(18.85,44.60,21.60,46.20);W,H=440,365;T=from_bounds(*b,W,H);o=np.zeros((H,W),'float32')
for i in c.search(collections=['esa-worldcover'],bbox=b).items():
    if '2021' not in i.id: continue
    with rasterio.open(i.assets['map'].href) as s:
        k=8;a=s.read(1,out_shape=(s.height//k,s.width//k),resampling=Resampling.nearest);m=(a==50).astype('float32');t=s.transform*s.transform.scale(k,k)
        z=np.zeros((H,W),'float32');reproject(m,z,src_transform=t,src_crs=s.crs,dst_transform=T,dst_crs='EPSG:4326',resampling=Resampling.average);o=np.maximum(o,z);print(i.id)
np.save('izlaz/izgradjeno_vojv.npy',(o*255).astype('uint8'));print('izgradjeno',o.mean())
# pregled cele scene
s=[i for i in c.search(collections=['sentinel-2-l2a'],bbox=(19.7,45.1,20,45.3),datetime='2026-06-15/2026-09-10',query={'eo:cloud_cover':{'lt':5}}).items()];s.sort(key=lambda i:i.properties['eo:cloud_cover']);print([ (i.id,i.properties['eo:cloud_cover']) for i in s[:4]])
with rasterio.open(s[0].assets['visual'].href) as d: a=d.read(out_shape=(3,1100,1100),resampling=Resampling.average);Image.fromarray(a.transpose(1,2,0)).save('izlaz/scena.jpg',quality=80);print(d.shape,d.block_shapes[0],d.overviews(1))
# obala Boke
g=ox.features_from_bbox((18.40,42.35,18.80,42.55),{'natural':'coastline'});g=g[g.geom_type=='LineString'].to_crs(32634)
from shapely.ops import linemerge
from shapely.geometry import MultiLineString
m=linemerge(MultiLineString(list(g.geometry)));L=sorted(getattr(m,'geoms',[m]),key=lambda x:-x.length);print([round(x.length) for x in L[:5]]);json.dump([[round(x,1),round(y,1)] for x,y in L[0].simplify(3).coords],open('izlaz/boka.json','w'))
