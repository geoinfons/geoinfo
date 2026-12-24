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
F='''eniac|Glen Beck and Betty Snyder program the ENIAC in building 328 at the Ballistic Research Laboratory.jpg
stapici|Marshall Islands stick chart, Rebbelib type. LOC 2010586182.jpg
tvrdjava|Petrovaradinska tvrđava u februaru.jpg
fruska|Fruška gora, panorama 04.jpg
street_view|GoogleStreetViewCar Subaru Impreza at Google Campus.JPG
kisomer|Rain gauge at Avis Dam.jpg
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
json.dump(M,open('izlaz/slike/atr2.json','w'),ensure_ascii=False,indent=0)
