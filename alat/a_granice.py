import geopandas as gpd,requests,io,json,pandas as pd
UA={'User-Agent':'Mozilla/5.0 geoinfons-edu/1.0'}
for y in (2024,2023,2022,2021):
    try:
        g=gpd.read_file(io.BytesIO(requests.get(f'https://gisco-services.ec.europa.eu/distribution/v2/lau/geojson/LAU_RG_01M_{y}_4326.geojson',headers=UA,timeout=600).content));r=g[g.CNTR_CODE=='RS']
        p=[c for c in r if c.startswith('POP_2')]
        print(y,len(r),{c:float(r[c].fillna(0).sum()) for c in p})
        if y==2024: r.to_file('izlaz/lau_rs.geojson',driver='GeoJSON')
        elif p and r[p[0]].fillna(0).sum()>0: r.drop(columns='geometry').to_csv(f'izlaz/lau_pop_{y}.csv');break
    except Exception as e: print(y,repr(e)[:200])
for n,u in {'en':'https://en.wikipedia.org/wiki/Municipalities_and_cities_of_Serbia','sr':'https://sr.wikipedia.org/wiki/Општине_и_градови_Србије','sr2':'https://sr.wikipedia.org/wiki/Попис_становништва_2022._у_Србији','en2':'https://en.wikipedia.org/wiki/2022_census_in_Serbia'}.items():
    try:
        t=pd.read_html(io.StringIO(requests.get(u,headers=UA,timeout=60).text));print(n,len(t))
        for i,x in enumerate(t):
            print('  ',i,x.shape,[str(c)[:30] for c in x.columns][:9])
            if x.shape[0]>40: x.to_csv(f'izlaz/wiki_{n}_{i}.csv')
    except Exception as e: print(n,repr(e)[:200])
q='SELECT ?o ?oL ?p ?d WHERE { ?o wdt:P17 wd:Q403; p:P1082 ?s; wdt:P31/wdt:P279* wd:Q15284 . ?s ps:P1082 ?p; pq:P585 ?d . ?o rdfs:label ?oL FILTER(lang(?oL)="sr") }'
r=requests.get('https://query.wikidata.org/sparql',params={'query':q,'format':'json'},headers=UA,timeout=90);print(r.status_code,len(r.content))
if r.ok:
    b=[{k:v['value'] for k,v in x.items()} for x in r.json()['results']['bindings']];print(len(b),b[:3]);json.dump(b,open('izlaz/wd_opstine.json','w'),ensure_ascii=False)
r=requests.get('https://data.gov.rs/api/1/datasets/',params={'q':'popis stanovništva 2022 opštine','page_size':20},timeout=60).json()
for d in r['data']: print(' *',d['title'],[(x['title'],x['url'],x['format']) for x in d['resources'][:3]])
