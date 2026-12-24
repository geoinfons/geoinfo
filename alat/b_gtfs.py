import pandas as pd,requests,io,zipfile,json,numpy as np
z=zipfile.ZipFile(io.BytesIO(requests.get('https://data.gov.rs/s/resources/gradski-javni-prevoz-u-beogradu-gtfs/20261105-115729/bgprev-belgrade-rs-3-.zip',timeout=300).content));print(z.namelist())
R=lambda n:pd.read_csv(z.open(n),dtype=str)
st,rt,tr,tm=R('stops.txt'),R('routes.txt'),R('trips.txt'),R('stop_times.txt')
for n in ('calendar.txt','calendar_dates.txt'):
    if n in z.namelist(): c=R(n);print(n,c.shape);print(c.head(12).to_string())
print(rt.route_type.value_counts(),tr.shape,tm.shape,tr.service_id.value_counts().head(10))
cal=R('calendar.txt');w=set(cal[(cal.wednesday=='1')&(cal.monday=='1')].service_id);sv=tr[tr.service_id.isin(w)].service_id.value_counts();print(sv.head());S=set(sv.index)
t=tr[tr.service_id.isin(S)].merge(rt[['route_id','route_short_name','route_type']],on='route_id')
tm=tm[tm.trip_id.isin(set(t.trip_id))].copy();tm['q']=tm.stop_sequence.astype(int)
s=tm.arrival_time.str.split(':',expand=True).astype(float);tm['m']=s[0]*60+s[1]+s[2]/60;tm=tm.sort_values(['trip_id','q'])
xy=st.set_index('stop_id')[['stop_lon','stop_lat']].astype(float)
G=tm.groupby('trip_id').agg(s=('stop_id',tuple),m=('m',list));T=t.set_index('trip_id')
P={};L=[]
for i,r in G.iterrows():
    k=(T.at[i,'route_short_name'],r.s)
    if k not in P:
        d=r.m[-1]-r.m[0] or 1;P[k]=[len(P),T.at[i,'route_short_name'],int(T.at[i,'route_type']),[round((v-r.m[0])/d*1000) for v in r.m]]
    L.append([P[k][0],round(r.m[0]),round(r.m[-1]-r.m[0])])
ids=sorted({x for k in P for x in k[1]});ix={x:i for i,x in enumerate(ids)}
o={'s':[[round(xy.at[i,'stop_lon'],4),round(xy.at[i,'stop_lat'],4)] for i in ids],'p':[[v[1],v[2],[ix[x] for x in k[1]],v[3]] for k,v in P.items()],'t':sorted(L,key=lambda x:x[1])}
print('obrasci',len(P),'polasci',len(L),'stajalista',len(ids));json.dump(o,open('izlaz/gtfs_bg.json','w'),ensure_ascii=False,separators=(',',':'))
