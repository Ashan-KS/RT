"""Run the authors' main.py for Dumitrescu et al. (2022), unchanged, for one feature-set scenario.

main.py hard-codes two settings at the top, and this launcher replaces them in memory only:
  scenario  = "egonet" | "egored" | "egonet+RW"   (the three feature sets of the paper, Section V)
  nr_tests  = 10   (the paper: "For our methods, the results are averaged over 10 IF runs" (Sec. VI-A);
                    main.py ships with 5)
Every other line runs as published (Libra data, random walks of length 5 with equal probabilities,
100 walks per node, PyOD IForest with 200 trees). The file on disk is not modified; the launcher
asserts that each replaced line occurs exactly once.
Figures go to the Agg backend (no window). Usage, from the folder holding the Libra CSV:
    python run_dumitrescu_official.py <path to main.py> <scenario>
"""
import os
import sys

os.environ.setdefault("MPLBACKEND", "Agg")
main_py, scenario = sys.argv[1], sys.argv[2]
assert scenario in ("egonet", "egored", "egonet+RW"), scenario
src = open(main_py).read()

# Swap the two hard-coded settings in memory (each must occur exactly once)
for old, new in [('scenario = "egored"', f'scenario = "{scenario}"'),
                 ("nr_tests = 5", "nr_tests = 10")]:
    assert src.count(old) == 1, old
    src = src.replace(old, new)

# Run the patched script as if it were main.py
sys.path.insert(0, os.path.dirname(os.path.abspath(main_py)))   # for "import graph_to_features"
print(f"=== scenario {scenario}, 10 IF runs ===", flush=True)
exec(compile(src, main_py, "exec"), {"__name__": "__main__"})
