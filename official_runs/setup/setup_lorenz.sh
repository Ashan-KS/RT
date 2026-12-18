#!/bin/zsh
# Optional: environment for Feedzai's official code of Lorenz et al. (2020).
# Needs: git, conda/mamba, and the Elliptic CSVs (the notebook's data loader downloads them).
# - Uses the copy in ../external/reaml (feedzai/research-aml-elliptic at commit 834b9ad), or clones it if missing. The folder must be
#   named "reaml": the code checks its working directory name and refuses to run otherwise.
# - Links our Elliptic CSVs to where the code expects them, and creates its output folder.
# - Builds ../external/.venv-lorenz from ../official_runs/setup/environment-lorenz.yml.
# The official plotting code asks for LaTeX; run_lorenz.sh switches that off, so no TeX install is needed.
set -e
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
cd $ROOT
mkdir -p ../external
if [ ! -d ../external/reaml ]; then
  git clone https://github.com/feedzai/research-aml-elliptic.git ../external/reaml
fi
# The copy shipped in ../external/ is already that commit (no .git); a fresh clone is pinned to it
[ ! -d ../external/reaml/.git ] || git -C ../external/reaml checkout -q 834b9ad2337a128e17c805bb80316e5abb4889a6
mkdir -p ../external/reaml/data/elliptic/dataset ../external/reaml/output
for f in classes edgelist features; do
  ln -sf $ROOT/data/elliptic/raw/elliptic_txs_$f.csv ../external/reaml/data/elliptic/dataset/
done
CONDA=$(command -v mamba || command -v conda)
[ -d ../external/.venv-lorenz ] || $CONDA env create -y -p ../external/.venv-lorenz -f ../official_runs/setup/environment-lorenz.yml
echo "Lorenz code ready. Run ../official_runs/lorenz/run_lorenz.sh (about 30 minutes on CPU)."
