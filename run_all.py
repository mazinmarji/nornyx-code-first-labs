"""Backwards-compatible shim: `python run_all.py` == `python labs.py run all`.

The runner does more (theory, prerequisite checks, failure diagnosis, a report),
so prefer `labs.py` directly.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

if __name__ == "__main__":
    raise SystemExit(
        subprocess.run([sys.executable, str(ROOT / "labs.py"), "run", "all", *sys.argv[1:]]).returncode
    )
