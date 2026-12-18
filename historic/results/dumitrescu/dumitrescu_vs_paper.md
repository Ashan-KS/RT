# Dumitrescu et al. (2022) on the Libra bank graph: authors' code vs the paper

Authors' code (main.py, graph_to_features.py), unmodified, run by `run_dumitrescu.sh`. Ours = mean TPR over 10 Isolation Forest runs per scenario, as in the paper (our launcher sets 10) (IF is unseeded in the original, so re-runs differ slightly).

## Data checks (Section III-A)

| Quantity | Paper | Ours | |
|---|---|---|---|
| nodes | 385,100 | 385,100 | match |
| edges | 597,165 | 597,165 | match |
| transactions with alerts | 517 | 517 | match |
| transactions with reports | 11 | 11 | match |
| W alerts | 1,034 | 1,034 | match |
| W reports | 22 | 22 | match |

Other properties of the CSV: transactions (sum of nr_transactions) = 1,819,529, self-loops = 0, average in/out degree = 1.55

## Table 2, alerts: TPR in the first x % of nodes ranked by IF (paper / ours)

| Features | AUC_1% | TPR 0.1% | TPR 0.2% | TPR 0.5% | TPR 1% |
|---|---|---|---|---|---|
| egonet | 0.5990 / **0.6027** | 0.2873 / **0.3011** | 0.4365 / **0.4452** | 0.6607 / **0.6597** | 0.8149 / **0.8148** |
| egored | 0.6042 / **0.6025** | 0.4045 / **0.4030** | 0.5143 / **0.5103** | 0.6596 / **0.6551** | 0.7446 / **0.7419** |
| egonet+RW | 0.5991 / **0.6007** | 0.3322 / **0.3356** | 0.4652 / **0.4672** | 0.6605 / **0.6600** | 0.7855 / **0.7886** |

## Table 2, reports: TPR in the first x % of nodes ranked by IF (paper / ours)

| Features | AUC_1% | TPR 0.1% | TPR 0.2% | TPR 0.5% | TPR 1% |
|---|---|---|---|---|---|
| egonet | 0.5747 / **0.5686** | 0.1455 / **0.1636** | 0.3364 / **0.3091** | 0.6727 / **0.6500** | 0.8500 / **0.8545** |
| egored | 0.6032 / **0.6038** | 0.3545 / **0.3227** | 0.4364 / **0.4455** | 0.6955 / **0.6818** | 0.7727 / **0.7818** |
| egonet+RW | 0.5945 / **0.5820** | 0.2818 / **0.3000** | 0.3636 / **0.3636** | 0.6818 / **0.6545** | 0.8364 / **0.8318** |

## Table 3: TPR AUC over all nodes (paper / ours)

| Features | Alerts | Reports |
|---|---|---|
| egonet | 0.9943 / **0.9943** | 0.9951 / **0.9951** |
| egored | 0.9840 / **0.9844** | 0.9906 / **0.9906** |
| egonet+RW | 0.9939 / **0.9938** | 0.9948 / **0.9947** |

## The paper's claims (Section VI-A)

| Claim | Ours | Verdict |
|---|---|---|
| egonet+egored is best at the first marks (TPR 0.1%) | best: alerts egored, reports egored | Reproduced |
| egonet+egored is best at the first marks (TPR 0.2%) | best: alerts egored, reports egored | Reproduced |
| egonet alone is best in the long run (TPR 1%) | best: alerts egonet, reports egonet | Reproduced |
| adding RW to egonet helps at 0.1% | alerts 0.301 -> 0.336, reports 0.164 -> 0.300 | Reproduced |
