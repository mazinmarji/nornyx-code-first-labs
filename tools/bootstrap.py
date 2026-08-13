"""Build the exact training environment for the Nornyx code-first labs.

The course is pinned to one commit of ``mazinmarji/nornyx`` on purpose: several
advanced labs consume canonical repository fixtures, so a moving source would
silently change the exercise. This script makes that pin reproducible without
asking the reader to type six commands correctly.

What it does, in order:

1. Find a Nornyx source checkout that contains the baseline commit. It prefers,
   in order: ``--from PATH``, an existing ``NORNYX_SOURCE_REPO``, an existing
   ``.nornyx-source`` here, any sibling clone on this machine, and finally a
   network clone from GitHub.
2. Materialise ``.nornyx-source`` detached at the baseline commit.
3. Create ``.venv`` and install Nornyx core, the agentic adapters, and pytest.
4. Write ``labs.config.json`` so ``labs.py`` never has to guess again.

Run ``python tools/bootstrap.py`` from the repository root. It is idempotent:
running it twice is cheap and safe.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from course_common import BASELINE_SHA, CONFIG_PATH, SOURCE_DIRNAME  # noqa: E402

UPSTREAM = "https://github.com/mazinmarji/nornyx.git"
ADAPTER_SUBDIR = "adapters/nornyx-agentic-adapters"
VENV_DIRNAME = ".venv"

# Framework versions the pinned adapter line is source-compatible with. These
# are large installs, so we only fetch them when they are missing or wrong.
FRAMEWORK_PINS = {"crewai": "1.15.4", "langgraph": "1.2.2"}


# --------------------------------------------------------------------------
# small console helpers (no dependencies, works in cmd.exe and POSIX shells)
# --------------------------------------------------------------------------

_COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if _COLOR else text


def step(n: int, total: int, text: str) -> None:
    print(_c("1;36", f"\n[{n}/{total}] {text}"))


def ok(text: str) -> None:
    print(f"  {_c('32', 'ok')}    {text}")


def info(text: str) -> None:
    print(f"  {_c('90', '-')}     {text}")


def warn(text: str) -> None:
    print(f"  {_c('33', 'warn')}  {text}")


def die(text: str, hint: str = "") -> "NoReturn":  # type: ignore[valid-type]
    print(f"\n  {_c('1;31', 'FAILED')} {text}")
    if hint:
        print(f"          {hint}")
    raise SystemExit(1)


def run(argv: list[str], cwd: Path | None = None, quiet: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(
        [str(a) for a in argv],
        cwd=str(cwd) if cwd else None,
        text=True,
        capture_output=quiet,
        check=False,
    )
    return proc


def must(argv: list[str], cwd: Path | None = None, what: str = "") -> subprocess.CompletedProcess:
    proc = run(argv, cwd=cwd)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        if "Filename too long" in detail:
            detail += (
                "\n\n  Windows path limit. Either enable long paths globally\n"
                "    git config --global core.longpaths true\n"
                "  or move this course to a shorter path such as C:\\labs."
            )
        die(what or " ".join(str(a) for a in argv[:3]), detail[-1500:])
    return proc


def git(*args: str) -> list[str]:
    """Git invocation with the settings this course needs on every platform."""
    # The pinned checkout nests deeply (adapters/.../src/...), which trips the
    # Windows 260-character path limit on default configurations.
    return ["git", "-c", "core.longpaths=true", *args]


# --------------------------------------------------------------------------
# 1. locate a checkout that has the baseline commit
# --------------------------------------------------------------------------


def has_commit(repo: Path, sha: str) -> bool:
    if not (repo / ".git").exists():
        return False
    proc = run(git("-C", str(repo), "cat-file", "-e", f"{sha}^{{commit}}"))
    return proc.returncode == 0


def is_nornyx_repo(path: Path) -> bool:
    return (path / "pyproject.toml").exists() and (path / "nornyx").is_dir()


def discover_local_donor(extra: Path | None) -> Path | None:
    """Find a local clone we can copy the baseline commit out of, offline."""
    candidates: list[Path] = []
    if extra:
        candidates.append(extra.expanduser().resolve())
    env = os.environ.get("NORNYX_SOURCE_REPO")
    if env:
        candidates.append(Path(env).expanduser().resolve())
    # Sibling directories are where a developer's other Nornyx clones live.
    for sibling in sorted(ROOT.parent.glob("*nornyx*")):
        if sibling.is_dir():
            candidates.append(sibling.resolve())

    seen: set[Path] = set()
    for cand in candidates:
        if cand in seen or not cand.is_dir():
            continue
        seen.add(cand)
        if is_nornyx_repo(cand) and has_commit(cand, BASELINE_SHA):
            return cand
    return None


def prepare_source(donor: Path | None, offline: bool) -> Path:
    dest = ROOT / SOURCE_DIRNAME

    if dest.exists():
        if is_nornyx_repo(dest):
            head = run(git("-C", str(dest), "rev-parse", "HEAD")).stdout.strip()
            if head == BASELINE_SHA:
                ok(f"{SOURCE_DIRNAME}/ already pinned at {BASELINE_SHA[:12]}")
                return dest
            if has_commit(dest, BASELINE_SHA):
                must(git("-C", str(dest), "checkout", "--detach", BASELINE_SHA),
                     what="checkout baseline commit")
                ok(f"{SOURCE_DIRNAME}/ re-pinned to {BASELINE_SHA[:12]}")
                return dest
        warn(f"{SOURCE_DIRNAME}/ exists but is not the pinned checkout; replacing it")
        shutil.rmtree(dest)

    if donor is not None:
        info(f"cloning locally from {donor} (no network needed)")
        # A local clone hardlinks objects: fast, small, and read-only w.r.t. the donor.
        must(git("clone", "--quiet", "--no-checkout", "--local", str(donor), str(dest)),
             what="local clone of the Nornyx source")
    else:
        if offline:
            die("no local checkout contains the baseline commit and --offline was requested",
                f"Clone it once with: git clone {UPSTREAM}")
        info(f"cloning {UPSTREAM} (this needs network access)")
        must(git("clone", "--quiet", "--no-checkout", UPSTREAM, str(dest)),
             what="clone of the Nornyx source")

    if not has_commit(dest, BASELINE_SHA):
        die(f"the clone does not contain baseline commit {BASELINE_SHA}",
            "Point --from at a checkout that has it, or allow a network clone.")
    must(git("-C", str(dest), "checkout", "--detach", BASELINE_SHA),
         what="checkout baseline commit")
    ok(f"{SOURCE_DIRNAME}/ pinned at {BASELINE_SHA[:12]}")
    return dest


# --------------------------------------------------------------------------
# 2. virtual environment
# --------------------------------------------------------------------------


def venv_python(venv: Path) -> Path:
    return venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def create_venv(isolated: bool, recreate: bool) -> Path:
    venv = ROOT / VENV_DIRNAME
    if recreate and venv.exists():
        info("removing the existing virtual environment")
        shutil.rmtree(venv)

    if venv_python(venv).exists():
        ok(f"{VENV_DIRNAME}/ already exists")
        return venv

    argv = [sys.executable, "-m", "venv", str(venv)]
    if not isolated:
        # Reuse heavyweight frameworks (crewai, langgraph, their langchain tree)
        # that are already on the machine. The venv's own site-packages still
        # takes precedence, so the pinned Nornyx shadows any global install.
        argv.append("--system-site-packages")
    must(argv, what="create the virtual environment")
    ok(f"created {VENV_DIRNAME}/" + ("" if isolated else " (reusing system packages)"))
    return venv


def installed_version(py: Path, module: str) -> str | None:
    code = (
        "import importlib.metadata as m\n"
        f"try: print(m.version({module!r}))\n"
        "except Exception: pass\n"
    )
    proc = run([str(py), "-c", code])
    return (proc.stdout or "").strip() or None


def pip(py: Path, *args: str, what: str) -> None:
    must([str(py), "-m", "pip", "install", "--disable-pip-version-check", "-q", *args],
         what=what)


def effective_import(py: Path, module: str) -> tuple[str | None, str | None]:
    """What the interpreter *actually* imports - not what pip metadata claims.

    These differ whenever another copy of the package is reachable, which is
    the normal situation on a machine that already had Nornyx installed.
    """
    code = (
        f"import {module} as m\n"
        f"print(getattr(m, '__version__', '?'));print(m.__file__ or '')\n"
    )
    proc = run([str(py), "-c", code])
    if proc.returncode != 0:
        return None, None
    lines = (proc.stdout or "").strip().splitlines()
    return (lines[0] if lines else None, lines[1] if len(lines) > 1 else None)


def assert_shadowing(py: Path, venv: Path) -> None:
    """Fail loudly if a pre-existing Nornyx outranks the pinned one."""
    version, location = effective_import(py, "nornyx")
    if location is None:
        die("the pinned Nornyx did not install into the virtual environment")
    inside = Path(location).resolve().is_relative_to(venv.resolve())
    if not inside:
        die(
            f"the interpreter imports Nornyx {version} from {location}",
            "Another Nornyx outranks the pinned one on sys.path. Re-run with "
            "--isolated --recreate to build a clean environment.",
        )
    ok(f"import check: nornyx {version} resolves inside {venv.name}/")


def install_packages(py: Path, source: Path, skip_frameworks: bool) -> None:
    pip(py, "--upgrade", "pip", "setuptools", "wheel", what="upgrade pip")
    ok("pip toolchain ready")

    # Deliberately NOT an editable install. An editable install registers a
    # meta-path finder that is appended after the normal path finder, so any
    # other Nornyx already visible to the interpreter would silently win. A
    # regular install lands in the venv's own site-packages, which precedes
    # every inherited location - exactly the shadowing a pinned course needs.
    pip(py, str(source), what="install Nornyx core from the pinned checkout")
    ok(f"nornyx {installed_version(py, 'nornyx')} (pinned source)")

    adapters = source / ADAPTER_SUBDIR
    if not adapters.exists():
        die(f"adapter package missing at {adapters}")
    extras = "" if skip_frameworks else "[crewai,langgraph]"
    pip(py, f"{adapters}{extras}", what="install nornyx-agentic-adapters")
    ok(f"nornyx-agentic-adapters {installed_version(py, 'nornyx-agentic-adapters') or 'installed'}")

    for name, want in FRAMEWORK_PINS.items():
        if skip_frameworks:
            continue
        have = installed_version(py, name)
        if have == want:
            ok(f"{name} {have} (already correct)")
        else:
            info(f"{name}: found {have or 'nothing'}, installing {want}")
            pip(py, f"{name}=={want}", what=f"install {name}=={want}")
            ok(f"{name} {want}")

    if not installed_version(py, "pytest"):
        pip(py, "pytest>=8", what="install pytest")
    ok(f"pytest {installed_version(py, 'pytest')}")
    if not installed_version(py, "PyYAML"):
        pip(py, "PyYAML>=6", what="install PyYAML")
    ok(f"PyYAML {installed_version(py, 'PyYAML')}")

    assert_shadowing(py, ROOT / VENV_DIRNAME)


# --------------------------------------------------------------------------
# 3. persist the resolved environment
# --------------------------------------------------------------------------


def write_config(source: Path, venv: Path) -> None:
    py = venv_python(venv)
    nornyx_bin = venv / ("Scripts/nornyx.exe" if os.name == "nt" else "bin/nornyx")
    payload = {
        "_comment": "Written by tools/bootstrap.py. Delete it to force re-discovery.",
        "baseline_sha": BASELINE_SHA,
        "source_repo": str(source),
        "venv": str(venv),
        "python": str(py),
        "nornyx_bin": str(nornyx_bin) if nornyx_bin.exists() else None,
        "nornyx_version": installed_version(py, "nornyx"),
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    CONFIG_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    ok(f"wrote {CONFIG_PATH.name}")


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="bootstrap",
        description="Build the pinned Nornyx training environment.",
    )
    parser.add_argument("--from", dest="donor", metavar="PATH",
                        help="existing Nornyx clone to copy the baseline commit from")
    parser.add_argument("--offline", action="store_true",
                        help="never reach the network; fail if no local clone has the commit")
    parser.add_argument("--isolated", action="store_true",
                        help="build a clean venv instead of reusing system packages (slow)")
    parser.add_argument("--recreate", action="store_true",
                        help="delete and rebuild the virtual environment")
    parser.add_argument("--no-frameworks", action="store_true",
                        help="skip CrewAI/LangGraph; labs 26 and 27 will be skipped")
    args = parser.parse_args()

    print(_c("1", "Nornyx code-first labs - environment bootstrap"))
    print(_c("90", f"  repository root : {ROOT}"))
    print(_c("90", f"  baseline commit : {BASELINE_SHA}"))

    total = 4
    step(1, total, "Locate the pinned Nornyx source")
    if not shutil.which("git"):
        die("git is not on PATH", "Install Git, then re-run this script.")
    donor = discover_local_donor(Path(args.donor) if args.donor else None)
    if donor:
        info(f"donor checkout: {donor}")
    elif args.offline:
        die("no local checkout contains the baseline commit",
            f"Clone it once: git clone {UPSTREAM}")
    else:
        info("no local donor found; will clone from GitHub")
    source = prepare_source(donor, args.offline)

    step(2, total, "Create the virtual environment")
    venv = create_venv(args.isolated, args.recreate)
    py = venv_python(venv)

    step(3, total, "Install the pinned packages")
    install_packages(py, source, args.no_frameworks)

    step(4, total, "Record the resolved environment")
    write_config(source, venv)

    print(_c("1;32", "\nEnvironment ready."))
    print("\nNext:")
    print(_c("36", "  python labs.py gui           ") + "# the interactive course in JupyterLab")
    print(_c("36", "  python labs.py marimo        ") + "# same labs, reactive marimo edition")
    print(_c("36", "  python labs.py doctor        ") + "# confirm every prerequisite")
    print(_c("36", "  python labs.py run 00        ") + "# same labs from the terminal")
    print(_c("36", "  python labs.py run all       ") + "# the whole course + report")
    print(_c("90", "\nlabs.py finds the venv on its own - you do not need to activate it."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
