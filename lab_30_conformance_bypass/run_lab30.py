from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

import json
from course_common import SideEffectLedger, fresh_work, python


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab30")
    ledger = SideEffectLedger(work / "side_effects.json")

    def underlying_action():
        ledger.record("bypass_execution")
        return "executed outside adapter"

    # %% The negative control - a direct call bypasses everything
    # Negative control: direct call never enters a cooperative adapter.
    print("DIRECT BYPASS RESULT:", underlying_action())
    print("bypass executions=", ledger.count("bypass_execution"))

    # %% Run the adapter conformance kit
    report = work / "conformance.json"
    result = python(
        "-m", "nornyx_agentic_adapters.conformance",
        "--require", "crewai", "--require", "langgraph",
        "--json", str(report),
        expected=None,
    )
    print("CONFORMANCE exit=", result.returncode)
    if report.exists():
        data = json.loads(report.read_text())
        print(json.dumps(data, indent=2)[:3500])
    print("ANSWER: Tier-2 adapter enforcement covers declared wrapped surfaces only; bypass must be modeled as a negative control, not a prevention win.")


if __name__ == "__main__":
    main()
