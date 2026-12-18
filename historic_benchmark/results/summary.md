# Historic benchmark on IBM AML (HI-Small): results

Split: train days 0–5, validation days 6–7, test days 8–17 (3,248,921 / 965,524 / 863,900 transactions;
test illicit rate 0.19%, so a random ranking has PR-AUC ≈ 0.002). Illicit-class metrics on the test days.
Mean ± std over seeds (n = runs). 'paper settings' = the papers' own settings.
LF = local features, AF = local + account-history features, +NE = plus the 100-d GCN embedding.
'Current' rows: the current methods, run on the same data and split (results/current/runs.csv; their code is in ../current/).

| Approach                  | Paper                      | Model                            | Setting                                   |   n | P             | R             | F1            | PR-AUC        | F1 @val-thr   | R @0.5%       |   Elliptic F1 |
|:--------------------------|:---------------------------|:---------------------------------|:------------------------------------------|----:|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|--------------:|
| Own details               | Weber 2019                 | Logistic Regression              | paper settings, LF                        |   1 | 0.000         | 0.000         | 0.000         | 0.035         | 0.104         | 0.111         |               |
| Own details               | Weber 2019                 | Random Forest                    | paper settings, LF                        |   5 | 0.200 ± 0.003 | 0.044 ± 0.000 | 0.072 ± 0.000 | 0.023 ± 0.001 | 0.081 ± 0.003 | 0.135 ± 0.001 |         0.782 |
| Own details               | Weber 2019                 | MLP                              | paper settings, LF                        |   5 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.005 ± 0.002 | 0.021 ± 0.008 | 0.000 ± 0.000 |               |
| Own details               | Lorenz 2020                | XGBoost                          | paper settings, LF                        |   5 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.118 ± 0.000 | 0.206 ± 0.000 | 0.371 ± 0.000 |               |
| Bank history              | Jullum 2020                | XGBoost, 10-fold CV bagged       | paper method, groups 2+3                  |   5 | 0.165 ± 0.001 | 0.744 ± 0.001 | 0.270 ± 0.002 | 0.619 ± 0.003 | 0.630 ± 0.006 | 0.691 ± 0.002 |               |
| Account history           | Weber 2019                 | Logistic Regression              | paper settings, AF                        |   1 | 0.000         | 0.000         | 0.000         | 0.054         | 0.121         | 0.212         |               |
| Account history           | Weber 2019                 | Random Forest                    | paper settings, AF                        |   5 | 0.909 ± 0.008 | 0.056 ± 0.004 | 0.106 ± 0.007 | 0.268 ± 0.004 | 0.337 ± 0.004 | 0.475 ± 0.012 |         0.813 |
| Account history           | Weber 2019                 | MLP                              | paper settings, AF                        |   5 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.006 ± 0.002 | 0.028 ± 0.007 | 0.054 ± 0.018 |               |
| Account history           | Lorenz 2020                | XGBoost                          | paper settings, AF                        |   5 | 0.427 ± 0.000 | 0.163 ± 0.000 | 0.236 ± 0.000 | 0.172 ± 0.000 | 0.288 ± 0.000 | 0.441 ± 0.000 |               |
| History + embedding       | Weber 2019                 | Logistic Regression              | paper settings, LF+NE                     |   1 | 0.500         | 0.001         | 0.001         | 0.135         | 0.230         | 0.398         |               |
| History + embedding       | Weber 2019                 | Random Forest                    | paper settings, LF+NE                     |   3 | 0.940 ± 0.024 | 0.025 ± 0.008 | 0.049 ± 0.016 | 0.240 ± 0.004 | 0.318 ± 0.004 | 0.474 ± 0.007 |               |
| History + embedding       | Weber 2019                 | MLP                              | paper settings, LF+NE                     |   3 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.015 ± 0.003 | 0.043 ± 0.011 | 0.084 ± 0.015 |               |
| History + embedding       | Weber 2019                 | Logistic Regression              | paper settings, AF+NE                     |   1 | 0.769         | 0.006         | 0.012         | 0.152         | 0.216         | 0.372         |               |
| History + embedding       | Weber 2019                 | Random Forest                    | paper settings, AF+NE                     |   3 | 0.959 ± 0.029 | 0.035 ± 0.005 | 0.067 ± 0.009 | 0.291 ± 0.008 | 0.351 ± 0.008 | 0.503 ± 0.004 |               |
| History + embedding       | Weber 2019                 | MLP                              | paper settings, AF+NE                     |   3 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.021 ± 0.004 | 0.061 ± 0.014 | 0.108 ± 0.020 |               |
| Graph features, no labels | Dumitrescu 2022            | Isolation Forest (unsupervised)  | paper method, egonet, top 0.2% flagged    |  10 | 0.006 ± 0.000 | 0.006 ± 0.000 | 0.006 ± 0.000 | 0.003 ± 0.000 | –             | 0.016 ± 0.003 |               |
| Graph features, no labels | Dumitrescu 2022            | Isolation Forest (unsupervised)  | paper method, egored, top 0.2% flagged    |  10 | 0.005 ± 0.002 | 0.006 ± 0.002 | 0.006 ± 0.002 | 0.003 ± 0.000 | –             | 0.017 ± 0.004 |               |
| Graph features, no labels | Dumitrescu 2022            | Isolation Forest (unsupervised)  | paper method, egonet+RW, top 0.2% flagged |  10 | 0.009 ± 0.004 | 0.010 ± 0.004 | 0.010 ± 0.004 | 0.003 ± 0.000 | –             | 0.019 ± 0.001 |               |
| Sequences, no labels      | Liu 2008                   | Sequence matching (unsupervised) | paper method, top 0.2% flagged            |   5 | 0.159 ± 0.002 | 0.171 ± 0.002 | 0.165 ± 0.002 | 0.069 ± 0.001 | 0.114 ± 0.003 | 0.231 ± 0.001 |               |
| Sequences, no labels      | Liu 2008                   | Sequence matching (unsupervised) | paper method, past only, top 0.2% flagged |   5 | 0.047 ± 0.000 | 0.050 ± 0.000 | 0.048 ± 0.000 | 0.016 ± 0.000 | 0.046 ± 0.000 | 0.107 ± 0.003 |               |
| Graph network             | Weber 2019                 | GCN                              | paper settings (0.3/0.7)                  |   3 | 0.333 ± 0.471 | 0.001 ± 0.001 | 0.001 ± 0.002 | 0.234 ± 0.004 | 0.326 ± 0.011 | 0.497 ± 0.009 |         0.549 |
| Graph network             | Weber 2019                 | Skip-GCN                         | paper settings (0.3/0.7)                  |   3 | 0.728 ± 0.095 | 0.041 ± 0.003 | 0.077 ± 0.006 | 0.254 ± 0.007 | 0.327 ± 0.005 | 0.497 ± 0.007 |         0.569 |
| Graph network             | Weber 2019                 | EvolveGCN                        | paper settings (0.3/0.7)                  |   3 | 0.059 ± 0.037 | 0.085 ± 0.044 | 0.056 ± 0.034 | 0.026 ± 0.016 | 0.066 ± 0.035 | 0.126 ± 0.078 |         0.461 |
| Current                   | Egressy 2024               | Multi-GIN + EU                   | IBM/Multi-GNN settings, 60 epochs         |   5 | 0.596 ± 0.144 | 0.615 ± 0.026 | 0.596 ± 0.082 | 0.615 ± 0.035 | 0.629 ± 0.048 | 0.684 ± 0.032 |               |
| Current                   | Altman 2023 / Blanusa 2024 | LightGBM + GFP                   | tuned on validation PR-AUC                |   5 | –             | –             | 0.517 ± 0.015 | 0.651 ± 0.006 | 0.620 ± 0.027 | 0.729 ± 0.007 |               |
| Current                   | Altman 2023 / Blanusa 2024 | XGBoost + GFP                    | tuned on validation PR-AUC                |   5 | –             | –             | 0.529 ± 0.017 | 0.672 ± 0.008 | 0.653 ± 0.018 | 0.748 ± 0.005 |               |

Notes:

- XGBoost uses default parameters (no row or column subsampling), so it is deterministic: its seeds give identical results and std 0.000 shows no stability, only one distinct run.
- Logistic Regression is run with one seed (deterministic solver, and 80-90 min per run with +NE).
- GCN / Skip-GCN are trained for Weber's 1000 epochs; the embeddings behind the +NE rows come from 300 epochs (run time).
- Every setting, the paper's against the benchmark's, with the reason for each change: historic_benchmark.ipynb, section 8.5.
- 'Current' rows: Multi-GIN + EU is read from a re-scoring of its 5 saved checkpoints (every column from that one run; ~840 test rows, all licit, get no score there and count as 0). GFP + LightGBM / XGBoost give both F1s.

## Current implementation against its papers (Egressy et al. 2024, Table 2: Small HI, illicit F1 %)

| Model | Paper F1 | Ours: F1 at 0.5 | Ours: F1 at the validation threshold | Ours: PR-AUC |
|---|---|---|---|---|
| Multi-GIN + EU | 64.79 ± 1.22 | 59.62 ± 8.16 | 62.86 ± 4.78 | 61.55 ± 3.55 |
| LightGBM + GFP | 62.86 ± 0.25 | 51.74 ± 1.54 | 61.98 ± 2.66 | 65.14 ± 0.61 |
| XGBoost + GFP | 63.23 ± 0.17 | 52.88 ± 1.68 | 65.27 ± 1.79 | 67.24 ± 0.80 |

The papers' F1 for Multi-GIN uses the argmax (0.5), like our F1 column. Multi-GIN + EU: 5 seeds (one seed at 44.68 pulls the mean down; the other four are between 59.12 and 69.26). Std here is over seeds with ddof = 0, like every row of this report; the current methods' own notebooks print the sample std.

## Jullum 2020: the paper's metrics on the test days (mean of the seeds)

| AUC [90% DeLong CI] | Brier | PPP(TPR=0.8) | PPP(TPR=0.95) | 10-fold CV AUC (train) |
|---|---|---|---|---|
| 0.9870 [0.9857, 0.9884] | 0.0064 | 0.0137 | 0.0890 | 0.9801 |

Paper (DNB, its own sampled test set): AUC 0.907 [0.893, 0.921], Brier 0.025, PPP(0.8) 0.203, PPP(0.95) 0.315. Not comparable in level: different data, and the full test period here is 0.19% laundering against 3% in the paper's test set. The model is trained at the paper's 4.2% share (Table I), so its probabilities are too high for the test period, which raises the Brier score.

## Dumitrescu 2022: the paper's metric on accounts (mean of 10 Isolation Forest seeds)

Accounts with a test-day transaction ranked by anomaly score; TPR = share of the test-day laundering transactions (each counted at both of its accounts) found in the first x% of accounts.

| features   |   TPR 0.1% |   TPR 0.2% |   TPR 0.5% |   TPR 1% |   TPR AUC 1% |   TPR AUC all |
|:-----------|-----------:|-----------:|-----------:|---------:|-------------:|--------------:|
| egonet     |     0.0232 |     0.0386 |     0.0574 |   0.0863 |       0.0552 |        0.7448 |
| egored     |     0.0055 |     0.0293 |     0.0526 |   0.0649 |       0.0451 |        0.6448 |
| egonet+RW  |     0.009  |     0.0126 |     0.0637 |   0.0935 |       0.053  |        0.7417 |

Transactions (score = higher of its two accounts' scores), illicit F1 when the top x% is flagged:

| features   |   F1 @0.1% |   F1 @0.2% |   F1 @0.5% |   F1 @1.0% |   F1 @5.0% |
|:-----------|-----------:|-----------:|-----------:|-----------:|-----------:|
| egonet     |      0.001 |      0.006 |      0.007 |      0.005 |      0.004 |
| egored     |      0.002 |      0.006 |      0.009 |      0.005 |      0.004 |
| egonet+RW  |      0.001 |      0.01  |      0.01  |      0.008 |      0.004 |

Paper (Libra bank, alerts): TPR 0.1% = 0.29 / 0.40 / 0.33 and TPR 1% = 0.81 / 0.74 / 0.79 for egonet / egored / egonet+RW. Our run of the authors' code on Libra is in the historic notebook.

## Lorenz 2020: unsupervised detectors, illicit F1 when the top x% of test scores is flagged

Mean of 3 seeds. The two supervised rows are the references Lorenz used.

| model                |   F1 @0.1% |   F1 @0.2% |   F1 @0.5% |   F1 @1.0% |   F1 @5.0% |   PR-AUC |   R @0.5% |
|:---------------------|-----------:|-----------:|-----------:|-----------:|-----------:|---------:|----------:|
| ABOD                 |      0     |      0.004 |      0.009 |      0.01  |      0.01  |    0.003 |     0.017 |
| LOF                  |      0     |      0     |      0.003 |      0.005 |      0.007 |    0.002 |     0.005 |
| KNN                  |      0     |      0     |      0.004 |      0.007 |      0.01  |    0.003 |     0.008 |
| OCSVM                |      0     |      0.001 |      0.002 |      0.002 |      0.009 |    0.002 |     0.004 |
| CBLOF                |      0.002 |      0.003 |      0.003 |      0.003 |      0.005 |    0.002 |     0.005 |
| PCA                  |      0.002 |      0.002 |      0.002 |      0.003 |      0.008 |    0.002 |     0.005 |
| IF                   |      0.001 |      0.002 |      0.003 |      0.004 |      0.005 |    0.002 |     0.006 |
| RF (supervised)      |      0.325 |      0.33  |      0.265 |      0.167 |      0.031 |    0.277 |     0.498 |
| XGBoost (supervised) |      0.268 |      0.288 |      0.239 |      0.167 |      0.051 |    0.172 |     0.441 |

## Drift (Weber 2019): Random Forest static vs re-trained before every test day

Mean over seeds, per test day (n_illicit = illicit transactions that day).

|   day |   n_illicit |   f1 retrained |   f1 static |   pr_auc retrained |   pr_auc static |
|------:|------------:|---------------:|------------:|-------------------:|----------------:|
|     8 |         514 |          0.168 |       0.108 |              0.203 |           0.161 |
|     9 |         442 |          0.18  |       0.105 |              0.294 |           0.22  |
|    10 |         232 |          0.22  |       0.116 |              0.858 |           0.81  |
|    11 |         170 |          0.297 |       0.122 |              0.888 |           0.834 |
|    12 |         106 |          0.229 |       0.09  |              0.801 |           0.8   |
|    13 |          70 |          0.281 |       0.09  |              0.871 |           0.801 |
|    14 |          28 |          0.444 |       0.09  |              0.891 |           0.869 |
|    15 |          26 |          0.582 |       0.072 |              0.972 |           0.899 |
|    16 |          15 |          0.565 |       0.162 |              0.959 |           0.901 |
|    17 |           8 |          0.222 |       0.222 |              0.956 |           0.899 |

Mean over days 8-9 (the summary result):

| mode      |    f1 |   pr_auc |
|:----------|------:|---------:|
| retrained | 0.174 |    0.249 |
| static    | 0.107 |    0.191 |

Days 10-17 are shown above but left out of the summary: HI-Small nearly runs out after day 9, so each of those days holds only 11-396 transactions, about 60% of them illicit. PR-AUC there is near 1 (0.80-0.97 for the forest), and a plain mean over all test days would be inflated by them.
