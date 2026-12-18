# The historic approaches, in one notebook

`historic.ipynb` reproduces three early AML papers (Lorenz 2020, Weber 2019, Dumitrescu 2022) on their own data.

---

## What it shows

| Paper | Data | Code that runs | Verdict |
|---|---|---|---|
| Lorenz 2020 | Elliptic | the authors' (Feedzai) | **Reproduced** |
| Weber 2019 | Elliptic | ours, plus IBM's EvolveGCN | **Mostly reproduced** |
| Dumitrescu 2022 | Libra bank graph | the authors' | **Reproduced** |

- **Per paper:** methodology, experiments, then each step with the paper's number next to ours.
- **Our code** is inside the notebook.

---

## Running it

1. **Install** Python 3.13, then in this folder:

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r ../official_runs/setup/requirements-main.txt
.venv/bin/python -m ipykernel install --user --name weber2019 --display-name "Python (weber2019)"
```

2. **Open** `historic.ipynb` with the `weber2019` kernel.
3. **Run All.**

- **First run:** needs internet, because it downloads Elliptic (about 800 MB) into `data/`.
- **One kernel name, two environments:** `historic/` and `historic_benchmark/` each build their own `.venv` with different packages, but both register the kernel `weber2019`, so the second install replaces the first. Before opening a notebook, rerun its folder's `ipykernel install` line so the kernel points to the matching `.venv`.
- **After that:** results are read from `results/`, so **nothing is re-trained**.

---

## Saved results first

- **Found:** a step reads its saved files and shows them.
- **Missing:** the step computes them, using the official code's scripts where needed.
- **Recompute one step:** delete its files in `results/`, after copying them somewhere safe.
- **Recompute all:** set `RERUN = True` (section 0.1). This overwrites every saved result.

| Recompute | Time |
|---|---|
| Lorenz | about 30 min |
| Dumitrescu | about 1.5 h |
| EvolveGCN | about 7.5 h |
| Weber sensitivity tests | about 3 h |
| The rest of Weber | under 1 h |

- **Official runs need:** macOS, `zsh`, `git`, `conda` or `mamba`, `uv`, `curl` and `unzip`.

---

## What is in the folder

| File / folder | What it is |
|---|---|
| `historic.ipynb` | the notebook |
| `results/` | the saved output of every step |
| `../official_runs/` | scripts that set up and run the official third-party code |
| `../official_runs/setup/` | the requirements of all four environments |
| `../external/` | the unmodified third-party source, shared with the benchmark; see its `README.md` |
| `data/` | created on first run |
