# Увод у геопросторни Python – Геоинформатика (GIS301)

Notebook-е отварајте и извршавајте редом. Сваки следећи користи податке из претходног.

| Notebook | Садржај | Интернет |
|---|---|---|
| `00_uvod.ipynb` | Python, пакети, окружења, Jupyter | за инсталацију |
| `01_osnove_pythona.ipynb` | променљиве, типови, листе, речници, услови, петље, функције, GEE JS ↔ Python | не |
| `02_numpy_pandas.ipynb` | NumPy (мини DEM), pandas (табеле), matplotlib (графикони) | не |
| `03_geoprostorni_paketi.ipynb` | shapely, pyproj, GeoPandas, rasterio, folium, geemap | за подлоге карата |
| `04_api_osm.ipynb` | веб API, JSON, Open-Meteo, Nominatim, Overpass, osmnx | да |
| `05_obrada_osm.ipynb` | филтрирање, измене, класификација, агрегација, тематске карте | не |
| `06_samoprovera_domaci.ipynb` | тест за самопроверу и домаћи задатак | – |
| `07_CRS_geografski_i_projektovani.ipynb` | географски и пројектовани КРС, UTM 34N, Гаус-Кригер, датум, деформације, 3 интерактивне карте (14 слајдова) | за подлоге и границу Србије |
| `domaci_01_sablon.ipynb` | шаблон за домаћи задатак | – |

## Покретање

**На свом рачунару**, у програму Anaconda Prompt:

```
cd /d путања\до\фасцикле\курса
conda activate geoinf
jupyter lab
```

Miniconda и окружење `geoinf` инсталирају се само први пут, према упутству [instalacija_miniconda.md](instalacija_miniconda.md).

**У Google Colab-у:** кликните дугме *Open in Colab* на врху notebook-а. Инсталација није потребна, а пакети који недостају инсталирају се у првој ћелији.

## Фасцикле

- `slike/` – шеме које се приказују у notebook-има;
- `podaci/` – подаци које notebook-и праве и користе (креира се аутоматски);
- `cache/` – одговори OSM сервиса које чува osmnx (креира се аутоматски).

Подаци OpenStreetMap: © OpenStreetMap contributors, лиценца ODbL.
