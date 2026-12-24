import geopandas as gpd,requests,io,json
for y in (2024,2023,2021):
    try:
        g=gpd.read_file(f'https://gisco-services.ec.europa.eu/distribution/v2/lau/geojson/LAU_RG_01M_{y}_4326.geojson')
        print(y,g.shape,list(g.columns),g.CNTR_CODE.value_counts().get('RS'))
        r=g[g.CNTR_CODE=='RS']
        if len(r): print(r.drop(columns='geometry').head(8).to_string()); r.to_file(f'izlaz/lau_rs_{y}.geojson'); break
    except Exception as e: print(y,repr(e)[:200])
j=requests.get('https://www.geoboundaries.org/api/current/gbOpen/SRB/ADM2/').json();print(j)
g=gpd.read_file(j['gjDownloadURL']);print(g.shape,g.head(10).drop(columns='geometry').to_string());g['geometry']=g.simplify(0.001);g.to_file('izlaz/gb_srb_adm2.geojson')
q='''SELECT ?o ?oL ?p ?d ?k WHERE { ?o wdt:P31/wdt:P279* wd:Q783930 . ?o wdt:P17 wd:Q403 . OPTIONAL{?o p:P1082 ?s. ?s ps:P1082 ?p. OPTIONAL{?s pq:P585 ?d}} ?o rdfs:label ?oL FILTER(lang(?oL)="sr") }'''
r=requests.get('https://query.wikidata.org/sparql',params={'query':q,'format':'json'},headers={'User-Agent':'geoinfons-edu/1.0 (nastava)'});print(r.status_code)
b=r.json()['results']['bindings'];print(len(b),b[:2]);json.dump([{k:v['value'] for k,v in x.items()} for x in b],open('izlaz/wd_opstine.json','w'),ensure_ascii=False)
