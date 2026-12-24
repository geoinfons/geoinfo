import geopandas as gpd,requests,zipfile,io
u=['https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_eu_shp.zip','https://data.hydrosheds.org/file/hydrorivers/HydroRIVERS_v10_eu_shp.zip','https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_eu.gdb.zip']
for q in u:
    r=requests.get(q,timeout=900,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36','Referer':'https://www.hydrosheds.org/products/hydrorivers','Accept':'*/*'});print(q,r.status_code,len(r.content))
    if r.ok: break
open('/tmp/hr.zip','wb').write(r.content);zipfile.ZipFile('/tmp/hr.zip').extractall('/tmp/hr')
import glob;f=glob.glob('/tmp/hr/**/*.shp',recursive=True)[0]
g=gpd.read_file(f,bbox=(8,42,30.5,50.6));print(g.shape,list(g.columns));print(g.drop(columns='geometry').head(3).to_string())
d=g[g.NEXT_DOWN==0].sort_values('UPLAND_SKM',ascending=False).head(3);print(d.drop(columns='geometry').to_string())
m=d.iloc[0].MAIN_RIV;b=g[g.MAIN_RIV==m];print('sliv Dunava',len(b));print(b.ORD_FLOW.value_counts().sort_index());print(b.ORD_STRA.value_counts().sort_index())
b[['HYRIV_ID','NEXT_DOWN','UPLAND_SKM','DIS_AV_CMS','ORD_STRA','ORD_FLOW','DIST_DN_KM','LENGTH_KM','geometry']].to_parquet('/tmp/dunav.parquet')
x=b[(b.UPLAND_SKM>=1500)].copy();print('>=1500',len(x))
s=b.cx[18.6:23.2,42:46.3];print('Srbija bbox',len(s),(s.UPLAND_SKM>=60).sum(),(s.UPLAND_SKM>=30).sum())
import json
def out(df,tol,fn):
    ids={i:k for k,i in enumerate(df.HYRIV_ID)};L=[]
    for r in df.itertuples():
        c=[(round(p[0],3),round(p[1],3)) for p in r.geometry.simplify(tol).coords]
        L.append([ids.get(r.NEXT_DOWN,-1),round(r.UPLAND_SKM),round(r.DIS_AV_CMS,1),r.ORD_STRA,round(r.DIST_DN_KM),round(r.LENGTH_KM,1),[v for p in c for v in p]])
    json.dump(L,open(fn,'w'),separators=(',',':'));print(fn,len(L))
out(x,.01,'izlaz/dunav_sliv.json')
h=b[(b.UPLAND_SKM>=1500)|b.HYRIV_ID.isin(s[s.UPLAND_SKM>=60].HYRIV_ID)];out(h,.004,'izlaz/dunav_srbija.json')
