"""Run one of Feedzai's scripts unchanged, but without LaTeX text rendering in figures.

The official plotting code calls matplotlib.rc('text', usetex=True), which needs a TeX install
with dvipng. This launcher makes that one setting a no-op and then runs the script as-is, so only
the figure's font changes; no numbers are affected.
Used by run_lorenz.sh. Usage (from external/reaml):
    python <path>/run_without_usetex.py src/experiments/supervised_baseline.py
"""
import runpy
import sys

import matplotlib

_rc = matplotlib.rc


def rc(group, **kwargs):
    """Calls matplotlib.rc, but drops the `usetex` setting for the 'text' group."""
    if group == "text":
        kwargs.pop("usetex", None)
        if not kwargs:
            return None

    return _rc(group, **kwargs)


# Patch matplotlib, then run the official script as if it were launched directly
matplotlib.rc = rc
script = sys.argv[1]
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
