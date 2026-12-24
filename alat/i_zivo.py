import requests,json
S=requests.Session();S.headers['User-Agent']='geoinfons-edu/1.0';o={}
def g(u,**k):
    r=S.get(u,timeout=60,**k);print(r.status_code,len(r.content),u[:90]);return r.json()
q=g('https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson')
o['usgs']={'t':q['metadata']['generated'],'f':[[round(f['geometry']['coordinates'][0],2),round(f['geometry']['coordinates'][1],2),round(f['geometry']['coordinates'][2]),f['properties']['mag'],f['properties']['place'],f['properties']['time']] for f in q['features']]}
o['gbif']={}
for s in ('Ciconia ciconia','Gyps fulvus','Spermophilus citellus','Asio otus','Lucanus cervus'):
    q=g('https://api.gbif.org/v1/occurrence/search',params={'country':'RS','scientificName':s,'hasCoordinate':'true','limit':300})
    o['gbif'][s]={'n':q['count'],'p':[[round(r['decimalLongitude'],3),round(r['decimalLatitude'],3)] for r in q['results']]}
q=g('https://demo.pygeoapi.io/master/collections/lakes/items?f=json&limit=100');print([ (f['properties'].get('name')) for f in q['features']][:40],q['features'][0]['properties'])
o['lakes']=[{'n':f['properties'].get('name'),'p':{k:f['properties'].get(k) for k in ('name','scalerank','name_alt','featureclass')},'g':[[round(a,2),round(b,2)] for a,b in (f['geometry']['coordinates'][0] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates'][0][0])]} for f in q['features']]
o['stac']={}
for n,b in {'ns':'19.7,45.15,20,45.35','kop':'20.7,43.2,20.95,43.36','del':'21,44.8,21.25,44.95'}.items():
    q=g('https://earth-search.aws.element84.com/v1/search',params={'collections':'sentinel-2-c1-l2a','bbox':b,'limit':6,'datetime':'2026-06-01T00:00:00Z/2026-08-31T00:00:00Z','query':json.dumps({'eo:cloud_cover':{'lt':20}})})
    o['stac'][n]=[[f['id'],f['properties']['datetime'][:10],round(f['properties']['eo:cloud_cover'],1),f['assets'].get('thumbnail',{}).get('href')] for f in q['features']];print(o['stac'][n],list(q['features'][0]['assets'])[:30])
json.dump(o,open('izlaz/zivo.json','w'),ensure_ascii=False,separators=(',',':'))
