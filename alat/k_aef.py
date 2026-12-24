import requests,geopandas as gpd,rasterio,numpy as np,os
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_bounds
from pyproj import Transformer
from shapely.geometry import box
os.environ['AWS_NO_SIGN_REQUEST']='YES'
for u in ('https://data.source.coop/tge-labs/aef/v1/annual/aef_index.parquet','https://s3.us-west-2.amazonaws.com/us-west-2.opendata.source.coop/tge-labs/aef/v1/annual/aef_index.parquet'):
    r=requests.get(u,timeout=300);print(u,r.status_code,len(r.content))
    if r.ok: open('/tmp/i.parquet','wb').write(r.content);break
g=gpd.read_parquet('/tmp/i.parquet');print(g.shape,list(g.columns));print(g.drop(columns='geometry').head(3).to_string())
b=(19.74,45.19,19.95,45.31)
s=g[g.intersects(box(*b))];print(s.drop(columns='geometry').to_string()[:3000]);s.drop(columns='geometry').to_csv('izlaz/aef_idx.csv')
y=s[s.year==s.year.max()] if 'year' in s else s
t=Transformer.from_crs(4326,32634,always_xy=True);x0,y0=t.transform(b[0],b[1]);x1,y1=t.transform(b[2],b[3]);W=420;H=round(W*(y1-y0)/(x1-x0));T=from_bounds(x0,y0,x1,y1,W,H)
o=np.zeros((64,H,W),'float32')
for p in y.path if 'path' in y else y.iloc[:,0]:
    q=p.replace('s3://us-west-2.opendata.source.coop/','https://data.source.coop/');print(q)
    with rasterio.open(q) as d:
        print(d.shape,d.count,d.dtypes[0],d.crs,d.overviews(1),d.transform);z=np.zeros_like(o);reproject(rasterio.band(d,list(range(1,65))),z,dst_transform=T,dst_crs='EPSG:32634',resampling=Resampling.average if d.transform.e<0 else Resampling.nearest,src_nodata=-128,dst_nodata=0);o=np.where(o==0,z,o)
print(o.min(),o.max(),(o==0).mean());np.savez_compressed('izlaz/aef_ns.npz',x=np.round(o).astype('int8'))
