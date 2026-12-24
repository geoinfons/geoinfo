import planetary_computer as pc,pystac_client,rasterio,numpy as np,osmnx as ox,json,requests,io
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from PIL import Image
c=pystac_client.Client.open('https://planetarycomputer.microsoft.com/api/stac/v1',modifier=pc.sign_inplace)

s=[i for i in c.search(collections=['sentinel-2-l2a'],bbox=(19.7,45.15,20,45.35),datetime='2026-06-15/2026-09-10',query={'eo:cloud_cover':{'lt':6},'s2:mgrs_tile':{'eq':'34TDR'}}).items()];s.sort(key=lambda i:i.properties.get('s2:nodata_pixel_percentage',0)+i.properties['eo:cloud_cover']);print([(i.id,i.properties['eo:cloud_cover'],i.properties.get('s2:nodata_pixel_percentage')) for i in s[:4]])
with rasterio.open(s[0].assets['visual'].href) as d: a=d.read(out_shape=(3,1372,1372),resampling=Resampling.average);Image.fromarray(a.transpose(1,2,0)).save('izlaz/slike/scena.jpg',quality=80)
import json;json.dump(s[0].id,open('izlaz/scena_id.json','w'))
