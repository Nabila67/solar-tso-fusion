# How far ahead do live measurements help?

Code and results for the paper

> N. A. Khodeir and M. S. Eltohamy, *How Far Ahead Do Live Measurements Help? Fusing a Grid Operator's Solar Forecast with Temporal Convolutional Nowcasts* (submitted).

The study asks how much a measurement-driven forecast can add to the photovoltaic (PV) forecast that the Belgian grid operator Elia already publishes, at horizons from 15 minutes to 6 hours. Two temporal convolutional networks (TCNs), one on recent measurements and one on Elia's day-ahead forecast, are combined by a gate whose weight shows when each source is trusted. Every input is restricted to information available at the forecast origin, and automated tests check this.

## Contents

| File | What it is |
|---|---|
| `Solar_TSO_Fusion_pipeline.ipynb` | Full pipeline: data loading, leakage tests, all models and baselines, metrics, significance tests. The outputs shown are those of the run reported in the paper. |
| `make_paper_figures.py` | Draws Figs. 1–4 of the paper from the files in `results/`. |
| `results/` | Outputs of the paper's run (see the table below). |
| `figures/` | The figures produced by `make_paper_figures.py`. |
| `requirements.txt` | Python packages. |

### Where each result in the paper comes from

| Paper | File in `results/` |
|---|---|
| Table 2 (nRMSE by horizon) | `table2_nRMSE.csv`, `metrics_summary.csv`, `metrics_by_seed.csv` |
| Table 3 (Diebold–Mariano tests) | `dm_tests_gate_vs_others.csv` |
| Table 4 (results by sky regime) | `table4_by_regime.csv` |
| Table 5 (gate ablation) | `metrics_summary.csv` (rows `gate*`), `dm_tests_gate_vs_others.csv` |
| Fig. 2 (skill vs horizon) | `metrics_summary.csv` |
| Figs. 3–4 (gate behaviour) | `gate_alpha_test.csv` |
| Training details | `training_log.csv`; per-sample test predictions in `test_predictions.npz` |

## Data

The data are **not** included in this repository. They are public and can be downloaded from the Elia Open Data portal:

1. Open the dataset *Photovoltaic power production estimation and forecast on Belgian grid (Historical)*, `ods032`: <https://opendata.elia.be/explore/dataset/ods032/>.
2. Filter on region **Belgium** and download one year at a time (2021, 2022, 2023, 2024) as Excel.
3. Save the files next to the notebook as `SolarForecast_2021.xlsx`, `SolarForecast_2022.xlsx`, `SolarForecast_2023.xlsx` and `SolarForecast_2024.xlsx` (`.xls` and `.csv` also work).

The notebook expects the columns *Most recent forecast*, *Day-Ahead forecast*, *Week-Ahead forecast*, *Real-time Upscaled Measurement*, *Corrected Upscaled Measurement*, *Monitored Capacity* and *Day-Ahead forecast (11h00)*; names are matched by keyword. Timestamps are read as Belgian local time and converted to UTC. The coverage table printed by the notebook should be close to 1.0 for every year.

Elia changed the publication of this dataset in October 2026 (new dataset identifiers; the week-ahead forecast was replaced by a 10-day forecast). If you download after that date, check that the column names above are still present.

## How to run

**Google Colab (recommended):** upload the notebook and the four data files, choose a GPU runtime and run all cells. The first cell installs `pvlib` and `lightgbm`.

**Local machine:**

```bash
pip install -r requirements.txt
jupyter notebook Solar_TSO_Fusion_pipeline.ipynb      # run all cells
python make_paper_figures.py results figures          # publication figures
```

Set `QUICK = True` in the configuration cell for a short smoke test (about 15 minutes, subsampled data, results not meaningful).

The full run trains 10 neural configurations × 3 seeds plus LightGBM; on one NVIDIA A100 (40 GB) each neural model takes about 1.5 minutes. GPU training is not bit-for-bit deterministic, so a rerun can differ from the reported values in the second decimal.

## Main settings

| Setting | Value |
|---|---|
| Train / validation / test | 2021–2022 / 2023 / 2024 |
| Horizons | 15 min, 1 h, 3 h, 6 h |
| Input window | 96 quarter-hours (24 h) |
| Operator forecast | Elia day-ahead, treated as available from 18:00 local time on the day before delivery |
| Errors | % of monitored capacity, daytime targets (solar elevation > 5°) |
| Seeds | 0, 1, 2 |

## Licence

Code: MIT licence (see `LICENSE`). The Elia data remain subject to the terms of the Elia Open Data portal.

## Citation

If you use this code, please cite the paper above. [Full reference to be added after publication.]

## Contact

Nabila A. Khodeir, Electronics Research Institute, Cairo, Egypt (nkhodeir@eri.sci.eg).
