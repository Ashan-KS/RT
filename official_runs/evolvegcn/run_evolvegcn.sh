#!/bin/zsh
# Run IBM's official EvolveGCN code (EvolveGCN-O) on Elliptic, as in Weber et al. 2019 Table 2.
#
# Run from anywhere: ../official_runs/evolvegcn/run_evolvegcn.sh
# Prerequisite: ../official_runs/setup/setup_evolvegcn.sh (clones the code, builds its Python 3.10 env and its data).
# - Code: unmodified mirror of IBM/EvolveGCN (the original repo now returns 404), commit 13f644a,
#   in ../external/EvolveGCN.
# - Config: experiments/parameters_elliptic_egcn_o_weber.yaml (written by the setup script) = IBM's
#   parameters_elliptic_egcn_o.yaml with only: CPU, split proportions (test = steps 35-49),
#   num_workers 0, no embedding dumps.
# - Takes about 7.5 hours on a laptop CPU; caffeinate keeps the Mac awake (on power) until it finishes.
# Output: results/weber/evolvegcn/stdout.txt and a copy of IBM's log next to it.
set -e
set -o pipefail
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
OUT=$ROOT/results/weber/evolvegcn
mkdir -p $OUT
cd "$ROOT/../external/EvolveGCN"
mkdir -p log
caffeinate -is ../.venv-evolvegcn/bin/python run_exp.py \
  --config_file experiments/parameters_elliptic_egcn_o_weber.yaml 2>&1 | tee $OUT/stdout.txt
LOG=$(ls -t log/*.log | head -1)
cp "$LOG" $OUT/
echo "log written to: $LOG" | tee -a $OUT/stdout.txt
