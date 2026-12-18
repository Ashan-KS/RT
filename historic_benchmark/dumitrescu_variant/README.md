# Dumitrescu 2022, adapted variant (robustness check)

`03_dumitrescu_2022_egored_iforest.ipynb` is a second, adapted version of Dumitrescu et al. (2022) on IBM AML HI-Small, with the same day split. It checks whether the faithful version in `historic_benchmark.ipynb` (part 5) fails only because it keeps the paper's settings.

---

## How it differs from the faithful version

| | Faithful (`historic_benchmark.ipynb`, part 5) | This variant |
|---|---|---|
| Graph the forest is fitted on | all 18 days (the paper ranks one whole graph) | the training days only; validation and test graphs are scored |
| Features | the paper's 7 to 14 (egonet, egored, random walk) | 46, log-scaled: added basic account features, exact 2-step return rates and walk end rates |
| Reduced egonet | neighbours with more than one link (the authors' code) | edges that lie in a triangle |
| Random walks | equal chances, as on the paper's bank graph | weighted by amount |
| Isolation Forest | the paper's settings | sample size tuned on validation PR-AUC |
| Account → transaction score | higher or mean of the two accounts, chosen on validation | the same, plus an edge-level forest ("Bridge B") |

---

## Result

Test days 8–17, mean of 5 seeds; a random guess scores PR-AUC 0.002.

| Version | PR-AUC | F1 at the validation cutoff | Recall in the top 0.5% |
|---|---|---|---|
| Faithful, egored (10 seeds) | 0.003 | – | 0.017 |
| **This variant, account scores** | **0.016** | 0.051 | 0.068 |
| This variant, transaction scores (edge-level forest, "Bridge B") | 0.016 | 0.051 | 0.069 |

- **Same conclusion:** even fitted on training days only, with more features and tuning, unsupervised graph features stay near random. The supervised models score 0.27–0.67.
- **The numbers** are saved in `../results/current/runs.csv` (settings "current version, account scores" and "current version, transaction scores").

---

## Running it

- **Reading:** this notebook ran on Google Colab and keeps its saved outputs (without execution numbers), so no rerun is needed.
- **To recompute:** open it on Google Colab (a T4 GPU helps), with `HI-Small_Trans.csv` in Google Drive (`/MyDrive/RT-AML`) or one folder up. Outputs go to `results/` next to the notebook.
