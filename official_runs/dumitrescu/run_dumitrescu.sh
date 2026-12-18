#!/bin/zsh
# The authors' code for Dumitrescu, Baltoiu & Budulan (2022) on their real Libra bank graph.
# Run from anywhere: ../official_runs/dumitrescu/run_dumitrescu.sh   (about 1.5 hours on CPU)
# Prerequisite: ../official_runs/setup/setup_dumitrescu.sh
#
# - Code: http://graphomaly.upb.ro/Software/AD_reduced_egonet.zip (main.py, graph_to_features.py), unmodified,
#   in ../external/dumitrescu/. Data: data/libra/Libra_bank_3months_graph.csv (the paper's dataset).
# - main.py runs one feature set at a time; run_dumitrescu_official.py picks the scenario (egonet, egored,
#   egonet+RW) and sets 10 Isolation Forest runs, as the paper states for Libra. Nothing else changes.
# - The egonet/egored features (~35 min) and random-walk features (~30 min) are cached as CSVs by main.py
#   on the first scenario and reused by the others.
# Logs: results/dumitrescu/<scenario>.log; the notebook builds the comparison with the paper
set -e
HERE=${0:A:h}
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
PY=$ROOT/../external/.venv-dumitrescu/bin/python
OUT=$ROOT/results/dumitrescu
mkdir -p $OUT
cd $ROOT/data/libra        # main.py reads and writes its CSVs in the working directory
for sc in egonet egored egonet+RW; do
  echo "$(date '+%F %T') start $sc"
  caffeinate -is $PY -u $HERE/run_dumitrescu_official.py $ROOT/../external/dumitrescu/main.py $sc > $OUT/$sc.log 2>&1
done
cp Libra_bank_3months_graph_ego_features.csv Libra_bank_3months_graph_rwalk_features_L5_R100.csv $OUT/ 2>/dev/null || true
echo "$(date '+%F %T') ALL DONE"
