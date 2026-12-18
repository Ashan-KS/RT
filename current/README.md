# The current AML methods on IBM AML

Two current approaches on **IBM AML HI-Small**, with the same day split as `historic_benchmark/`: train days 0–5, validation 6–7, test 8–17.

---

## What is here

| Notebook | Method | Paper | What it does |
|---|---|---|---|
| `04a_gfp_extract_colab.ipynb` | Graph Feature Preprocessor (GFP) | Altman 2023, Blanuša 2024 | extracts graph-pattern features (cycles, fan-in, fan-out in a 24 h window) with IBM's `snapml`, in time order, and saves them as Parquet |
| `04b_altman_blanusa_gfp_gbdt.ipynb` | GFP + LightGBM / XGBoost | Altman 2023, Blanuša 2024 | trains both tree models on the GFP features plus the transaction's own columns, tuned on validation PR-AUC, 5 seeds |
| `05_multi_gin_eu.ipynb` | Multi-GIN + EU | Egressy 2024 | the graph network with reverse message passing, port numbers, ego IDs and edge updates, with IBM/Multi-GNN's settings; 60 epochs, best epoch by validation F1, 5 seeds |
| `05b_multi_gin_eu_parity_eval.ipynb` | Multi-GIN + EU, re-scored | Egressy 2024 | loads the 5 saved checkpoints, without retraining, and computes the metrics the other methods report (PR-AUC, F1 at a validation cutoff, recall in the top 0.5%) |

- **Order:** 04a runs before 04b; 05 runs before 05b.
- **An adapted Dumitrescu variant** is a historic method, so it is in `historic_benchmark/dumitrescu_variant/`.

---

## What it shows

Test days 8–17; a random guess has **PR-AUC 0.002**. Mean of 5 seeds.

| Model | PR-AUC | F1 at 0.5 | F1 at the validation cutoff | Recall in the top 0.5% |
|---|---|---|---|---|
| XGBoost + GFP | **0.672** | 0.529 | 0.653 | 0.748 |
| LightGBM + GFP | 0.651 | 0.517 | 0.620 | 0.729 |
| Multi-GIN + EU (05b) | 0.615 | 0.596 | 0.629 | 0.684 |

| Against the paper (Egressy 2024, Table 2, Small HI, illicit F1 %) | Paper | Here, F1 at 0.5 | Here, F1 at the validation cutoff |
|---|---|---|---|
| Multi-GIN + EU | 64.79 ± 1.22 | 59.62 ± 8.16 | 62.86 ± 4.78 |
| LightGBM + GFP | 62.86 ± 0.25 | 51.74 ± 1.54 | 61.98 ± 2.66 |
| XGBoost + GFP | 63.23 ± 0.17 | 52.88 ± 1.68 | 65.27 ± 1.79 |

- **Std:** this table uses the population std (ddof = 0), as `historic_benchmark/results/summary.md` does; notebooks 04b, 05 and 05b print the sample std (ddof = 1), so their ± is slightly larger (e.g. 59.62 ± 9.13 for Multi-GIN in 05b).
- **05 against 05b:** 05b re-scores the 5 saved checkpoints of 05 in a fresh pass, with random neighbour sampling, so its numbers differ slightly from 05's (F1 59.62 against 59.65). Every Multi-GIN number in the report comes from 05b.
- **Multi-GIN:** one of the 5 seeds lands at 44.68, which pulls the mean down; the other four are between 59.12 and 69.26.
- **Compared with the early methods:** `historic_benchmark/historic_benchmark.ipynb`, part 8. These results are saved there in `results/current/runs.csv`.

---

## Running it

The notebooks keep their saved outputs, so **reading them needs no rerun**. Notebook 04a ran on Google Colab (so its cells have no execution numbers); it only extracts features, and the results come from 04b.

To recompute:

| Notebook | Where | Needs |
|---|---|---|
| 04a, 04b | Google Colab (a T4 GPU helps), or a local machine that is not Windows (04a stops on Windows: `snapml`'s graph features do not support it) | `HI-Small_Trans.csv` in Google Drive (`/MyDrive/RT-AML`) or one folder up; 04a builds its own Python 3.11 environment for `snapml` |
| 05, 05b | a local NVIDIA GPU (6 GB is enough) and 16 GB RAM | `HI-Small_Trans.csv` in this folder or one folder up; 05b needs the checkpoints from 05 in `checkpoints/` |

- **The data:** IBM AML HI-Small, from Kaggle ("IBM Transactions for Anti Money Laundering"), not in this folder.
- **Run time:** Multi-GIN + EU takes about 12.5 h per seed on a laptop GPU; GFP feature extraction (04a) takes about 1.9 h on 2 Colab CPUs, and the GFP tree models then take about 5 (LightGBM) and 17 (XGBoost) minutes per seed.
- **Outputs** (results JSON, test scores, checkpoints) go to `results/` and `checkpoints/` next to the notebooks.
