# Инсталација програма Miniconda и окружења за курс

Ово упутство се ради **једном**, пре првог часа. На крају ћете у прегледачу имати отворен JupyterLab са свим пакетима потребним за курс.

Ако не желите ништа да инсталирате, notebook-е можете отворити у **Google Colab**-у: на почетку сваког notebook-а је дугме *Open in Colab* (потребан је Google налог).

## Шта инсталирамо и зашто

- **conda** је програм који инсталира пакете и прави **окружења (environments)**: издвојене фасцикле са једном верзијом Python-а и тачно одређеним пакетима. Тако се пакети различитих пројеката међусобно не ометају.
- **Miniconda** је најмања инсталација која садржи Python и conda. Остале пакете додајемо по потреби. Ако већ имате Anaconda, Miniconda вам није потребна, а упутство настављате од корака 4.
- **conda-forge** је канал (сервер) са кога conda преузима пакете. На њему су сви геопросторни пакети које користимо (GeoPandas, rasterio, osmnx...), заједно са библиотекама GDAL, PROJ и GEOS.

## 1. Преузимање

Инсталер преузмите са званичне странице: https://www.anaconda.com/docs/getting-started/miniconda/install

- **Windows:** 64-битни инсталер (x86_64). Верзија ARM64 је само за рачунаре са процесором Snapdragon.
- **macOS:** Apple Silicon (M1 и новији) или Intel, према вашем рачунару.
- **Linux:** датотека `.sh` за x86_64.

## 2. Инсталација (Windows)

Покрените преузети инсталер и изаберите:

| Корак инсталера | Избор |
|---|---|
| Install for | **Just Me** |
| Destination folder | подразумевана фасцикла. Ако корисничко име садржи размак или ћирилицу, изаберите нпр. `C:\miniconda3` |
| Create shortcuts | ✔ укључено |
| Add Miniconda3 to my PATH | ✘ искључено |
| Register Miniconda3 as my default Python | ✘ искључено (нарочито ако већ користите други Python, нпр. у ArcGIS Pro) |
| Clear the package cache upon completion | ✔ укључено |

ArcGIS Pro има свој Python и своја окружења. Miniconda их не мења, ако је не додате у PATH и не региструјете као подразумевани Python.

**macOS:** покрените `.pkg` инсталер и прихватите подразумеване опције. **Linux:** у терминалу покрените `bash Miniconda3-latest-Linux-x86_64.sh` и одговорите `yes` на питања.

## 3. Провера инсталације

- **Windows:** из менија Start покрените **Anaconda Prompt** (из групе Miniconda3).
- **macOS и Linux:** отворите нови прозор програма Terminal.

Упишите:

```
conda --version
```

Ако се испише број верзије (нпр. `conda 25.x`), инсталација је успела.

## 4. Преузимање фајлова курса

1. Преузмите све фајлове курса као ZIP: https://github.com/geoinfons/geoinfo/archive/refs/heads/main.zip
2. Распакујте ZIP у фасциклу по избору, нпр. `Documents`.
3. Фајлови курса су у фасцикли `geoinfo-main\uvod_python`. У њој је и датотека `environment.yml`, која описује окружење: његово име (`geoinf`), канал и списак пакета.

## 5. Креирање окружења

У програму Anaconda Prompt (или у терминалу) пређите у фасциклу курса и направите окружење:

```
cd /d путања\до\geoinfo-main\uvod_python
conda env create -f environment.yml
```

На macOS-у и Linux-у прва команда гласи `cd путања/до/geoinfo-main/uvod_python`.

Conda прво проналази верзије пакета које међусобно одговарају, затим их преузима и инсталира. То траје неколико минута, зависно од брзине интернета. Потребно је неколико GB слободног простора на диску.

## 6. Покретање JupyterLab-а

```
conda activate geoinf
jupyter lab
```

- `conda activate geoinf` укључује окружење. Назив `(geoinf)` појављује се на почетку реда.
- `jupyter lab` отвара JupyterLab у прегледачу. Прозор Anaconda Prompt-а не затварајте док радите.

Отворите `00_uvod.ipynb` и покрените ћелије у одељку „Провера инсталације“. Сви пакети треба да буду означени са ✔.

**Следећи пут** су довољне само три команде: `cd` у фасциклу курса, `conda activate geoinf` и `jupyter lab`.

## Честе грешке

| Порука или проблем | Решење |
|---|---|
| `'conda' is not recognized...` | Отворили сте обичан Command Prompt. Покрените **Anaconda Prompt**. |
| `EnvironmentFileNotFound` | Нисте у фасцикли у којој је `environment.yml`. Проверите путању у команди `cd`. |
| Порука о прихватању услова коришћења (Terms of Service) | Покрените команду коју conda испише у поруци, па поновите последњу команду. |
| „Solving environment“ траје дуже од 20 минута | Најчешће је узрок стара верзија conda (старија Anaconda инсталација). Инсталирајте Miniconda или ажурирајте conda командом `conda update -n base conda`. |
| `prefix already exists` | Окружење већ постоји. Ажурирајте га: `conda env update -f environment.yml --prune`, или га обришите (`conda env remove -n geoinf`) и направите поново. |
| Notebook јавља да неки пакет није инсталиран | JupyterLab је вероватно покренут без `conda activate geoinf`. Затворите га и покрените поново, према кораку 6. |

## Уклањање

**Windows:** *Settings → Apps → Miniconda3 → Uninstall*. Окружење `geoinf` се брише заједно са програмом Miniconda.
