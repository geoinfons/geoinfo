import requests,json,re,io,time,subprocess,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
S=requests.Session();S.headers['User-Agent']='geoinfons-edu/1.0 (https://github.com/geoinfons/geoinfo; nastavni materijal)'
os.makedirs('izlaz/slike',exist_ok=True)
def api(**k):
    for a in range(6):
        r=S.get('https://commons.wikimedia.org/w/api.php',params=dict(format='json',**k),timeout=60)
        if r.status_code==200 and 'error' not in r.json(): return r.json()
        print('ceka',r.status_code,r.text[:100]);time.sleep(5*(a+1))
F='''bay_model|Bay Model - Sausalito (3024074520).jpg
misisipi|MissBasinModel Color Aerial 800x538.jpg
geos_oblaci|GEOS-5 Modeled Clouds at 3.5-km Global Resolution (HD Video) (4409790980).jpg
hololens|MicrosoftHoloLensRoomScan.JPG
hololens_more|NEEMO 21 Matthias Maurer with HoloLens in the Aquarius habitat.jpg
vr_1990|Virtual-Reality-1990s-Virtuality-1000CS.jpg
vr_naocare|InclusiveGameLab Person-Playing-Virtual-Reality 10 CC-BY-SA.jpg
perceptron|Mark I Perceptron, Figure 2 of operator's manual.png
vrsac|Vršac hill with tower.jpg
berlin3d|The 3D model of Berlin.jpg
lidar_ulica|Ouster OS1-64 lidar point cloud of intersection of Folsom and Dore St, San Francisco.png
usce|Ушће Саве у Дунав поред десне обале Великог ратног острва и Калемегдана.jpg
snow|Snow-cholera-map-1.jpg
halley|Halley isogonic 1701.jpg
minard|Minard.png
dupin|Carte figurative de l'instruction populaire de la France - Collon, del. - btv1b530830640.jpg
cvijic|Ethnographic map of the Balkan Peninsula LOC 2006627688.jpg
sandbox|GSC Berlin Augmented Reality Sandbox.jpg
sos|Post0274 - Flickr - NOAA Photo Library.jpg
cave|Cave automatic virtual environment.jpg
berann|Heinrich Berann NPS Panorama of Yellowstone without labels.jpg
cern|First Web Server.jpg
datacentar|Racks Amravati Data Center.jpg
galton|Isochronic Passage Chart Francis Galton 1881.jpg
dymaxion|Dymaxion projection.png
osm_skup|Aude leads the OpenStreetMap party - Sarah Stierch.jpg
petrovaradin_1920|Petrovaradin Fortress - 1920s.jpg
!vetar|GEOS-FP Near Surface Wind Speed (December 2025).webm
!aerosoli|NASA - GEOS-5 Aerosols oRsY UviBPE.webm'''.split('\n')
M={}
for l in F:
    k,f=l.split('|');v=k[0]=='!';k=k.strip('!')
    try:
        p=list(api(action='query',titles='File:'+f,prop='imageinfo',iiprop='url|extmetadata|size',iiurlwidth=1280)['query']['pages'].values())[0]
        i=p['imageinfo'][0];m=i['extmetadata'];a=re.sub(r'\s+',' ',re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))).strip()
        M[k]=[a[:80],m.get('LicenseShortName',{}).get('value',''),i['descriptionurl']]
        if v:
            open('/tmp/v.webm','wb').write(S.get(i['url'],timeout=600).content)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','2','-t','14','-i','/tmp/v.webm','-an','-vf','scale=960:-2','-c:v','libx264','-crf','30','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',f'izlaz/slike/{k}.mp4'],check=True)
        else:
            u=i.get('thumburl') or i['url'];r=S.get(u,timeout=120);im=Image.open(io.BytesIO(r.content)).convert('RGB');im.thumbnail((1280,1100));im.save(f'izlaz/slike/{k}.jpg',quality=80)
        print(k,M[k][:2])
    except Exception as e: print('GRESKA',k,repr(e)[:200])
    time.sleep(1)
json.dump(M,open('izlaz/slike/atr.json','w'),ensure_ascii=False,indent=0)
# dopunska pretraga
Q='eniac|ENIAC;stap|stick chart Marshall Islands;merk|Mercator 1569;pet|Petrovaradinska tvrđava;uvac|Uvac;fru|Fruška gora;gcar|Street View car;kis|rain gauge;met|meteorological station Serbia;rel|raised relief map;hum|Humboldt isotherm;grs|Tomlinson GIS;del|Deliblatska peščara;gps|GPS field mapping'.split(';')
W,H,n=165,118,6;o=Image.new('RGB',(W*n+40,len(Q)*(H+16)),'white')
from PIL import ImageDraw
d=ImageDraw.Draw(o);mt={}
for a,l in enumerate(Q):
    k,q=l.split('|');d.text((2,a*(H+16)+50),k,fill='red')
    r=api(action='query',generator='search',gsrsearch=q+' filemime:image/jpeg',gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=330)
    for i,x in enumerate(sorted((r or {}).get('query',{}).get('pages',{}).values(),key=lambda x:x['index'])[:n]):
        ii=x['imageinfo'][0];mt[f'{k}{i}']=[x['title'],ii['extmetadata'].get('LicenseShortName',{}).get('value','')]
        try:
            im=Image.open(io.BytesIO(S.get(ii['thumburl'],timeout=60).content)).convert('RGB');im.thumbnail((W-6,H));o.paste(im,(40+i*W,a*(H+16)));d.text((42+i*W,a*(H+16)+H+1),str(i)+' '+x['title'][5:28],fill='black')
        except Exception as e: print(k,i,repr(e)[:80])
        time.sleep(.4)
    time.sleep(1.5)
o.save('izlaz/traz3.jpg',quality=75);json.dump(mt,open('izlaz/traz3.json','w'),ensure_ascii=False,indent=0)
