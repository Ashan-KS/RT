# The early AML methods on IBM AML, in one notebook

`historic_benchmark.ipynb` runs five early papers' methods on **IBM AML HI-Small**, with the **same day split** as our current implementation.

---

## What it shows

Test days 8–17. Only 0.19% of test transactions are laundering, so a random guess has **PR-AUC 0.002**. Each row is the best of its kind **on the validation days**, never on test.

| Kind | Best model | Paper | PR-AUC |
|---|---|---|---|
| Tree | Current: GFP + XGBoost | Altman 2023, Blanuša 2024 | 0.672 |
| Tree | **Bank-style XGBoost** | Jullum 2020 | **0.619** |
| Graph | Current: Multi-GIN + EU | Egressy 2024 | 0.615 |
| Tree | Random Forest + account history | Weber 2019 | 0.268 |
| Graph | Skip-GCN | Weber 2019 | 0.254 |
| Linear | Logistic Regression + history + embedding | Weber 2019 | 0.152 |
| Unsupervised | Sequence matching (looks 2 days ahead; 0.016 past only) | Liu 2008 | 0.069 |
| Unsupervised | ABOD | Lorenz 2020 | 0.003 |
| Unsupervised | Isolation Forest, egored | Dumitrescu 2022 | 0.003 |

- **Without labels, little works** (best: Liu's sequence matching, 0.069, mostly from looking ahead); labels plus each account's history is what does.
- **Jullum is level with Multi-GIN:** the bootstrap interval of the gap includes 0 (part 8.3).
- **Multi-GIN's lead over Weber is not from what it is given:** our models, given its wider view or its raw inputs, do not catch up (part 8.4).
- **Single alerts are explained** for Jullum's model, and the explanations tested (part 9).
- **Every run** is in `results/summary.md`. **Current rows** are the current methods' saved results; their code is in `../current/`.

---

## Reading the saved results

1. **Install** Python 3.13, then in this folder:

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m ipykernel install --user --name weber2019 --display-name "Python (weber2019)"
```

2. **Open** `historic_benchmark.ipynb` with that kernel.
3. **Run All.**

- **No data needed:** every step reads its files in `results/`, so **nothing is re-trained**.
- **One kernel name, two environments:** `historic/` and `historic_benchmark/` each build their own `.venv` with different packages, but both register the kernel `weber2019`, so the second install replaces the first. Before opening a notebook, rerun its folder's `ipykernel install` line so the kernel points to the matching `.venv`.

---

## The data

Only needed to recompute.

- **Download** `HI-Small_Trans.csv` from [Kaggle: IBM Transactions for Anti Money Laundering](https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml).
- **Put it** in `data/ibm_aml/`.
- **Expect** 5,078,345 transactions, 5,177 of them laundering.
- **Our copy** came from the Hugging Face mirror `bbfizp/AMLSim-HI-Small`, with the same counts.

---

## Recomputing

- **One step:** delete its files in `results/`, after copying them somewhere safe, then run the notebook.
- **Everything:** set `RERUN = True` (section 0). This overwrites every saved result.
- **Needs:** 16 GB of memory and about 10 GB of disk for the cache and test scores.
- **Without our `data/`:** the zip has no `data/` folder (9 GB). Viewing needs only `results/`. To recompute, download the IBM file into `data/ibm_aml/` (see "The data"); the caches are rebuilt from it. The bootstrap (8.3) also needs the saved test scores in `data/scores/`: without them every model must be rerun first, and the Multi-GIN scores (`multi_gin_05b_best.npy`) come only from the current methods' saved run.
- **XGBoost steps** run in a second Python process, because XGBoost and PyTorch crash together on macOS.

| Part | Time on a laptop CPU (Apple M5) |
|---|---|
| Features and checks (part 1, once) | about 15 min |
| Lorenz | about 40 min |
| Weber: LR, RF, MLP, XGBoost | about 30 min |
| Weber: drift | about 1.5 h |
| Weber: EvolveGCN | about 15 min |
| Weber: GCN and Skip-GCN | about 2 h |
| Weber: with GCN embeddings | about 2 h |
| Jullum | about 30 min |
| Dumitrescu | a few minutes |
| Liu | about 1 min |
| Bootstrap intervals (8.3) | a few minutes |
| Fairness checks (8.4) | about 1 h |
| Explanations (part 9) | about 2 min |

- **Don't run two jobs at once:** they compete for memory.
- **New numbers may differ slightly** for the neural networks and on other machines.

---

## What is in the folder

| File / folder | What it is |
|---|---|
| `historic_benchmark.ipynb` | the notebook: all our code is defined and run in it |
| `results/` | the saved output of every step |
| [`dumitrescu_variant/`](dumitrescu_variant/README.md) | an adapted Dumitrescu version (training-day graph, 46 features, tuned), as a robustness check: PR-AUC 0.016, still near random |
| `../external/dumitrescu/` | the authors' unmodified code, shared with `historic/`, used only to check our features |
| `requirements.txt` | the environment |
| `data/` | the IBM file, the feature caches and every run's test scores (about 9 GB, **not in the zip**) |

- **Optional Libra check:** the Dumitrescu step also compares on the authors' graph if `data/libra/` holds the graph and their two feature CSVs.
- **The saved log** of that comparison is in `results/dumitrescu/`.
