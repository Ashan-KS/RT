#!/bin/zsh
# Optional: the authors' code and real bank data for Dumitrescu, Baltoiu & Budulan (2022) .
# Needs: curl, unzip, uv.
# - Downloads the authors' programs (http://graphomaly.upb.ro/Software/AD_reduced_egonet.zip:
#   main.py, graph_to_features.py) into ../external/dumitrescu/, unmodified.
# - Downloads the Libra Internet Bank graph (http://graphomaly.upb.ro/Date/Libra_bank_3months_graph.zip,
#   one CSV: id_source, id_destination, cum_amount, nr_transactions, nr_alerts, nr_reports) into data/libra/.
# - Checks both zips against the sha256 of the copies we used (downloaded 15 Dec 2026).
# - Builds ../external/.venv-dumitrescu (Python 3.10) from ../official_runs/setup/requirements-dumitrescu.txt.
set -e
ROOT=${0:A:h:h:h}/historic   # data/ and results/ live there
cd $ROOT
mkdir -p ../external/dumitrescu data/libra
fetch() {  # url, target zip, sha256
  [ -f $2 ] || curl -fL --retry 5 -o $2 $1
  echo "$3  $2" | shasum -a 256 -c -
}
fetch http://graphomaly.upb.ro/Software/AD_reduced_egonet.zip ../external/dumitrescu/AD_reduced_egonet.zip \
  e793270c5bc68fe19a3e310305a1b7df92a4ad3288f84b6e2627b23b39a1e639
fetch http://graphomaly.upb.ro/Date/Libra_bank_3months_graph.zip data/libra/Libra_bank_3months_graph.zip \
  89d2af0b1432d82b1768781a65ff8e4dfbdf9fa82272f7d52ad757655f3247a7
unzip -oq ../external/dumitrescu/AD_reduced_egonet.zip -d ../external/dumitrescu
unzip -oq data/libra/Libra_bank_3months_graph.zip -d data/libra
if [ ! -d ../external/.venv-dumitrescu ]; then
  uv venv -p 3.10 ../external/.venv-dumitrescu
  uv pip install -p ../external/.venv-dumitrescu/bin/python -r ../official_runs/setup/requirements-dumitrescu.txt
fi
echo "Dumitrescu code ready. Run ../official_runs/dumitrescu/run_dumitrescu.sh (about 1.5 hours on CPU)."
