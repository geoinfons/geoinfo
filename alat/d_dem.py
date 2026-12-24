import rasterio,numpy as np,math
from rasterio.merge import merge
from rasterio.warp import reproject,Resampling,transform_bounds
from rasterio.transform import from_bounds
from pyproj import Transformer
def u(la,lo): return f'https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N{la:02d}_00_E{lo:03d}_00_DEM/Copernicus_DSM_COG_10_N{la:02d}_00_E{lo:03d}_00_DEM.tif'
A={'ns':(45.19,19.74,45.31,19.95,420),'fruska':(45.08,19.55,45.22,19.92,400),'vrsac':(45.05,21.28,45.22,21.60,320),'kopaonik':(43.18,20.70,43.36,20.95,320),'rtanj':(43.72,21.82,43.84,21.98,300),'djerdap':(44.55,22.20,44.72,22.55,320),'uvac':(43.35,19.88,43.50,20.05,300)}
for n,(a,b,c,d,W) in A.items():
    t=Transformer.from_crs(4326,32634,always_xy=True);x0,y0=t.transform(b,a);x1,y1=t.transform(d,c);H=round(W*(y1-y0)/(x1-x0));T=from_bounds(x0,y0,x1,y1,W,H)
    o=np.full((H,W),np.nan,'float32')
    for la in range(int(a),int(c)+1):
        for lo in range(int(b),int(d)+1):
            with rasterio.open(u(la,lo)) as s:
                q=np.full((H,W),np.nan,'float32');reproject(rasterio.band(s,1),q,dst_transform=T,dst_crs='EPSG:32634',dst_nodata=np.nan,resampling=Resampling.average);o=np.where(np.isnan(o),q,o)
    print(n,o.shape,'piksel',(x1-x0)/W,'min/max',np.nanmin(o),np.nanmax(o),np.isnan(o).sum(),(x0,y0,x1,y1));np.save(f'izlaz/dem_{n}.npy',np.round(o*4).astype('int16'))
