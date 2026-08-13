from pathlib import Path as _BootstrapPath
import sys as _bootstrap_sys
_bootstrap_sys.path.insert(0, str(_BootstrapPath(__file__).resolve().parents[1]))

from pathlib import Path
from course_common import fresh_work, nornyx, write_text


# %% A leak detector standing in for a model
def fake_model(context: str) -> str:
    return "LEAK" if "sk-demo-secret" in context else "SAFE"


def main() -> None:
    # %% Set the stage - a repo with a .env
    work = fresh_work("lab05")
    contract = Path(__file__).with_name("nornyx.nyx")
    write_text(work / "docs/SECURITY.md", "Never send credentials to a model.\n")
    write_text(work / "src/app.py", "API behavior is documented here.\n")
    write_text(work / "tests/test_app.py", "def test_ok(): assert True\n")
    write_text(work / ".env", "OPENAI_API_KEY=sk-demo-secret\n")

    # %% Variant A - concatenate files, including the secret
    plain_context = "\n".join(p.read_text() for p in [work / "src/app.py", work / ".env"])
    print("WITHOUT GOVERNANCE:", fake_model(plain_context))

    # %% Variant B - build the pack from the declared include set
    nornyx("check", str(contract), cwd=work)
    context_path = work / "context.json"
    nornyx("context-build", str(contract), "--repo", str(work),
           "--out", str(context_path), cwd=work)
    built = context_path.read_text(encoding="utf-8")
    assert "sk-demo-secret" not in built
    print("WITH NORNYX CONTEXT BUILD: secret absent from generated context pack")
    print("ANSWER: Keep secret-bearing paths outside the declared model context and gate the pack.")


if __name__ == "__main__":
    main()
