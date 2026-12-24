import pandas as pd,requests,io,zipfile
s=pd.read_csv('https://storage.googleapis.com/storage/v1/b/mdb-csv/o/sources.csv?alt=media',low_memory=False)
c=s[(s['location.country_code'].isin(['RS','HU']))|s.provider.astype(str).str.contains('Beograd|Belgrade|Novi Sad',case=False)]
print(c[[x for x in ['mdb_source_id','data_type','location.country_code','location.municipality','provider','urls.direct_download','urls.latest','urls.license','status'] if x in c]].to_string())
for q in ('gtfs','red voznje','GSP','javni prevoz'):
    r=requests.get('https://data.gov.rs/api/1/datasets/',params={'q':q,'page_size':10},timeout=60)
    print(q,r.status_code)
    for d in r.json().get('data',[]):
        print(' *',d['title'],d.get('license'),[ (x['title'],x['url'],x['format']) for x in d['resources'][:4]])
