| Approach             | Model                | Features   |   Seeds |   Paper P |   Our P |   Paper R |   Our R |   Paper F1 |   Our F1 |   F1 std |   Δ F1 |   Paper micro-F1 |   Our micro-F1 |
|:---------------------|:---------------------|:-----------|--------:|----------:|--------:|----------:|--------:|-----------:|---------:|---------:|-------:|-----------------:|---------------:|
| local features       | Logistic Regression  | LF         |       1 |     0.348 |   0.236 |     0.668 |   0.771 |      0.457 |    0.361 |    0     | -0.096 |            0.92  |          0.823 |
| local features       | Random Forest        | LF         |       5 |     0.803 |   0.875 |     0.611 |   0.707 |      0.694 |    0.782 |    0.008 |  0.088 |            0.966 |          0.974 |
| local features       | MLP                  | LF         |       5 |     0.637 |   0.563 |     0.662 |   0.653 |      0.649 |    0.602 |    0.044 | -0.047 |            0.958 |          0.943 |
| neighbour features   | Logistic Regression  | AF         |       1 |     0.404 |   0.329 |     0.593 |   0.708 |      0.481 |    0.449 |    0     | -0.032 |            0.931 |          0.887 |
| neighbour features   | Random Forest        | AF         |       5 |     0.956 |   0.933 |     0.67  |   0.721 |      0.788 |    0.813 |    0.004 |  0.025 |            0.977 |          0.979 |
| neighbour features   | MLP                  | AF         |       5 |     0.694 |   0.52  |     0.617 |   0.641 |      0.653 |    0.574 |    0.005 | -0.079 |            0.962 |          0.938 |
| neighbour features   | Logistic Regression  | AF+NE      |       5 |     0.537 |   0.686 |     0.528 |   0.463 |      0.533 |    0.552 |    0.023 |  0.019 |            0.945 |          0.951 |
| neighbour features   | Random Forest        | AF+NE      |       5 |     0.971 |   0.943 |     0.675 |   0.71  |      0.796 |    0.81  |    0.006 |  0.014 |            0.978 |          0.978 |
| neighbour features   | MLP                  | AF+NE      |       5 |     0.78  |   0.648 |     0.617 |   0.508 |      0.689 |    0.569 |    0.013 | -0.12  |            0.967 |          0.95  |
| neighbour features   | Logistic Regression  | LF+NE      |       5 |     0.518 |   0.703 |     0.571 |   0.445 |      0.543 |    0.545 |    0.027 |  0.002 |            0.945 |          0.952 |
| neighbour features   | Random Forest        | LF+NE      |       5 |     0.878 |   0.933 |     0.668 |   0.7   |      0.759 |    0.799 |    0.003 |  0.04  |            0.973 |          0.977 |
| neighbour features   | MLP                  | LF+NE      |       5 |     0.682 |   0.635 |     0.578 |   0.478 |      0.626 |    0.544 |    0.027 | -0.081 |            0.986 |          0.948 |
| graph neural network | GCN                  | graph      |       5 |     0.812 |   0.675 |     0.512 |   0.465 |      0.628 |    0.549 |    0.028 | -0.079 |            0.961 |          0.95  |
| graph neural network | Skip-GCN             | graph      |       5 |     0.812 |   0.676 |     0.623 |   0.491 |      0.705 |    0.569 |    0.031 | -0.136 |            0.966 |          0.952 |
| graph neural network | EvolveGCN (IBM code) | graph      |       1 |     0.85  |   0.371 |     0.624 |   0.608 |      0.72  |    0.461 |    0     | -0.259 |            0.968 |          0.908 |
