"""Redraw every profile figure into assets/: python assets/figures/make.py"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
for script, args in [("figs.py", [OUT]), ("figs2.py", [OUT]), ("figs3.py", [OUT]), ("timeline.py", [OUT / "timeline.svg"])]:
    subprocess.run([sys.executable, HERE / script, *map(str, args)], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
