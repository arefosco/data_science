# Deforestation in the Igarapé Lage Indigenous Territory (Rondônia, Brazil): computer vision on satellite imagery

[🇧🇷 Português](README.md) · 🇺🇸 English

![NDVI and Otsu vegetation mask, 2013 and 2023](img/ndvi_otsu_2013_2023.png)
<sub>Within the official territory boundary. Left: NDVI; right: vegetation segmented with Otsu (OpenCV). New clearings appear on the eastern and western edges in 2023.</sub>

## Problem

Illegal mining and logging in Indigenous Territories usually leave a trail of deforestation. **Can forest loss in a territory be monitored cheaply, repeatably and with public data, and can it point enforcement to where it should look first?** The project measures vegetation cover in the Igarapé Lage territory (Rondônia, Pakaa Nova people, 107,321 ha) year by year, from 2013 to 2023.

## Data

| Source | Used for | License |
|---|---|---|
| **Landsat 8, Collection 2, Level 2** (USGS/NASA), via **Google Earth Engine** | Surface reflectance, annual median with cloud and shadow mask | Public domain |
| **FUNAI** (Brazil's Indigenous affairs agency), `tis_poligonais` layer | Official territory boundary, saved in [`data/ti_igarape_lage_funai.geojson`](data/ti_igarape_lage_funai.geojson) | Public data |
| **MapBiomas**, Collection 9 | Validation: % forest (classes 3 and 6) within the same polygon | Open data, with attribution to MapBiomas |

## Approach

1. **Extraction in Earth Engine:** Landsat 8 collection filtered by year, with cloud, dilated-cloud and shadow mask (`QA_PIXEL`), annual median and the reflectance scale factor.
2. **NDVI** = (NIR − Red) / (NIR + Red), downloaded as a NumPy array (30 m grid, about 1.2 million pixels inside the territory).
3. **Computer vision with OpenCV:** vegetation segmentation using **Otsu's automatic threshold** (`cv2.threshold` with `THRESH_OTSU`), computed only from pixels inside the territory, and compared with the previous version's fixed threshold.
4. **Annual series from 2013 to 2023** and **validation against MapBiomas**.

**Stack:** Python, Google Earth Engine, OpenCV, NumPy, pandas, Matplotlib.

## Results

![2013-2023 series](img/serie_cobertura_2013_2023.png)

| | 2013 | 2019 | 2022 | 2023 | Change 2013 → 2023 |
|---|---|---|---|---|---|
| Dense vegetation (NDVI + Otsu) | 99.21% | 99.05% | 98.64% | **97.91%** | **−1.30 p.p.** (≈ 1,400 ha) |
| Forest (MapBiomas) | 98.23% | 98.03% | 97.38% | **96.42%** | **−1.81 p.p.** (≈ 1,900 ha) |

- **The territory is still almost entirely forested, but loss has accelerated.** Both sources, which are independent, are stable until 2018–2019 and decline afterwards. The largest loss was in 2023: −0.73 p.p. by Otsu and −0.96 p.p. by MapBiomas in that year alone.
- **Where to look:** the new 2023 clearings are concentrated on the **eastern and western edges**, the typical pattern of encroachment from the boundaries. These are the areas to prioritize for checking with higher-resolution imagery or in the field.
- **The method is validated:** NDVI with Otsu tracks the trend of MapBiomas, Brazil's national land-use reference.

## Version 1 (2023) and what changed

The [first version](<Análise_de_desmatamento_ilegal_Terra_Indígena.ipynb>) reported 83.79% vegetation in 2013 and 79.06% in 2023. The review found three issues, fixed in the [v2 notebook](desmatamento_ti_igarape_lage_v2.ipynb):

| Issue in v1 | Effect | Fix in v2 |
|---|---|---|
| The area was a rectangle around the territory | It included farms outside it, which lowered the percentage and inflated the loss | Official FUNAI polygon |
| The cloud mask used the **snow** bit instead of the **cloud shadow** bit | Shadows counted as "non-vegetation" | Cloud, dilated-cloud and shadow mask |
| NDVI computed on raw values (DN), with a fixed threshold of 170 | With corrected reflectance, the 170 threshold classifies 100% as vegetation | Scaled reflectance and Otsu's automatic threshold |

## How to run

Notebook: [`desmatamento_ti_igarape_lage_v2.ipynb`](desmatamento_ti_igarape_lage_v2.ipynb), with an "Open in Colab" button (in Portuguese).

1. You need a Google Cloud project registered for Earth Engine (free for non-commercial use).
2. In Colab, set the project (`os.environ["EE_PROJECT"] = "your-project"`) and run everything. The polygon is read from the repository; Google Drive is not needed.
3. Locally: `pip install earthengine-api opencv-python-headless numpy pandas matplotlib`, `earthengine authenticate`, then `EE_PROJECT=your-project jupyter execute desmatamento_ti_igarape_lage_v2.ipynb`.

**Tested on 2026-12-04:** full local run, with no errors.

## Limitations

- **NDVI and Otsu measure dense vegetation, not the cause of loss:** they cannot tell mining from fire, Indigenous swidden farming or drought. Attributing cause requires higher-resolution imagery or field data.
- **The 30 m resolution** misses small clearings and degradation under the canopy (selective logging).
- **Annual composites** smooth out events within the year. For fast alerts, cross-check with INPE's DETER alerts.
- The FUNAI boundary was last updated in 2015. The area computed in Earth Engine (107,827 ha) differs by 0.5% from the official one (107,321 ha) due to projection.

## Next steps

- Extend the analysis to neighboring territories in Rondônia and build an annual loss ranking.
- Use Sentinel-2 (10 m) on the edges where the 2023 clearings appeared.
- Trigger an automatic alert when annual loss exceeds a limit, cross-checked against DETER and PRODES.
