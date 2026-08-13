from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
from course_common import fresh_work, nornyx, source_fixture, write_text


def main() -> None:
    # %% Set the stage - a tiny repo with a contract
    work = fresh_work("lab02")
    contract = Path(__file__).with_name("nornyx.nyx")
    write_text(work / "docs/SECURITY.md", "All code changes require tests.\n")
    write_text(work / "src/pricing.py", "def total(price, qty): return price * qty\n")
    write_text(work / "tests/test_pricing.py", "def test_placeholder(): assert True\n")

    # %% The governed loop - check, generate, drift
    nornyx("check", str(contract), cwd=work)
    out = work / ".nornyx"
    nornyx("generate", str(contract), "--out", str(out), cwd=work)
    nornyx("drift", str(contract), "--out", str(out), cwd=work)
    print("INITIAL DRIFT CHECK: PASS")

    # %% Variant A - one manual edit to a generated file
    policy = out / "policy.yaml"
    policy.write_text(policy.read_text() + "\n# manual weakening\n", encoding="utf-8")
    drift = nornyx("drift", str(contract), "--out", str(out), cwd=work, expected=None)
    print("AFTER MANUAL EDIT: exit=", drift.returncode)
    # %% The proof
    assert drift.returncode != 0
    print("ANSWER: Edit the .nyx source, regenerate, and fail CI on generated drift.")


if __name__ == "__main__":
    main()
