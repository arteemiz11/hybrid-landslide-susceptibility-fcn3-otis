# Coupling a Transferred Optical–Topographic Landslide Susceptibility Model with FourCastNet 3 Water-Vapor Forecasts: A Hindcast of Hurricane Otis (2023), Southern Mexico

**Authors:** Adhara Alejandra Avendaño Barajas, Leopoldo Altamirano Robles, Raquel Díaz Hernández, Saúl Zapotecas Martínez, José de Jesús Velázquez Arreola, and Iván Gómez Arista  
**Affiliation:** Instituto Nacional de Astrofísica, Óptica y Electrónica (INAOE), Santa María Tonantzintla, Puebla, Mexico  
**License:** MIT

---

## Overview

Rapidly intensifying tropical cyclones trigger shallow slides and boulder-rich debris flows across weathered coastal mountains, yet convective storm clouds obscure optical satellites at landfall and wet-season canopy greening lowers optical susceptibility scores in seasonally dry tropical forests (*selva baja caducifolia*).

This repository provides the pre-trained classifier, Google Earth Engine (GEE) and Python notebooks, table-reproduction script, daily FourCastNet 3 (`FCN3`) water-vapor rasters, GeoJSON evaluation coordinates, statistical sensitivity tables, and cartographic figures for our exploratory multiscale hindcast over central Guerrero, southern Mexico (`100.2856°W–99.4257°W`, `16.6210°N–17.2828°N`; `EPSG:4326`; **`5,012.12 km²`** WGS 84 ellipsoidal mainland area) during Category 5 Hurricane Otis (October 2023):

- **Transferred 30 m `AdaBoost` (`SAMME`) baseline (`models/modelo_adaboost_deslizamientos.pkl`):** Calibrated at Pico de Orizaba ($N = 744$: 335 documented historical failures paired with 409 stable control sites outside a 5 km exclusion buffer; stratified 10-fold CV ROC-AUC `0.914`, spatially blocked $k$-means CV ROC-AUC `0.742`) on eight physical predictors (`DEM`, `slope`, `NDVI`, `NBR`, `NDWI`, `SWIR`, `Moisture`, and annual CHIRPS rainfall `PRE_ANUAL` in mm/yr) and applied to Guerrero without local retraining (`SAMME` continuous bounds `[0.119, 0.881]`).
- **Seasonal canopy dynamics across 2023 (`data/Tabla_Evolucion_Anual_2023.csv`):** Across all 46 eight-day Landsat 8/9 Collection 2 Level-2 Surface Reflectance composites of 2023, uncoupled Critical Susceptibility Area ($S \ge 0.60$) peaked during dry-season leaf fall in `1–8 May` (`1,832.90 km²`; `393.94 km²` *Very High*) and contracted by `78.9%` after monsoon canopy closure in `13–20 August` (`385.94 km²`; `20.70 km²` *Very High*).
- **8-cycle backward cloud gap-filling and `FCN3` coupling:** Pre-storm cloud voids in the 16–23 October retrospective baseline ($\hat{S}_{\text{base}}$: `77.07%` raw clear-sky coverage) were filled strictly backward across up to eight prior 8-day composites ($t_0 - 1$ to $t_0 - 8$, reaching `100.00%` coverage at $k = 8$, `0.00 km²` voids) before forming an uncalibrated multiplicative coupled index ($\alpha = 0.5$) with bilinearly resampled daily peak Total Column Water Vapor (`TCWV`, normalized across `35.0–62.7 kg/m²`) from a single 120-h `FCN3` forecast initialized 78 h before landfall (`22 October 2023, 00:00 UTC`; 20 six-hour steps).
- **Selective spatial amplification and exploratory site evaluation:** Coastal lagoons and alluvial plains remained below `0.20` ($\Delta S < 0.05$), whereas critical area rose by `60.3%–70.9%` (`608.68–649.01 km²` vs. `379.75 km²` in $\hat{S}_{\text{base}}$) across 22–26 October. Exact co-located (`1 × 1`) scores exceeded `0.80` on 24 and 25 October at **`9/11` documented sites (`81.8%`; 95% Wilson CI `52.3%–94.9%`)**, up from `1/11` (`9.1%`) uncoupled (`8/11` at matched `3.43%` baseline area and under a spatially uniform moisture control): all **nine hillslope and highway cut-slope scars (`9/9 = 100.0%`, IDs 3–11)** scored `0.87–1.00`, whereas two low-gradient alluvial-fan flood/debris settlement centroids (`IDs 1–2`) stayed at `0.26–0.42` below steeper feeder ravine headwalls (`1.00`). Because evaluation is presence-only inside a coastal cluster near Acapulco, these results test retrospective workflow feasibility rather than independent predictive skill.

![Study Area Map](figures/Fig01_Study_Area_Map.png)
*Figure 1. Study area in central Guerrero, southern Mexico (`5,012.12 km²` mainland domain), plotted over the 30 m SRTM DEM with documented evaluation sites ($N = 11$) and the best-track path of Category 5 Hurricane Otis (October 2023). Map lines delineate study areas and do not necessarily depict accepted national boundaries.*

![Methodology Flowchart](figures/Fig02_Methodology_Flowchart.png)
*Figure 2. Overview of the coupled 30 m `AdaBoost`–FourCastNet 3 (`FCN3`) hindcast workflow.*

---

## Conditioning Predictors and Seasonal Canopy Dynamics (2023)

Across the $T = 50$ depth-5 decision trees (`SAMME`, learning rate `0.1`), static topography accounts for `52.52%` of total Gini importance (`slope`: `31.86%`, `DEM`: `20.66%`), static annual CHIRPS precipitation (`PRE_ANUAL`, mm/yr) accounts for `15.04%`, and the five Landsat 8/9 spectral indices contribute `32.44%` (`NDVI`: `11.96%`, `SWIR`: `5.34%`, `Moisture`: `5.31%`, `NBR`: `5.03%`, `NDWI`: `4.80%`).

![Conditioning Factors](figures/Fig03_Conditioning_Factors.png)
*Figure 3. Conditioning layers at 30 m spatial resolution across central Guerrero: (a) DEM, (b) Slope, (c) NDVI, (d) NBR, (e) NDWI, (f) SWIR (Band 6), (g) Spectral Moisture index, and (h) diagnostic 8-day peak CHIRPS rainfall (static annual `PRE_ANUAL` in mm/yr entered the classifier).*

![Seasonal Dynamics Maps](figures/Fig04_Seasonal_Dynamics_2023.png)
*Figure 4. Illustrative uncoupled 30 m `AdaBoost` susceptibility composites across four stages of 2023: (a) 1–8 Jan, (b) 9–16 May (late dry-season defoliation), (c) 5–12 Aug (wet-season canopy green-up), and (d) 9–16 Nov (post-Otis).*

![Annual Time Series](figures/Fig05_Annual_Dynamics_Time_Series.png)
*Figure 5. 2023 multi-temporal evolution across the 14 low-cloud benchmark composites ($\ge 89.5\%$ valid land coverage) and the coupled `AdaBoost`–`FCN3` storm peak: (a) regional mean and 90th percentile; (b) equal-area Critical Susceptibility Area ($S \ge 0.60$, km²).*

---

## Hydrometeorological Coupling Formulation

Pre-hurricane cloud gaps (`QA_PIXEL` Bits 3 and 4) in the 16–23 October 2023 baseline ($t_0$) are filled strictly backward using the most recent valid pixel across up to $K = 8$ preceding 8-day composites ($t_0 - 1$ to $t_0 - 8$). Daily maximum `FCN3` column water vapor (`TCWV`, kg/m²) across each four-step daily block $d \in \{\text{22 Oct}, \dots, \text{26 Oct}\}$ is bilinearly resampled from `0.25°` to 30 m, scaled to $[0, 1]$, and coupled multiplicatively ($\alpha = 0.5$) into an uncalibrated index:

$$
W_{\text{norm}}(x, y, d) = \text{clip}\left( \frac{\text{TCWV}(x, y, d) - 35.0}{62.7 - 35.0}, \; 0, \; 1 \right)
$$

$$
S_{\text{coupled}}(x, y, d) = \text{clip}\left( \hat{S}_{\text{base}}(x, y) \times \left[ 1 + 0.5 \cdot W_{\text{norm}}(x, y, d) \right], \; 0, \; 1 \right)
$$

![FCN3 Moisture Forecast](figures/Fig06_FCN3_TCWV_Forecast_5Days.png)
*Figure 6. Daily maximum Total Column Water Vapor ($\text{TCWV}_{\max}$, kg/m²) forecasted by FourCastNet 3 for 22–26 October 2023.*

![5-Day Coupled Susceptibility](figures/Fig07_Coupled_Susceptibility_5Days.png)
*Figure 7. Daily coupled `AdaBoost`–`FCN3` landslide susceptibility maps ($S_{\text{coupled}}$, 30 m, $\alpha = 0.5$) from 22 to 26 October 2023.*

---

## Equal-Area Five-Class Transitions and Exploratory Site Evaluation

### Daily equal-area surface extent (`km²` and domain `%`; $A_{\text{total}} = 5,012.12\text{ km}^2$)

| Susceptibility Class | Baseline ($\hat{S}_{\text{base}}$) | 22 Oct | 23 Oct | 24 Oct | 25 Oct | 26 Oct |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Very Low** (`[0.0, 0.2)`) | 3,254.03 (64.92%) | 3,112.03 (62.09%) | 3,102.31 (61.90%) | 3,130.68 (62.46%) | 3,135.63 (62.56%) | 3,120.11 (62.25%) |
| **Low** (`[0.2, 0.4)`) | 951.08 (18.98%) | 733.64 (14.64%) | 732.62 (14.62%) | 728.81 (14.54%) | 950.03 (18.95%) | 732.44 (14.61%) |
| **Medium** (`[0.4, 0.6)`) | 427.25 (8.52%) | 525.34 (10.48%) | 528.17 (10.54%) | 543.95 (10.85%) | 315.02 (6.29%) | 535.12 (10.68%) |
| **High** (`[0.6, 0.8)`) | 361.08 (7.20%) | 426.49 (8.51%) | 416.30 (8.31%) | 436.84 (8.72%) | 453.69 (9.05%) | 432.91 (8.64%) |
| **Very High** (`[0.8, 1.0]`) | 18.67 (0.37%) | 214.63 (4.28%) | 232.71 (4.64%) | 171.84 (3.43%) | 157.75 (3.15%) | 191.55 (3.82%) |
| **Critical** ($\ge 0.60$) | **379.75 (7.58%)** | **641.12 (12.79%)** | **649.01 (12.95%)** | **608.68 (12.14%)** | **611.44 (12.20%)** | **624.46 (12.46%)** |
| **Critical change vs. base** | — | **+68.8%** | **+70.9%** | **+60.3%** | **+61.0%** | **+64.4%** |

![Baseline vs Coupled and Anomaly](figures/Fig08_Baseline_vs_Coupled_Anomaly.png)
*Figure 8. Regional comparison for 24 October 2023: (a) pre-Otis baseline $\hat{S}_{\text{base}}$, (b) coupled $S_{\text{coupled}}$, and (c) susceptibility gain ($\Delta S = S_{\text{coupled}} - \hat{S}_{\text{base}}$).*

![Categorical Transition Chart](figures/Fig10_Categorical_Area_Transition.png)
*Figure 9. Equal-area surface extent (`km²`) across the five susceptibility classes from $\hat{S}_{\text{base}}$ through 22–26 October 2023.*

### Co-located (`1 × 1` pixel) evaluation across $N = 11$ documented post-Otis locations

![Urban Validation Acapulco](figures/Fig09_Urban_Validation_Acapulco.png)
*Figure 10. Acapulco–Coyuca urban and federal highway detail comparing (a) baseline $\hat{S}_{\text{base}}$ and (b) 24 October coupled $S_{\text{coupled}}$ at the $N = 11$ documented sites.*

| ID | Site / Corridor | Lon (°W), Lat (°N) | Geomorphic / Damage Setting | $\hat{S}_{\text{base}}$ | $S_{\text{coupled}}$ (24 Oct) | $S_{\text{coupled}}$ (25 Oct) | $\Delta S$ (24 Oct) |
| :-: | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | San Isidro Labrador* | 99.9642, 16.8928 | Alluvial-fan flood/debris deposit | 0.30 (L) | 0.42 (M) | 0.40 (M) | +0.12 (+40.6%) |
| 2 | El Pedregoso* | 99.9565, 16.8985 | Alluvial-fan flood/debris deposit | 0.19 (VL) | 0.26 (L) | 0.25 (L) | +0.08 (+40.2%) |
| 3 | Libramiento Poniente (km 17) | 99.9457, 16.8993 | Highway cut and drainage collapse | 0.63 (H) | 0.87 (VH) | 0.83 (VH) | +0.25 (+39.9%) |
| 4 | Anfiteatro Norte (Palma Sola) | 99.9012, 16.8845 | Amphitheater debris-flow slope | 0.75 (H) | 1.00 (VH) | 0.99 (VH) | +0.25 (+32.9%) |
| 5 | Los Dragos | 99.8907, 16.8837 | Hillslope and structural collapse | 0.78 (H) | 1.00 (VH) | 1.00 (VH) | +0.22 (+28.4%) |
| 6 | Alta Laja | 99.8781, 16.8724 | Amphitheater boulder-slide slope | 0.75 (H) | 1.00 (VH) | 0.99 (VH) | +0.25 (+32.9%) |
| 7 | Vista Hermosa | 99.8705, 16.8708 | Upper slope collapse | 0.73 (H) | 1.00 (VH) | 0.97 (VH) | +0.27 (+36.6%) |
| 8 | Loma Larga | 99.8667, 16.8864 | Steep slope debris scar | 0.76 (H) | 1.00 (VH) | 1.00 (VH) | +0.24 (+31.0%) |
| 9 | Av. Escénica | 99.8508, 16.8427 | Coastal ridge cut collapse | 0.80 (VH) | 1.00 (VH) | 1.00 (VH) | +0.20 (+25.0%) |
| 10 | La Venta (km 360, Mex-95D)** | 99.8226, 16.9190 | Highway embankment/cut collapse | 0.80 (H) | 1.00 (VH) | 1.00 (VH) | +0.20 (+25.7%) |
| 11 | Kilómetro 21 (Mex-95) | 99.8209, 16.9796 | Highway slide and bridge approach | 0.77 (H) | 1.00 (VH) | 0.99 (VH) | +0.23 (+30.6%) |
| — | **Mean ± SD, all sites ($N = 11$)** | — | — | **0.659 ± 0.203** | **0.869 ± 0.254** | **0.856 ± 0.258** | **+0.210 (+31.8%)** |
| — | **Mean ± SD, hillslope/cut ($n = 9$)** | — | — | **0.752 ± 0.049** | **0.986 ± 0.039** | **0.975 ± 0.053** | **+0.234 (+31.2%)** |
| — | **Hit Rate $\text{HR}_{0.80}$ ($N = 11$ [95% CI])** | — | — | **1/11 (9.1% [1.6–37.7])** | **9/11 (81.8% [52.3–94.9])** | **9/11 (81.8% [52.3–94.9])** | **+72.7 pp** |
| — | **Hit Rate $\text{HR}_{0.80}$ ($n = 9$ [95% CI])** | — | — | **1/9 (11.1% [2.0–43.5])** | **9/9 (100% [70.1–100])** | **9/9 (100% [70.1–100])** | **+88.9 pp** |

*\*Low-gradient alluvial-fan settlement centroids; feeder ravine headwalls 390 m NNE (`99.9630°W, 16.8961°N`) and 242 m S (`99.9568°W, 16.8964°N`) score `0.75 → 1.00` and `0.72 → 1.00`. \*\*Unrounded $\hat{S}_{\text{base}} = 0.796 < 0.800$ (vs. `0.800` at ID 9).*

- **Equal-area baseline check:** The top `3.43%` (`171.84 km²`) of $\hat{S}_{\text{base}}$ pixels ($\hat{S}_{\text{base}} \ge 0.669$) captures `8/11` sites (`72.7%`, $\text{FR} = 21.21$, missing *Libramiento Poniente*).
- **Spatially uniform moisture control:** Replacing $W_{\text{norm}}(x, y, d)$ on 24 October with its domain mean ($\overline{W}_{\text{norm}} = 0.543$, $\overline{\text{TCWV}} = 50.0\text{ kg/m}^2$) likewise captures `8/11` sites while inflating *Very High* area by `53%` over drier inland ridges to `263.13 km²` ($\text{FR}_{\text{VH}} = 13.86$ vs. `23.86` overall and `29.15` on hillslope/cut sites with spatially resolved `FCN3` vapor).

---

## Repository Structure

```text
├── models/
│   └── modelo_adaboost_deslizamientos.pkl        # Pre-trained SAMME AdaBoost classifier (N = 744)
├── notebooks/
│   ├── 01_AdaBoost_Susceptibility_GEE.ipynb      # GEE extraction (PRE_ANUAL), chunked inference, and 8-cycle gap-filling
│   └── 02_FCN3_Coupling_Hurricane_Otis.ipynb     # 120-h FCN3 forecast, bilinear resampling, coupling, and Wilson CIs
├── data/
│   ├── FCN3_tcwv_2023-10-22.tif .. 26.tif        # Daily peak FCN3 TCWV rasters (0.25°, kg/m²)
│   ├── post_otis_11_sites.geojson                # GeoJSON point features, sources, and multi-support scores (N = 11)
│   ├── Tabla_Completa_5_Clases_Otis.csv          # Daily equal-area surface extent (km², %) across 5 classes
│   ├── Tabla_Evolucion_Anual_2023.csv            # 2023 multi-temporal equal-area benchmark series
│   ├── Sitios_Derrumbes_CENAPRED_SICT.csv        # Co-located (1x1) & 3x3/5x5 scores and sources for N = 11 sites
│   ├── Table_S1_TOA_vs_SR_Comparison.csv         # Paired L8 TOA vs. C2 L2 SR comparison & quantiles (N = 744)
│   ├── Table_S2_TCWV_Bounds_Sensitivity.csv      # Monotonic sensitivity across 16 (TCWV_base, TCWV_max) pairs
│   └── Table_S3_Alpha_Weight_Sensitivity.csv     # Monotonic sensitivity across storm weighting factor alpha
├── figures/
│   ├── Fig01_Study_Area_Map.png .. Fig10_*.png   # Main manuscript figures (450/300 DPI)
│   └── FigS1_Predictor_Distributions.png         # Calibration vs. Guerrero predictor density distributions
├── reproduce_tables.py                           # Standalone script verifying Table 2, Table 3, Wilson CIs, and S2/S3
├── requirements.txt                              # Python package dependencies
└── LICENSE                                       # MIT License
```

## Installation and Verification

```bash
pip install -r requirements.txt
python reproduce_tables.py
```
