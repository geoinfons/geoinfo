import geopandas as gpd,json,re,io,requests,pandas as pd,networkx as nx,osmnx as ox,numpy as np
from shapely.ops import unary_union,linemerge
from shapely.geometry import box
from pyproj import Transformer
UA={'User-Agent':'Mozilla/5.0 geoinfons-edu/1.0'}
t=Transformer.from_crs(4326,32634,always_xy=True)
x0,y0=t.transform(19.765,45.225);x1,y1=t.transform(19.900,45.290);x0,y0,x1,y1=[round(v) for v in (x0,y0,x1,y1)];B=box(x0,y0,x1,y1)
C=t.transform(19.8451,45.2551)
def co(g):return [int(round(v)) for p in g.coords for v in (p[0]-x0,p[1]-y0)]
def geo(p):return ox.graph_to_gdfs(ox.load_graphml(p),nodes=False).to_crs(32634)
f=lambda v:v[0] if isinstance(v,list) else v
d=geo('izlaz/ns_drive.graphml');w=geo('izlaz/ns_walk.graphml')
K={'motorway':4,'trunk':4,'primary':4,'secondary':3,'tertiary':2,'unclassified':1,'residential':1,'living_street':1,'service':0,'pedestrian':0}
ul=[[],[],[],[],[]]
def dod(g,ks):
    for q in ks:
        L=[r.geometry for r in g.itertuples() if K.get(str(f(r.highway)).replace('_link',''),-1)==q]
        if not L: continue
        m=linemerge(unary_union(L));m=getattr(m,'geoms',[m])
        for l in m:
            l=l.intersection(B)
            for a in getattr(l,'geoms',[l]):
                if a.geom_type=='LineString' and a.length>(25 if q else 60): ul[q].append(co(a.simplify(2.5 if q else 4)))
dod(d,[1,2,3,4]);dod(w,[0]);print('ulice',[len(u) for u in ul])
o=gpd.read_parquet('izlaz/ns_objekti.parquet').to_crs(32634);o['geometry']=o.geometry.intersection(B);o=o[~o.is_empty]
def poly(s,amin,tol):
    u=unary_union(list(s.geometry[s.geom_type.isin(['Polygon','MultiPolygon'])].buffer(0)));R=[]
    for p in getattr(u,'geoms',[u]):
        if p.geom_type!='Polygon' or p.area<amin: continue
        p=p.simplify(tol)
        if p.geom_type!='Polygon': continue
        R.append(co(p.exterior));R+= [co(i) for i in p.interiors if box(*i.bounds).area>amin/2]
    return R
voda=poly(o[o.natural=='water'],4000,6);zel=poly(o[(o.leisure.isin(['park']))|(o.natural=='wood')|(o.landuse.isin(['forest','recreation_ground']))],3000,5)
r=o[(o.waterway=='river')&(o.geom_type.isin(['LineString','MultiLineString']))];print(r[['name']].value_counts())
m=linemerge(unary_union([g for q in r[r.name.astype(str).str.contains('унав|unav')].geometry for g in getattr(q,'geoms',[q])]));m=max(getattr(m,'geoms',[m]),key=lambda q:q.length);print('Dunav',m.length)
T={'apoteka':('amenity','pharmacy'),'skola':('amenity','school'),'bolnica':('amenity','hospital'),'vatrogasci':('amenity','fire_station'),'vrtic':('amenity','kindergarten'),'kafe':('amenity','cafe'),'restoran':('amenity','restaurant'),'muzej':('tourism','museum'),'stajaliste':('highway','bus_stop'),'biblioteka':('amenity','library'),'pumpa':('amenity','fuel'),'igraliste':('leisure','playground'),'prodavnica':('shop','supermarket')}
P={}
for k,(a,b) in T.items():
    s=o[o[a]==b];P[k]=[[round(g.centroid.x-x0),round(g.centroid.y-y0)]+([n] if isinstance(n,str) else []) for g,n in zip(s.geometry,s.name)]
print({k:len(v) for k,v in P.items()})
json.dump({'w':[x0,y0],'W':x1-x0,'H':y1-y0,'C':[round(C[0]-x0),round(C[1]-y0)],'ul':ul,'voda':voda,'zel':zel,'reka':co(m.simplify(8)),'t':P},open('izlaz/ns.json','w'),ensure_ascii=False,separators=(',',':'))
# mreza za pesacenje
G=ox.load_graphml('izlaz/ns_walk.graphml');G=ox.project_graph(G,to_crs='EPSG:32634');U=nx.Graph()
for a,b,q in G.edges(data=True):
    l=float(q['length'])
    if not U.has_edge(a,b) or U[a][b]['l']>l: U.add_edge(a,b,l=l)
U=U.subgraph(max(nx.connected_components(U),key=len)).copy()
ch=True
while ch: # ukloni cvorove stepena 2
    ch=False
    for n in list(U.nodes):
        if U.degree(n)==2:
            a,b=list(U.neighbors(n));l=U[a][n]['l']+U[n][b]['l']
            if a!=b and not U.has_edge(a,b) and l<260: U.remove_node(n);U.add_edge(a,b,l=l);ch=True
        elif U.degree(n)==1:
            if U[n][next(iter(U.neighbors(n)))]['l']<45: U.remove_node(n);ch=True
N={n:i for i,n in enumerate(U.nodes)};E=[(N[a],N[b],round(q['l'])) for a,b,q in U.edges(data=True)];print('mreza',len(N),len(E))
json.dump({'x':[round(G.nodes[n]['x']-x0) for n in N],'y':[round(G.nodes[n]['y']-y0) for n in N],'a':[e[0] for e in E],'b':[e[1] for e in E],'l':[e[2] for e in E]},open('izlaz/nsg.json','w'),separators=(',',':'))
z=gpd.read_parquet('izlaz/ns_zgrade.parquet').to_crs(32634);Z=[]
for q in z.itertuples():
    p=q.geometry if q.geometry.geom_type=='Polygon' else max(q.geometry.geoms,key=lambda a:a.area)
    if p.area<60: continue
    try: lv=int(float(str(q._4 if hasattr(q,'_4') else 0)))
    except: lv=0
    Z.append([lv]+co(p.exterior.simplify(1.5)))
print('zgrade',len(Z),sum(1 for a in Z if a[0]),list(z.columns));json.dump(Z,open('izlaz/zgrade.json','w'),separators=(',',':'))
# svet
s=gpd.read_file('izlaz/svet110.geojson');s=s[s.NAME!='Antarctica'] if False else s
json.dump([{'n':r.NAME,'k':r.ADM0_A3,'p':float(r.POP_EST),'d':float(r.GDP_MD),'c':r.CONTINENT,'g':[[round(v,1) for p in q.exterior.simplify(.25).coords for v in p[:2]] for q in getattr(r.geometry,'geoms',[r.geometry])]} for r in s.itertuples()],open('izlaz/svet.json','w'),ensure_ascii=False,separators=(',',':'))
# Srbija
import topojson
g=gpd.read_file('izlaz/lau_rs.geojson')[['GISCO_ID','LAU_NAME','AREA_KM2','geometry']];sus=[sorted(int(j) for j in g.sindex.query(q.buffer(.0005),predicate='intersects') if j!=i and g.geometry.iloc[j].buffer(.0005).intersection(q.buffer(.0005)).area>2e-6) for i,q in enumerate(g.geometry)]
u=topojson.Topology(g,prequantize=False,toposimplify=.0035,prevent_oversimplify=True).to_gdf()
def rg(q):return [[int(round(v*1000)) for p in a.exterior.coords for v in p[:2]] for a in getattr(q,'geoms',[q]) if a.geom_type=='Polygon' and a.area>1e-5]
O=[{'k':a.GISCO_ID.split('_')[1],'n':a.LAU_NAME,'a':round(float(a.AREA_KM2),1),'s':sus[i],'g':rg(a.geometry)} for i,a in enumerate(u.itertuples())]
k=gpd.read_file('izlaz/ne10.geojson');k=k[k.ADM0_A3=='KOS'].simplify(.004).iloc[0]
json.dump({'o':O,'kos':rg(k)},open('izlaz/sr_sirovo.json','w'),ensure_ascii=False,separators=(',',':'));print('Srbija',len(O),sum(len(r) for o in O for r in o['g']))
for n,q in {'en':'https://en.wikipedia.org/wiki/Municipalities_and_cities_of_Serbia','sr':'https://sr.wikipedia.org/wiki/Општине_и_градови_Србије','sr2':'https://sr.wikipedia.org/wiki/Попис_становништва_2022._у_Србији','en2':'https://en.wikipedia.org/wiki/2022_census_in_Serbia','en3':'https://en.wikipedia.org/wiki/Subdivisions_of_Belgrade','en4':'https://en.wikipedia.org/wiki/City_municipalities_of_Belgrade'}.items():
    try:
        t=pd.read_html(io.StringIO(requests.get(q,headers=UA,timeout=60).text));print(n,len(t))
        for i,x in enumerate(t):
            if x.shape[0]>9: print('  ',i,x.shape,[str(c)[:40] for c in x.columns][:9]);x.to_csv(f'izlaz/wiki_{n}_{i}.csv')
    except Exception as e: print(n,repr(e)[:200])
