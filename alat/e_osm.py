import osmnx as ox,geopandas as gpd,json,pandas as pd
ox.settings.requests_timeout=300
bb=(19.765,45.225,19.900,45.290)
G=ox.graph_from_bbox(bb,network_type='all_public',simplify=True);print('graf',len(G),G.number_of_edges())
G=ox.graph_from_bbox(bb,network_type='drive',simplify=True);print('drive',len(G),G.number_of_edges());ox.save_graphml(G,'izlaz/ns_drive.graphml')
W=ox.graph_from_bbox(bb,network_type='walk',simplify=True);print('walk',len(W),W.number_of_edges());ox.save_graphml(W,'izlaz/ns_walk.graphml')
T={'amenity':['pharmacy','school','hospital','clinic','fire_station','kindergarten','cafe','restaurant','fast_food','university','bus_station','library','fuel','parking','recycling'],'tourism':True,'leisure':['park','playground'],'natural':['water','wood'],'waterway':['riverbank'],'landuse':['forest','industrial','residential','recreation_ground'],'shop':['supermarket','bakery','convenience'],'historic':True,'highway':['bus_stop']}
g=ox.features_from_bbox(bb,T).reset_index();c=['element','id','geometry','name','amenity','tourism','leisure','natural','landuse','shop','historic','highway','water'];g=g[[x for x in c if x in g]];print(g.shape);g.to_parquet('izlaz/ns_objekti.parquet')
b=ox.features_from_bbox((19.825,45.245,19.865,45.265),{'building':True}).reset_index();k=[x for x in ['id','geometry','building','building:levels','height','name'] if x in b];b=b[b.geom_type.isin(['Polygon','MultiPolygon'])][k];print('zgrade',b.shape,b['building:levels'].notna().sum());b.to_parquet('izlaz/ns_zgrade.parquet')
