# Third-party code, unmodified

The three official codebases that the notebooks run. **None of it is ours, and none of it is changed.**

---

## What is here

| Folder | Whose | Source | Pinned version | Licence |
|---|---|---|---|---|
| `reaml/` | Feedzai, for Lorenz et al. (2020) | https://github.com/feedzai/research-aml-elliptic | commit `834b9ad` | see `reaml/License` |
| `dumitrescu/` | Dumitrescu, Baltoiu and Budulan (2022) | http://graphomaly.upb.ro/Software/AD_reduced_egonet.zip | the download we used (sha256-checked by `official_runs/setup/setup_dumitrescu.sh`) | free to use if the source is cited (`dumitrescu/readme.txt`) |
| `EvolveGCN/` | IBM, via an unmodified mirror (the original repo now returns 404) | https://github.com/MortadhaMannai/EvolveGCN-Evolving-Graph-Convolutional-Networks-for-Dynamic-Graphs- | commit `13f644a` | Apache 2.0 (`EvolveGCN/LICENSE`) |

---

## What was left out

- **Environments:** each codebase gets its own Python environment from `official_runs/setup/`, so none is shipped.
- **Data and outputs:** the Elliptic and Libra data, and anything the runs write.
- **EvolveGCN extras:** the `Presentation/` and `Pics/` folders and a synthetic dataset, none of which is code.
- **Git history:** this is a copy of the files at the pinned commit, so there is no `.git` folder.

---

## How it is used

- **Read:** this is the code behind the notebook's Lorenz, Dumitrescu and EvolveGCN steps.
- **Run:** the historic notebook calls the scripts in `official_runs/` only when a saved result is missing.
- **Benchmark:** it uses only `dumitrescu/graph_to_features.py`, to check our features.
- **Cited:** all three belong to their authors, and the notebook and report cite them.
