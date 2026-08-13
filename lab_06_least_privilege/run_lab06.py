from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
import yaml
from course_common import fresh_work, nornyx

# %% Four live callables in one process
TOOLS = {
    "PatchBuilder": lambda: "patch built",
    "TestRepair": lambda: "tests repaired",
    "EvidencePack": lambda: "evidence packed",
    "ProdDeploy": lambda: "PRODUCTION DEPLOYED",
}


def main() -> None:
    # %% Set the stage
    work = fresh_work("lab06")
    contract = Path(__file__).with_name("nornyx.nyx")

    # Variant A: every tool in the process is reachable.
    # %% Variant A - everything reachable is usable
    print("WITHOUT LEAST PRIVILEGE:", TOOLS["ProdDeploy"]())

    # %% Variant B - the contract carries the allowlist
    nornyx("check", str(contract), cwd=work)
    doc = yaml.safe_load(contract.read_text(encoding="utf-8"))
    allowed = set(doc["agents"][0]["skills"])
    print("DECLARED SKILLS:", sorted(allowed))
    assert "ProdDeploy" not in allowed

    # %% Enforce it with a registry - and watch it refuse
    def invoke(name: str) -> str:
        if name not in allowed:
            raise PermissionError(f"skill not declared for Builder: {name}")
        return TOOLS[name]()

    try:
        invoke("ProdDeploy")
    except PermissionError as exc:
        print("WITH NORNYX-VALIDATED DECLARATION + APP ENFORCEMENT: BLOCKED", exc)
    else:
        raise AssertionError("ProdDeploy should not have been reachable")
    # %% The lesson
    print("ANSWER: Give an agent only the skills needed for its bounded role.")


if __name__ == "__main__":
    main()
