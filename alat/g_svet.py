import geopandas as gpd
b='https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip'
import requests;open('/tmp/n.zip','wb').write(requests.get(b,headers={'User-Agent':'Mozilla/5.0'}).content)
g=gpd.read_file('/tmp/n.zip');print(g.shape);g[['NAME_SR','NAME','ISO_A3_EH','ADM0_A3','POP_EST','GDP_MD','CONTINENT','geometry']].to_file('izlaz/svet110.geojson')
