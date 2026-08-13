from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from course_common import fresh_work, nornyx, write_json


def main() -> None:
    # %% Set the stage - two specialist reports
    work = fresh_work("lab16")
    syft = write_json(work / "syft-report.json", {
        "artifacts": [
            {"name": "requests", "version": "2.32.3", "type": "python"},
            {"name": "PyYAML", "version": "6.0.2", "type": "python"},
        ]
    })
    gitleaks = write_json(work / "gitleaks-report.json", [
        {
            "Description": "Generic API key",
            "RuleID": "generic-api-key",
            "File": "config.py",
            "StartLine": 7,
            "Secret": "REDACTED-FIXTURE",
            "Match": "API_KEY=REDACTED-FIXTURE"
        }
    ])
    # %% Normalize both into Nornyx evidence
    out = work / "external-evidence"
    nornyx("package", "evidence", "import", "syft", str(syft), "--out", str(out), cwd=work)
    nornyx("package", "evidence", "import", "gitleaks", str(gitleaks), "--out", str(out), cwd=work)
    print("NORMALIZED EVIDENCE FILES:")
    for path in sorted(out.rglob("*.json")):
        print(" -", path.relative_to(out))
    print("ANSWER: Nornyx can normalize external evidence without making the external scanner its runtime.")


if __name__ == "__main__":
    main()
