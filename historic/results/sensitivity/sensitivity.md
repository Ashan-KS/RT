# Sensitivity analysis: settings the paper does not state

Mean ± std over 5 seeds, illicit-class F1 on test steps 35–49. Δ = ours − paper. The first variant of each model is the main reproduction setting.

## MLP (batch size)

| Model | Features | Variant | Paper F1 | Our F1 | Δ | Our P | Our R |
|---|---|---|---|---|---|---|---|
| MLP | AF | full batch (main) | 0.653 | 0.574 ± 0.005 | -0.079 | 0.520 | 0.641 |
| MLP | LF | full batch (main) | 0.649 | 0.602 ± 0.044 | -0.047 | 0.563 | 0.653 |
| MLP | AF | batch 1024 | 0.653 | 0.616 ± 0.028 | -0.037 | 0.655 | 0.583 |
| MLP | LF | batch 1024 | 0.649 | 0.646 ± 0.022 | -0.003 | 0.687 | 0.615 |
| MLP | AF | batch 128 | 0.653 | 0.539 ± 0.065 | -0.114 | 0.530 | 0.573 |
| MLP | LF | batch 128 | 0.649 | 0.628 ± 0.037 | -0.021 | 0.672 | 0.598 |

## GCN / Skip-GCN

| Model | Features | Variant | Paper F1 | Our F1 | Δ | Our P | Our R |
|---|---|---|---|---|---|---|---|
| GCN | graph | undirected (main) | 0.628 | 0.549 ± 0.028 | -0.079 | 0.675 | 0.465 |
| Skip-GCN | graph | undirected (main) | 0.705 | 0.569 ± 0.031 | -0.136 | 0.676 | 0.491 |
| GCN | graph | directed | 0.628 | 0.404 ± 0.040 | -0.224 | 0.433 | 0.393 |
| Skip-GCN | graph | directed | 0.705 | 0.482 ± 0.026 | -0.223 | 0.507 | 0.463 |
| GCN | graph | kipf-reg | 0.628 | 0.601 ± 0.036 | -0.027 | 0.750 | 0.505 |
| Skip-GCN | graph | kipf-reg | 0.705 | 0.635 ± 0.027 | -0.070 | 0.733 | 0.564 |
| GCN | graph | val-select | 0.628 | 0.490 ± 0.032 | -0.138 | 0.445 | 0.549 |
| Skip-GCN | graph | val-select | 0.705 | 0.553 ± 0.035 | -0.152 | 0.526 | 0.593 |
| GCN | graph | directed+val-select | 0.628 | 0.353 ± 0.036 | -0.275 | 0.258 | 0.567 |
| Skip-GCN | graph | directed+val-select | 0.705 | 0.407 ± 0.024 | -0.298 | 0.307 | 0.626 |

## Diagnostic: test F1 during training (main setting, mean of 5 seeds)

Not a result: shown only to see whether 1000 epochs over- or under-trains.

| Epoch | GCN | Skip-GCN |
|---|---|---|
| 50 | 0.329 | 0.364 |
| 100 | 0.383 | 0.431 |
| 200 | 0.444 | 0.492 |
| 300 | 0.471 | 0.524 |
| 500 | 0.506 | 0.554 |
| 700 | 0.540 | 0.568 |
| 1000 | 0.549 | 0.569 |
