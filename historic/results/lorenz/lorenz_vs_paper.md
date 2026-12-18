# Lorenz et al. (2020) vs our runs

Illicit F1 on test steps 35–49. The alert rate ("contamination") flags that fraction of test transactions with the highest anomaly score. Official Feedzai code, unmodified.

## Table 1: anomaly detectors (5 runs of the official script; mean, range in brackets)

| Model         |   0.05 paper | 0.05 ours        |   0.1 paper | 0.1 ours         |   0.15 paper | 0.15 ours        |   0.2 paper | 0.2 ours         |   max |Δ| |
|:--------------|-------------:|:-----------------|------------:|:-----------------|-------------:|:-----------------|------------:|:-----------------|----------:|
| Random Forest |         0.82 | 0.82 (0.81–0.82) |        0.58 | 0.58 (0.57–0.59) |         0.46 | 0.46 (0.45–0.47) |        0.39 | 0.39 (0.38–0.39) |      0    |
| LOF           |         0.11 | 0.11             |        0.15 | 0.15             |         0.19 | 0.19             |        0.18 | 0.18             |      0    |
| ABOD          |         0.07 | 0.07             |        0.07 | 0.07             |         0.07 | 0.07             |        0.07 | 0.07             |      0    |
| KNN           |         0.03 | 0.03             |        0.04 | 0.04             |         0.05 | 0.05             |        0.06 | 0.06             |      0    |
| OCSVM         |         0.01 | 0.01             |        0.03 | 0.03             |         0.03 | 0.03             |        0.04 | 0.04             |      0    |
| CBLOF         |         0.01 | 0.01             |        0.02 | 0.01 (0.01–0.02) |         0.03 | 0.03             |        0.04 | 0.04             |      0.01 |
| PCA           |         0.01 | 0.01             |        0.01 | 0.01             |         0.02 | 0.02             |        0.02 | 0.02             |      0    |
| IF            |         0    | 0.00             |        0    | 0.00             |         0    | 0.00 (0.00–0.01) |        0.01 | 0.01 (0.00–0.01) |      0    |

## Section 4.1: supervised baselines (mean of 5 runs, official script)

| Model               |   Paper F1 |   Our F1 |      Δ |
|:--------------------|-----------:|---------:|-------:|
| Random Forest       |       0.83 |    0.824 | -0.006 |
| XGBoost             |       0.76 |    0.803 |  0.043 |
| Logistic Regression |       0.45 |    0.447 | -0.003 |

## Independent check: our loader + current PyOD, alert rate 5%

LOF is deterministic (1 run); IF and RF are averaged over 5 seeds.

| model         |   precision |   recall |    f1 |
|:--------------|------------:|---------:|------:|
| LOF           |       0.131 |    0.101 | 0.114 |
| IF            |       0     |    0     | 0     |
| Random Forest |       0.939 |    0.725 | 0.818 |
