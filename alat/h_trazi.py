import requests,json,re,io,time
from PIL import Image,ImageDraw
S=requests.Session();S.headers['User-Agent']='geoinfons-edu/1.0 (https://github.com/geoinfons/geoinfo; nastavni materijal)'
Q='''bay_model|San Francisco Bay Model hydraulic
misisipi_model|Mississippi River Basin Model Clinton
teren_model|terrain relief model table exhibition
eniac|ENIAC weather forecast 1950
geos5|GEOS-5 clouds NASA simulation
klima_mreza|climate model grid
vodeni_ciklus|USGS water cycle diagram 2022
voronoj|John Snow cholera map 1854
snow|Snow-cholera-map-1
halley|Halley isogonic chart 1701 Atlantic
minard|Minard map Napoleon 1812
dupin|Dupin carte figurative instruction populaire 1826
humbolt|Humboldt isothermal lines 1817
cvijic|Cvijić ethnographic map Balkan
stapici|Marshall Islands stick chart
sandbox|augmented reality sandbox
vr|virtual reality headset geography terrain
hololens|HoloLens map hologram
ar_telefon|augmented reality smartphone outdoors navigation
sos|Science On a Sphere NOAA
cave|CAVE virtual environment visualization
globus3d|digital globe exhibition museum
berann|Heinrich Berann panorama Yellowstone
imhof|Swiss topographic relief shading map
osm_mapiranje|OpenStreetMap mapping party
osm_teren|OpenStreetMap field survey GPS
mapillary|Mapillary street level camera
gmaps_auto|Google Street View car
gis_prvi|Canada Geographic Information System 1960s Tomlinson
xerox|Xerox PARC map viewer
cern|Tim Berners-Lee first web server NeXT
datacentar|data center server racks
perceptron|Mark I Perceptron Rosenblatt
gpu|Nvidia GPU server
anotacija|building footprint segmentation aerial
dron_mapiranje|drone surveying field mapping
katastar|cadastral map 19th century Vojvodina
stanica|automatic weather station Serbia
kisomer|rain gauge meteorological station
krige|Danie Krige
conway|Gosper glider gun
fraktal|coastline paradox Great Britain
vrsac|Vršac mountains tower Vršački breg
fruska|Fruška gora landscape
novisad|Novi Sad Petrovaradin aerial
uvac|Uvac canyon meanders
metro|London Tube map Beck 1933
kartogram|cartogram world population
tacke|dot density map population
noc|globe earthquakes map USGS
izohrona|Galton isochronic passage chart 1881
digitalni_grad|3D city model CityGML
blizanac|digital twin city model
sova|Moran eigenvector
glonas|Topographic survey theodolite 19th century
tla|soil map Vojvodina
sume|deforestation AI detection
mercator|Mercator 1569 world map
tisot|Tissot indicatrix Mercator
dymaxion|Dymaxion map
zemljotres|earthquake simulation ground motion San Francisco
poplava_model|flood simulation map
lidar3d|point cloud lidar city
beograd3d|Belgrade aerial view confluence
bus_ns|Novi Sad bus JGSP
kiosk|stop bus timetable Serbia'''.split('\n')
W,H=230,175;n=5;sh=[];meta={}
for k,l in enumerate(Q):
    key,q=l.split('|');row=Image.new('RGB',(W*n+130,H+18),'white');d=ImageDraw.Draw(row);d.text((2,60),key,fill='red')
    try:
        r=S.get('https://commons.wikimedia.org/w/api.php',params=dict(action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|extmetadata|size',iiurlwidth=330,format='json'),timeout=60).json()
        p=sorted(r.get('query',{}).get('pages',{}).values(),key=lambda x:x['index'])
        for i,x in enumerate(p[:n]):
            ii=x['imageinfo'][0];m=ii['extmetadata'];meta[f'{key}{i}']=[x['title'],re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:90],m.get('LicenseShortName',{}).get('value',''),ii['width'],ii['height']]
            try:
                im=Image.open(io.BytesIO(S.get(ii['thumburl'],timeout=60).content)).convert('RGB');im.thumbnail((W-6,H));row.paste(im,(130+i*W,0));d.text((132+i*W,H+2),f"{i} {x['title'][5:38]}",fill='black')
            except Exception as e: d.text((132+i*W,40),repr(e)[:30],fill='red')
            time.sleep(.15)
    except Exception as e: print(key,repr(e))
    sh.append(row)
for a in range(0,len(sh),11):
    g=sh[a:a+11];o=Image.new('RGB',(g[0].width,len(g)*(H+18)))
    for i,r in enumerate(g): o.paste(r,(0,i*(H+18)))
    o.save(f'izlaz/trazi_{a//11}.jpg',quality=78)
json.dump(meta,open('izlaz/trazi.json','w'),ensure_ascii=False,indent=0)
