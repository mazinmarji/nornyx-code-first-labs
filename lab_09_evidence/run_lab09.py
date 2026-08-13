from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import hashlib
import json
from course_common import fresh_work, source_fixture


# %% Content identity in one function
def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    # %% Set the stage - the canonical evidence files
    work = fresh_work("lab09")
    evidence_dir = source_fixture("examples/agentic_network_support/governance_evidence")
    contract = source_fixture("examples/agentic_network_support/support_network.nyx")

    print("WITHOUT EVIDENCE BINDING: 'reviewed' is an assertion with no artifact identity.")
    # %% Hash every evidence file
    records = []
    for path in sorted(evidence_dir.glob("*.json")):
        records.append({"file": path.name, "sha256": sha256(path)})
    manifest = work / "local_evidence_manifest.json"
    manifest.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    print("HASHED EVIDENCE FILES:", len(records))
    for row in records:
        print(" ", row["file"], row["sha256"][:16] + "...")

    # %% The contract binds evidence to a subject revision
    text = contract.read_text(encoding="utf-8")
    assert "governance_evidence:" in text
    assert "subject_revision:" in text
    print("ANSWER: An approval should point to concrete, revision-bound evidence, not a verbal claim.")


if __name__ == "__main__":
    main()
