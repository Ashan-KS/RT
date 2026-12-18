#!/bin/zsh
# Unsupervised anomaly detection: run Feedzai's official code for Lorenz et al. (2020), unmodified.
# Run from anywhere: ../official_runs/lorenz/run_lorenz.sh   (about 30 minutes on CPU)
# Prerequisite: ../official_runs/setup/setup_lorenz.sh
#
# - Code: https://github.com/feedzai/research-aml-elliptic, commit 834b9ad (29 May 2020), Apache-2.0,
#   cloned into ../external/reaml. The folder must be named "reaml": the code refuses to run otherwise.
# - Data: our Elliptic CSVs, symlinked into ../external/reaml/data/elliptic/dataset/.
# - Environment: ../external/.venv-lorenz (built by ../official_runs/setup/setup_lorenz.sh from ../official_runs/setup/environment-lorenz.yml).
# - The anomaly benchmark (paper Table 1) is one unseeded run in the original, so we repeat it 5 times
#   to see the spread. The supervised baseline (Section 4.1) already averages 5 runs internally.
# - The supervised script draws its figure with LaTeX (needs dvipng), so it is run through
#   run_without_usetex.py, which only switches LaTeX text rendering off. No numbers change.
# Outputs are copied to results/lorenz/official/. Progress: results/logs/lorenz_run_log.txt
set -e
HERE=${0:A:h}
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
REPO=$ROOT/../external/reaml
PY=$ROOT/../external/.venv-lorenz/bin/python
OUT=$ROOT/results/lorenz/official
mkdir -p $OUT $REPO/output $ROOT/results/logs
LOG=$ROOT/results/logs/lorenz_run_log.txt
stamp() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" | tee -a $LOG; }

cd $REPO   # the code requires the working directory to be named "reaml"
stamp "start (Feedzai commit 834b9ad)"

for run in 1 2 3 4 5; do
  stamp "anomaly benchmark run $run"
  caffeinate -is $PY src/experiments/anomaly_detection_benchmark.py >> $LOG 2>&1
  cp output/table_2_illicit_f1_per_contamination_level.csv $OUT/table1_run$run.csv
done

stamp "supervised baseline (5 runs inside)"
caffeinate -is $PY $HERE/run_without_usetex.py src/experiments/supervised_baseline.py >> $LOG 2>&1
cp output/supervised_avg_f1_per_model_over_5_runs.csv $OUT/supervised_avg_f1.csv
cp output/figure_2_supervised_illicit_f1_per_timestep.png $OUT/figure2_supervised_per_step.png
stamp "ALL DONE"
