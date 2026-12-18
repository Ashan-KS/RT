# AML detection: historic and current implementations (CM4604, Task 5)

The code behind **Section 5** of the report *AML Detection in Financial Crime Monitoring: From Rule-Based Systems to Multigraph Neural Networks*. Run instructions are also in the report's **Appendix D**.

- **Nothing needs to run:** every notebook is saved with its outputs, and GitHub shows them as they are.
- **No data in the repo:** the datasets and caches (about 9 GB) are downloaded or rebuilt; each folder's README says how.

---

## What was done

- **Historic:** five early methods (Liu 2008, Weber 2019, Lorenz 2020, Jullum 2020, Dumitrescu 2022).
  - Three of them were first **reproduced on their own data** to check the code.
  - All five were then run on **IBM AML HI-Small**.
- **Current:** two recent methods on the same data, split and metrics.
  - Graph patterns + LightGBM / XGBoost (Altman 2023, Blanuša 2024).
  - Multi-GIN + EU (Egressy 2024).

| Result on IBM AML (test days 8–17) | PR-AUC |
|---|---|
| XGBoost + graph patterns (current) | **0.672** |
| Jullum's bank XGBoost (historic) | **0.619**, level with Multi-GIN (bootstrap) |
| Multi-GIN + EU (current) | 0.615 |
| Weber's random forest + account history (historic) | 0.268 |
| Methods without labels (Liu, Lorenz, Dumitrescu) | 0.003–0.069 |

*A random guess scores 0.002.*

---

## Where to find each part of the report

| Report section | Open this | Part |
|---|---|---|
| 5.2.1 Reproduction on the original data (Lorenz, Weber, Dumitrescu) | [`historic/historic.ipynb`](historic/historic.ipynb) | parts 1–3 |
| 5.2.2 The five historic methods on IBM AML | [`historic_benchmark/historic_benchmark.ipynb`](historic_benchmark/historic_benchmark.ipynb) | parts 1–6 |
| 5.2.2 Adapted Dumitrescu (robustness check) | [`historic_benchmark/dumitrescu_variant/`](historic_benchmark/dumitrescu_variant/) | – |
| 5.3.1 Graph patterns + LightGBM / XGBoost | [`current/04a_gfp_extract_colab.ipynb`](current/04a_gfp_extract_colab.ipynb), then [`current/04b_altman_blanusa_gfp_gbdt.ipynb`](current/04b_altman_blanusa_gfp_gbdt.ipynb) | – |
| 5.3.2 Multi-GIN + EU | [`current/05_multi_gin_eu.ipynb`](current/05_multi_gin_eu.ipynb), then [`current/05b_multi_gin_eu_parity_eval.ipynb`](current/05b_multi_gin_eu_parity_eval.ipynb) | – |
| 5.5 Results table, bootstrap, parity and raw-columns checks | `historic_benchmark/historic_benchmark.ipynb` | parts 7–8 |
| 5.6 Explaining single alerts (TreeSHAP, deletion and stability tests) | `historic_benchmark/historic_benchmark.ipynb` | part 9 |

- **Every number in one place:** [`historic_benchmark/results/summary.md`](historic_benchmark/results/summary.md).

---

## The folders

| Folder | What it holds |
|---|---|
| [`historic/`](historic/README.md) | three papers reproduced on their own data (Elliptic, Libra bank graph) |
| [`historic_benchmark/`](historic_benchmark/README.md) | the five historic methods on IBM AML, the comparison with the current methods, and the explanations |
| [`current/`](current/README.md) | the two current methods on IBM AML |
| [`external/`](external/README.md) | the third-party code, unmodified (Feedzai's Lorenz code, IBM's EvolveGCN, Dumitrescu's code) |
| [`external_sorted/`](external_sorted/README.md) | a reading copy of `external/`, split into the files used and not used |
| `official_runs/` | our scripts that set up and launch the third-party code |

- **Settings changed only outside the third-party code:** in our config files and launch scripts.

---

## To rerun (optional)

- **Historic notebooks:**
  - Python 3.13 and the **Python (weber2019)** kernel; setup is in `historic/README.md` and `historic_benchmark/README.md`. Each folder has its own `.venv`, so re-register the kernel from the folder you are about to open.
  - `historic.ipynb` needs internet on its first run, to download Elliptic (about 800 MB); `historic_benchmark.ipynb` reads its saved `results/` offline.
  - They read the saved `results/` first and compute only what is missing.
- **IBM AML data:** `HI-Small_Trans.csv` from Kaggle ("IBM Transactions for Anti Money Laundering"), placed in `historic_benchmark/data/ibm_aml/`.
- **Current notebooks:**
  - 04a and 04b run on Google Colab.
  - 05 and 05b need an NVIDIA GPU, about 12.5 h per seed.
  - Details are in `current/README.md`.
