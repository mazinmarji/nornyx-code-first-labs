from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from course_common import fresh_work, nornyx, source_fixture, write_text


def main() -> None:
    # %% Set the stage - an artifact that already exists
    work = fresh_work("lab15")
    source = work / "existing-artifacts"; source.mkdir()
    artifact = write_text(source / "report.txt", "reviewed content v1\n")
    contract = source_fixture("examples/governed_package/register_existing.nyx")
    out = work / "registered"

    # %% Register, then validate
    print("WITHOUT LOCK: a file can change after someone reviewed its filename.")
    nornyx("package", "register", str(source), "--contract", str(contract),
           "--out", str(out), cwd=work)
    nornyx("package", "validate", str(out), cwd=work)
    print("REGISTERED + VALIDATED")

    # %% Change the source, validate again
    artifact.write_text("reviewed content v2 - changed after registration\n", encoding="utf-8")
    after = nornyx("package", "validate", str(out), cwd=work, expected=None)
    print("AFTER SOURCE CHANGE validate exit=", after.returncode)
    print("ANSWER: Registration makes artifact identity hash-addressable; source drift can then be detected.")


if __name__ == "__main__":
    main()
