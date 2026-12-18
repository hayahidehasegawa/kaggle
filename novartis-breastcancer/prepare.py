"""Create local work files without fetching data or overwriting existing work."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
FOLDERS = ["data/raw", "data/processed", "outputs", "submissions", "src", "configs"]
CHECK = """import sys
from pathlib import Path
import ipykernel
import lifelines
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import seaborn as sns
import sklearn

here = Path.cwd().resolve()
home = next((p for p in (here, *here.parents)
             if (p / 'prepare.py').is_file() and (p / 'work').is_dir()), None)
if home is None:
    raise RuntimeError("Open the project folder in VS Code.")
if Path(sys.prefix).resolve() != (home / '.venv').resolve():
    raise RuntimeError("Select the project .venv kernel.")
work = home / 'work'
raw = work / 'data' / 'raw'
outputs = work / 'outputs'
print("Python", sys.version.split()[0], "| lifelines", lifelines.__version__,
      "| pandas", pd.__version__, "| scikit-learn", sklearn.__version__)
print("Workspace OK" if raw.is_dir() and outputs.is_dir() else "Run prepare.py")
"""


def check_git():
    if not (ROOT.parent / ".git").exists():
        print("No parent Git checkout. Git exclusion check skipped.")
        return
    tracked = subprocess.check_output(
        ["git", "ls-files", "--", "work", ".venv", ".env", "kaggle.json"], cwd=ROOT
    )
    if tracked:
        raise RuntimeError("Local files are already tracked. Inspect git status before continuing.")
    for name in ["work/data/raw/train.csv", "work/00_environment.ipynb",
                 "work/submissions/submission.csv", ".venv/pyvenv.cfg", "kaggle.json", ".env"]:
        subprocess.run(["git", "check-ignore", "-q", "--", name], cwd=ROOT, check=True)
    print("Git exclusion checks passed.")


def create(name, text):
    try:
        with (WORK / name).open("x", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except FileExistsError:
        pass


def main():
    check_git()
    for name in FOLDERS:
        (WORK / name).mkdir(parents=True, exist_ok=True)
    exec(CHECK, {})
    notebook = {
        "nbformat": 4, "nbformat_minor": 5,
        "metadata": {"kernelspec": {"name": "python3", "language": "python",
                                    "display_name": "Python 3"}},
        "cells": [
            {"id": "intro", "cell_type": "markdown", "metadata": {},
             "source": ["# 環境確認\n", "プロジェクトの .venv を選び、次のセルを実行します。データは読み込みません。"]},
            {"id": "check", "cell_type": "code", "metadata": {}, "execution_count": None,
             "outputs": [], "source": CHECK.splitlines(keepends=True)}
        ],
    }
    create("00_environment.ipynb", json.dumps(notebook, ensure_ascii=False, indent=1) + "\n")
    create("experiments.csv", "experiment_id,parent_id,change,seed,split,metric,cv,public_lb,decision,notes\n")
    create("strategy.md", "# 分析メモ\n\n## 評価方法と検証の限界\n\n## 仮説と検証方法\n\n## 次に試す変更点\n")
    print("Ready: work/00_environment.ipynb")


if __name__ == "__main__":
    main()
