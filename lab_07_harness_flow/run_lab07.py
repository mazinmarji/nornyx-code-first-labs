from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
import yaml
from course_common import SideEffectLedger, fresh_work, nornyx, python, write_json, write_text


# %% The three steps a harness can order
def implement(work: Path, ledger: SideEffectLedger) -> None:
    write_text(work / "src/pricing.py", "def total(price, qty): return price * qty\n")
    ledger.record("code_changed")


def run_tests(work: Path, ledger: SideEffectLedger) -> None:
    # python() uses this interpreter, so the tests run in the same environment
    # as the lab even when the virtual environment was never activated.
    result = python("-m", "pytest", "-q", cwd=work, expected=None)
    ledger.record("tests_run", returncode=result.returncode)
    if result.returncode != 0:
        raise RuntimeError(result.stdout + result.stderr)


def pack_evidence(work: Path, ledger: SideEffectLedger) -> None:
    write_json(work / "evidence.json", {"events": ledger.rows()})
    ledger.record("evidence_packed")


def main() -> None:
    # %% Set the stage - code plus a real test
    work = fresh_work("lab07")
    contract = Path(__file__).with_name("nornyx.nyx")
    write_text(work / "tests/test_pricing.py", "from src.pricing import total\n\ndef test_total(): assert total(2,3)==6\n")
    write_text(work / "src/__init__.py", "")

    # %% Variant A - declare done, run nothing
    plain = SideEffectLedger(work / "plain.json")
    implement(work, plain)
    plain.record("task_completed")
    print("WITHOUT HARNESS: completed with tests=", plain.count("tests_run"))

    # %% Variant B - execute the declared flow
    governed = SideEffectLedger(work / "governed.json")
    nornyx("check", str(contract), cwd=work)
    doc = yaml.safe_load(contract.read_text(encoding="utf-8"))
    flow = doc["harnesses"][0]["flow"]
    for step in flow:
        if step.get("agent") == "Builder" and step.get("action") == "implement":
            implement(work, governed)
        elif step.get("tool") == "tests" and step.get("action") == "run":
            run_tests(work, governed)
        elif step.get("evidence") == "DevEvidence" and step.get("action") == "pack":
            pack_evidence(work, governed)
        else:
            raise RuntimeError(f"training executor does not recognize step: {step}")
    governed.record("task_completed")
    print("WITH DECLARED FLOW: tests=", governed.count("tests_run"),
          "evidence=", governed.count("evidence_packed"))
    # %% The proof
    assert governed.count("tests_run") == 1
    print("ANSWER: The .nyx declares required sequence; an execution harness must enforce it.")


if __name__ == "__main__":
    main()
