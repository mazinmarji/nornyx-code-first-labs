"""Shared runtime for every lab in the code-first course.

It centralises command execution, disposable workspaces, the side-effect
ledger, the canonical support-network fixture, and lock-verified ``Authorizer``
construction, so each lab file contains only the idea it is teaching.

Two things here are worth understanding before you read a lab:

``SideEffectLedger``
    The course never asks you to trust a printed sentence. Whenever a lab
    claims "the business action did not run", that claim is backed by a count
    of recorded events on disk. Governance you cannot count is marketing.

``nornyx()``
    Runs the real pinned CLI as a subprocess, so a lab exercises the same
    surface a CI job would. It is deliberately *not* an in-process import: exit
    codes are part of what the labs teach.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable

BASELINE_SHA = "9a652377d394e4a13faf70f7d5b41dfb43a037af"
SUPPORT_REVISION = "git:feedfacefeedfacefeedfacefeedfacefeedface"
AS_OF = "2026-07-17T10:00:00Z"
MISSION = "GOAL-SUPPORT-001"
ROOT = Path(__file__).resolve().parent
WORK_ROOT = ROOT / "_work"

#: Where ``tools/bootstrap.py`` records the resolved environment.
CONFIG_PATH = ROOT / "labs.config.json"
#: Directory the bootstrap pins the Nornyx source checkout into.
SOURCE_DIRNAME = ".nornyx-source"

SETUP_HINT = "Run:  python tools/bootstrap.py    (then: python labs.py doctor)"


@dataclass(frozen=True)
class CommandResult:
    argv: tuple[str, ...]
    returncode: int
    stdout: str
    stderr: str


class CommandFailed(RuntimeError):
    """A subprocess exited with an unexpected status.

    Carries the full result so the lab runner can render a readable panel
    instead of a wall of traceback.
    """

    def __init__(self, result: CommandResult, expected: int):
        self.result = result
        self.expected = expected
        super().__init__(
            f"command returned {result.returncode}, expected {expected}: {result.argv}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )


@lru_cache(maxsize=1)
def _config() -> dict[str, Any]:
    if CONFIG_PATH.exists():
        try:
            return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}
    return {}


@lru_cache(maxsize=1)
def nornyx_argv() -> tuple[str, ...]:
    """Resolve how to invoke the Nornyx CLI, in order of decreasing specificity.

    Activating a virtual environment is the step readers most often skip, and
    on Windows the ``nornyx`` console script frequently is not on PATH at all.
    Rather than fail with "command not found", fall back to the interpreter that
    is already running this lab - which the lab runner guarantees is the venv's.
    """
    explicit = os.environ.get("NORNYX_BIN")
    if explicit and Path(explicit).exists():
        return (explicit,)

    configured = _config().get("nornyx_bin")
    if configured and Path(configured).exists():
        return (configured,)

    # A console script next to the running interpreter beats one merely on PATH:
    # it is guaranteed to import from this environment.
    scripts = Path(sys.executable).parent
    for candidate in (scripts / "nornyx.exe", scripts / "nornyx"):
        if candidate.exists():
            return (str(candidate),)

    found = shutil.which("nornyx")
    if found:
        return (found,)

    # Last resort: call the entry point directly. Always available whenever the
    # package itself is importable, which is the condition that actually matters.
    return (sys.executable, "-c", "import sys;from nornyx.cli import main;sys.exit(main())")


def run_cmd(
    argv: Iterable[str],
    *,
    cwd: str | Path | None = None,
    expected: int | None = 0,
    env: dict[str, str] | None = None,
) -> CommandResult:
    args = tuple(str(x) for x in argv)
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    completed = subprocess.run(
        args,
        cwd=str(cwd) if cwd else None,
        env=merged_env,
        text=True,
        capture_output=True,
        check=False,
    )
    result = CommandResult(args, completed.returncode, completed.stdout, completed.stderr)
    if expected is not None and completed.returncode != expected:
        raise CommandFailed(result, expected)
    return result


def nornyx(*args: str, cwd: str | Path | None = None, expected: int | None = 0) -> CommandResult:
    return run_cmd((*nornyx_argv(), *args), cwd=cwd, expected=expected)


def python(*args: str, cwd: str | Path | None = None, expected: int | None = 0) -> CommandResult:
    """Run a module or script with *this* interpreter, never a PATH lookup."""
    return run_cmd((sys.executable, *args), cwd=cwd, expected=expected)


def fresh_work(name: str) -> Path:
    WORK_ROOT.mkdir(exist_ok=True)
    path = WORK_ROOT / name
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)
    return path


def write_text(path: str | Path, text: str) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def write_json(path: str | Path, payload: Any) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return p


def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


class SideEffectLedger:
    """Tiny objective record of whether a business callable actually ran."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        write_json(self.path, [])

    def record(self, event: str, **fields: Any) -> None:
        rows = read_json(self.path)
        rows.append({"event": event, **fields})
        write_json(self.path, rows)

    def rows(self) -> list[dict[str, Any]]:
        return list(read_json(self.path))

    def count(self, event: str) -> int:
        return sum(1 for row in self.rows() if row.get("event") == event)


def source_repo() -> Path:
    """Locate the pinned Nornyx checkout the advanced labs read fixtures from."""
    for raw in (os.environ.get("NORNYX_SOURCE_REPO"), _config().get("source_repo")):
        if raw:
            repo = Path(raw).expanduser().resolve()
            if (repo / "pyproject.toml").exists():
                return repo
            raise RuntimeError(
                f"NORNYX_SOURCE_REPO is not a Nornyx checkout: {repo}\n{SETUP_HINT}"
            )

    local = ROOT / SOURCE_DIRNAME
    if (local / "pyproject.toml").exists():
        return local.resolve()

    raise RuntimeError(
        "No pinned Nornyx source checkout found.\n"
        f"The advanced labs read canonical fixtures from {BASELINE_SHA[:12]}.\n"
        + SETUP_HINT
    )


def source_fixture(relative: str) -> Path:
    p = source_repo() / relative
    if not p.exists():
        raise FileNotFoundError(
            f"{p}\nThe pinned checkout does not contain this fixture. "
            "Is the source repo detached at the baseline commit?"
        )
    return p


def copy_support_fixture(work: Path) -> Path:
    src = source_fixture("examples/agentic_network_support")
    dst = work / "support"
    shutil.copytree(src, dst)
    return dst


def prepare_support_network(work: Path, *, source_dir: Path | None = None):
    """Generate controls + lock, then return a lock-verified Authorizer and context."""
    from nornyx.agentic import EvaluationContext, load_authorizer

    support = source_dir or copy_support_fixture(work)
    contract = support / "support_network.nyx"
    generated = work / "agentic_controls"
    lock = work / "nornyx.agentic_network.lock"
    nornyx(
        "agentic-network", "generate", str(contract), "--out", str(generated),
        "--as-of", AS_OF,
        cwd=support,
    )
    nornyx(
        "agentic-network", "lock", str(contract), "--artifacts", str(generated),
        "--out", str(lock), "--as-of", AS_OF,
        cwd=support,
    )
    nornyx(
        "agentic-network", "lock-check", str(contract), "--lock", str(lock),
        "--artifacts", str(generated), "--as-of", AS_OF,
        cwd=support,
    )
    authorizer = load_authorizer(str(contract), str(lock), validation_as_of=AS_OF)
    context = EvaluationContext(
        decision_at=AS_OF,
        observed_subject_revision=SUPPORT_REVISION,
    )
    return support, contract, generated, lock, authorizer, context


def print_decision(label: str, decision: Any) -> None:
    print(
        f"{label}: effect={decision.effect.value} code={decision.code.value} "
        f"allowed={decision.allowed}"
    )
