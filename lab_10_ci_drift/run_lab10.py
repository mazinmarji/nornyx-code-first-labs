from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
from course_common import fresh_work, nornyx, write_text

# %% Reuse Lab 02's contract
CONTRACT = Path(__file__).parents[1] / "lab_02_one_source" / "nornyx.nyx"


# %% A CI job in two lines
def ci_gate(contract: Path, out: Path, cwd: Path) -> bool:
    if nornyx("check", str(contract), cwd=cwd, expected=None).returncode != 0:
        return False
    return nornyx("drift", str(contract), "--out", str(out), cwd=cwd, expected=None).returncode == 0


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab10")
    write_text(work / "docs/SECURITY.md", "Tests are required.\n")
    write_text(work / "src/app.py", "pass\n")
    write_text(work / "tests/test_app.py", "def test_ok(): assert True\n")
    out = work / ".nornyx"
    # %% Generate, then gate
    nornyx("generate", str(CONTRACT), "--out", str(out), cwd=work)
    print("CI BEFORE TAMPER:", ci_gate(CONTRACT, out, work))
    # %% Tamper with a generated file
    (out / "AGENTS.md").write_text("weakened manual instructions\n", encoding="utf-8")
    print("CI AFTER TAMPER:", ci_gate(CONTRACT, out, work))
    # %% The proof
    assert ci_gate(CONTRACT, out, work) is False
    print("ANSWER: A governance rule becomes operational only when CI/branch controls require the gate.")


if __name__ == "__main__":
    main()
