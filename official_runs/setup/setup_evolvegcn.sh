#!/bin/zsh
# Optional: environment for IBM's official EvolveGCN code (Weber et al. 2019, Table 2).
# Needs: git, uv, and the Elliptic CSVs (the notebook's data loader downloads them).
# - Uses the copy in ../external/EvolveGCN (an unmodified mirror of IBM/EvolveGCN at commit 13f644a, since the original
#   repo now returns 404), or clones the mirror if missing.
# - Builds ../external/.venv-evolvegcn: Python 3.10 + PyTorch 1.13.1 (the code uses APIs removed later).
#   PyYAML 5.4.1 only builds with cython<3, hence the build constraint.
# - Copies our config (IBM's Elliptic config with only CPU / split / workers / dump changes).
# IBM's preprocessed Elliptic tarball (their link is dead) is rebuilt from the raw CSVs by the notebook
# (weber/prep_evolvegcn.py), after this script has run.
set -e
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
cd $ROOT
mkdir -p ../external
if [ ! -d ../external/EvolveGCN ]; then
  git clone https://github.com/MortadhaMannai/EvolveGCN-Evolving-Graph-Convolutional-Networks-for-Dynamic-Graphs-.git ../external/EvolveGCN
fi
# The copy shipped in ../external/ is already that commit (no .git); a fresh clone is pinned to it
[ ! -d ../external/EvolveGCN/.git ] || git -C ../external/EvolveGCN checkout -q 13f644a8a88875bb4bf1f401faea44334a92750e
rm -rf ../external/EvolveGCN/__pycache__   # the mirror ships compiled files from another Python
[ -d ../external/.venv-evolvegcn ] || uv venv --python 3.10 ../external/.venv-evolvegcn
uv pip install --python ../external/.venv-evolvegcn/bin/python \
  --build-constraint ../official_runs/setup/evolvegcn/build-constraints.txt -r ../official_runs/setup/requirements-evolvegcn.txt
cp ../official_runs/setup/evolvegcn/parameters_elliptic_egcn_o_weber.yaml ../external/EvolveGCN/experiments/
echo "EvolveGCN code and environment ready."
