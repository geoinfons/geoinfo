import requests,json,re,io,time
from PIL import Image,ImageDraw
S=requests.Session();S.headers['User-Agent']='geoinfons-edu/1.0 (https://github.com/geoinfons/geoinfo; nastavni materijal)'
Q='''bay|Bay Model Sausalito
misi|Mississippi River Basin Model
reljef|raised-relief map
eniac|ENIAC computer
geos|GEOS-5 model
ciklus|water cycle USGS
stap|Marshall Islands navigation chart
vr|virtual reality headset
holo|HoloLens
arph|augmented reality phone
imhof|Imhof relief map
gps|OpenStreetMap surveyor
gcar|Google Street View car
tom|Roger Tomlinson
perc|Perceptron Mark I
sta|weather station Serbia
kis|rain gauge
vrs|Vršac tower
fru|Fruška gora
ns|Petrovaradin fortress aerial
uvac|Uvac meanders
grid|3D city model
mer|Mercator 1569
eq|ShakeMap
lid|lidar point cloud
bg|Belgrade confluence aerial
hum|isothermal chart 1823
dron|drone survey
kat|cadastral map
rob|autonomous car lidar
wind|wind map visualization
quake|flood model
cs|citizen science
nn|artificial neural network
globe|interactive globe museum
harr|Harrow World Map 1854 geological
tele|Google Earth liquid galaxy
bfs|Destination Earth digital twin'''.split('\n')
W,H=165,118;n=6;sh=[];meta={}
for k,l in enumerate(Q):
    key,q=l.split('|');row=Image.new('RGB',(W*n+40,H+18),'white');d=ImageDraw.Draw(row);d.text((2,60),key,fill='red')
    try:
        r=S.get('https://commons.wikimedia.org/w/api.php',params=dict(action='query',generator='search',gsrsearch=q+'',gsrnamespace=6,gsrlimit=n+4,prop='imageinfo',iiprop='url|extmetadata|size',iiurlwidth=330,format='json'),timeout=60).json()
        p=sorted(r.get('query',{}).get('pages',{}).values(),key=lambda x:x['index'])
        for i,x in enumerate([y for y in p if y.get('imageinfo') and y['imageinfo'][0].get('thumburl')][:n]):
            ii=x['imageinfo'][0];m=ii['extmetadata'];meta[f'{key}{i}']=[x['title'],re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:90],m.get('LicenseShortName',{}).get('value',''),ii['width'],ii['height']]
            try:
                im=Image.open(io.BytesIO(S.get(ii['thumburl'],timeout=60).content)).convert('RGB');im.thumbnail((W-6,H));row.paste(im,(40+i*W,0));d.text((42+i*W,H+2),f"{i} {x['title'][5:29]}",fill='black')
            except Exception as e: d.text((42+i*W,40),repr(e)[:30],fill='red')
            time.sleep(.15)
    except Exception as e: print(key,repr(e))
    sh.append(row)
for a in range(0,len(sh),13):
    g=sh[a:a+13];o=Image.new('RGB',(g[0].width,len(g)*(H+18)))
    for i,r in enumerate(g): o.paste(r,(0,i*(H+18)))
    o.save(f'izlaz/traz2_{a//13}.jpg',quality=78)
json.dump(meta,open('izlaz/traz2.json','w'),ensure_ascii=False,indent=0)
