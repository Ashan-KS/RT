# Official code: what was used and what was not

**A sorted copy of `../external/`, for reading.** The notebooks run the complete repositories in `../external/`, not this folder.

- **`used/`:** files that do work in our runs, in pipeline order.
- **`not_used/`:** the rest.
- **Not copied:** `AD_reduced_egonet.zip` stays only in `../external/dumitrescu/`, where `setup_dumitrescu.sh` checks its checksum.

---

## Used

| Stage | Files | What happens |
|---|---|---|
| `1_lorenz/1_load_and_split/` | `elliptic_data_preprocessing.py`, `preprocessing.py` | load Elliptic, split by time step |
| `1_lorenz/2_detect_and_flag/` | `anomaly_detection_benchmark.py`, `models.py` | fit the detectors, flag the top x% |
| `1_lorenz/3_score/` | `model_performance.py` | illicit F1 |
| `1_lorenz/4_supervised_reference/` | `supervised_baseline.py`, `plotting.py` | the models with labels |
| `2_weber_evolvegcn/1_start/` | `parameters_elliptic_egcn_o_weber.yaml` (our config), `run_exp.py`, `utils.py` | read settings, build everything |
| `2_weber_evolvegcn/2_data/` | `elliptic_construction.md`, `elliptic_temporal_dl.py`, `node_cls_tasker.py`, `taskers_utils.py`, `splitter.py` | one graph per time step |
| `2_weber_evolvegcn/3_model/` | `egcn_o.py`, `models.py`, `Cross_Entropy.py` | EvolveGCN-O, classifier, loss |
| `2_weber_evolvegcn/4_train_and_score/` | `trainer.py`, `logger.py` | train, pick the epoch, test |
| `3_dumitrescu/1_features/` | `graph_to_features.py` | egonet, reduced egonet, random walks |
| `3_dumitrescu/2_detect_and_evaluate/` | `main.py` (the entry point, calls the features file) | Isolation Forest, detections |

- **Weber:** only EvolveGCN is official code. The rest of Weber is our own, inside the notebook.
- **A used file can hold unused parts.** In EvolveGCN's `models.py` only the `Classifier` runs.

---

## Not used

| Repo | Not used | What it does | Why not |
|---|---|---|---|
| Lorenz | `umap_data_exploration.py` | draws a 2-D map of the data | not an experiment we reproduce |
| Lorenz | `environment.yml`, `README.md`, `License`, `.gitignore` | setup list and documents | we use our own environment file |
| EvolveGCN | `bitcoin_dl.py`, `uc_irv_mess_dl.py`, `auto_syst_dl.py`, `sbm_dl.py`, `reddit_dl.py` | load other datasets | we use Elliptic |
| EvolveGCN | `link_pred_tasker.py`, `edge_cls_tasker.py` | other prediction tasks | we classify nodes |
| EvolveGCN | `egcn_h.py` | the -H variant | we ran -O |
| EvolveGCN | `experiments/*.yaml` | settings for other runs | we use our own config |
| EvolveGCN | `log_analyzer.py`, `docker-set-up/`, `Readme.md`, `LICENSE` | tools and documents | not needed to run |
| Dumitrescu | `readme.txt` | the authors' terms | nothing to run |

- **Some are still imported:** `run_exp.py` loads the other dataset loaders, taskers and `egcn_h.py` at start-up. This is why the repositories are kept complete.

---

## Sources and licences

The code belongs to its authors. See [`../external/README.md`](../external/README.md) for sources, versions and licences.
