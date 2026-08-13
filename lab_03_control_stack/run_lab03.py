from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
from course_common import fresh_work, nornyx, write_text


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab03")
    contract = Path(__file__).with_name("nornyx.nyx")
    write_text(work / "docs/SECURITY.md", "Never send credentials to a model.\n")
    write_text(work / "src/app.py", "print('hello')\n")
    write_text(work / "tests/test_app.py", "def test_ok(): assert True\n")

    # Variant A: disconnected hand-written controls.
    # %% Variant A - two hand-written files already disagree
    write_text(work / "manual/AGENTS.md", "Tests are optional.\n")
    write_text(work / "manual/policy.yaml", "tests_required: true\n")
    print("WITHOUT NORNYX: two files can contradict each other.")

    # Variant B: one contract -> deterministic control artifacts.
    # %% Variant B - one contract, deterministic artifacts
    nornyx("check", str(contract), cwd=work)
    out = work / ".nornyx"
    nornyx("generate", str(contract), "--out", str(out), cwd=work)
    nornyx(
        "context-build", str(contract), "--repo", str(work),
        "--out", str(work / "context.json"), cwd=work,
    )
    # %% Enumerate what one contract produced
    generated = sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file())
    print("WITH NORNYX generated:")
    for name in generated:
        print("  -", name)
    print("ANSWER: Nornyx specifies/checks/generates controls; other systems execute them.")


if __name__ == "__main__":
    main()
