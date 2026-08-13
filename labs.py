#!/usr/bin/env python
"""One entry point for the Nornyx code-first labs.

    python labs.py                    the course map
    python labs.py doctor             check the environment before you start
    python labs.py run 00             theory, then the lab, then the verdict
    python labs.py run 17-25          a range
    python labs.py run all            the whole course, with a report at the end
    python labs.py theory 22          read a lab without running it
    python labs.py docs               regenerate every markdown page from theory/course.yaml

You do not need to activate the virtual environment. If ``.venv`` exists and you
are not already inside it, this script re-executes itself there.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

COURSE_YAML = ROOT / "theory" / "course.yaml"
CONFIG_PATH = ROOT / "labs.config.json"
WORK = ROOT / "_work"
REPORT_DIR = WORK / "_report"
VENV_PY = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


# --------------------------------------------------------------------------
# re-exec into the project venv so "python labs.py ..." always works
# --------------------------------------------------------------------------


def _reexec_in_venv() -> None:
    if os.environ.get("NORNYX_LABS_REEXEC") == "1":
        return
    if not VENV_PY.exists():
        return
    try:
        same = Path(sys.executable).resolve() == VENV_PY.resolve()
    except OSError:
        same = False
    if same:
        return
    env = dict(os.environ, NORNYX_LABS_REEXEC="1")
    raise SystemExit(subprocess.run([str(VENV_PY), str(Path(__file__).resolve()), *sys.argv[1:]],
                                    env=env).returncode)


_reexec_in_venv()

# A full course run takes minutes. Line-buffer stdout so progress is still live
# when the output is piped to a file or a pager rather than a terminal.
try:
    sys.stdout.reconfigure(line_buffering=True)
except (AttributeError, OSError):
    pass

import render as R  # noqa: E402


# --------------------------------------------------------------------------
# course data
# --------------------------------------------------------------------------


def load_course() -> dict:
    try:
        import yaml
    except ImportError:
        print(R.c("bred", "PyYAML is not installed."))
        print("Run:  python tools/bootstrap.py")
        raise SystemExit(2)
    if not COURSE_YAML.exists():
        print(R.c("bred", f"missing {COURSE_YAML.relative_to(ROOT)}"))
        raise SystemExit(2)
    return yaml.safe_load(COURSE_YAML.read_text(encoding="utf-8"))


def lab_script(lab: dict) -> Path:
    return ROOT / lab["dir"] / lab["script"]


def parse_selection(tokens: list[str], labs: dict) -> list[str]:
    """Accept 'all', '07', '4', '17-25', '17,20,33', 'hero', 'part:IV'."""
    known = sorted(labs)
    if not tokens:
        return known
    picked: list[str] = []
    for raw in tokens:
        for token in str(raw).split(","):
            token = token.strip()
            if not token:
                continue
            low = token.lower()
            if low in ("all", "*"):
                picked.extend(known)
            elif low.startswith("part:"):
                want = token.split(":", 1)[1].upper()
                picked.extend(n for n in known if labs[n]["part"] == want)
            elif low in ("beginner", "beginner+", "intermediate", "advanced", "hero"):
                picked.extend(n for n in known if labs[n]["level"].lower() == low)
            elif "-" in token and not token.startswith("-"):
                lo, hi = token.split("-", 1)
                try:
                    a, b = int(lo), int(hi)
                except ValueError:
                    raise SystemExit(f"cannot read lab range: {token!r}")
                picked.extend(n for n in known if a <= int(n) <= b)
            else:
                try:
                    key = f"{int(token):02d}"
                except ValueError:
                    raise SystemExit(f"cannot read lab selector: {token!r}")
                if key not in labs:
                    raise SystemExit(f"no such lab: {token} (labs are 00-33)")
                picked.append(key)
    seen, out = set(), []
    for n in picked:
        if n not in seen:
            seen.add(n)
            out.append(n)
    return out


# --------------------------------------------------------------------------
# environment probes
# --------------------------------------------------------------------------


def _probe(code: str) -> tuple[bool, str]:
    """Ask a fresh interpreter a yes/no question about its own environment.

    A subprocess rather than an import: several of these probes would otherwise
    pull heavyweight frameworks into the runner's own process.
    """
    proc = subprocess.run([sys.executable, "-c", code], text=True, capture_output=True)
    lines = (proc.stdout or proc.stderr or "").strip().splitlines()
    return proc.returncode == 0, lines[-1] if lines else ""


class Environment:
    """What is available right now, computed once and reused by every command."""

    def __init__(self) -> None:
        self.config = {}
        if CONFIG_PATH.exists():
            try:
                self.config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                pass
        self.checks: dict[str, tuple[bool, str]] = {}
        self._compute()

    def _compute(self) -> None:
        self.checks["python"] = (True, f"{sys.version.split()[0]} at {sys.executable}")

        self.checks["venv"] = (
            VENV_PY.exists(),
            f"{VENV_PY}" if VENV_PY.exists() else "not created - run: python tools/bootstrap.py",
        )

        ok, out = _probe("import nornyx;print(nornyx.__version__, nornyx.__file__)")
        self.checks["nornyx"] = (ok, out if ok else "not importable")
        self.nornyx_version = out.split()[0] if ok and out else None

        from course_common import nornyx_argv  # local import: needs sys.path set up

        proc = subprocess.run([*nornyx_argv(), "--version"], text=True, capture_output=True)
        cli_ok = proc.returncode == 0
        self.checks["nornyx cli"] = (
            cli_ok,
            (proc.stdout or proc.stderr).strip() if cli_ok else "cannot run the nornyx CLI",
        )

        ok, out = _probe("import nornyx.agentic as a;print(getattr(a,'__version__','present'))")
        self.checks["agentic spi"] = (ok, out if ok else "nornyx.agentic not importable")

        ok, out = _probe("import nornyx_agentic_adapters as a;print(getattr(a,'__version__','present'))")
        self.checks["adapters"] = (ok, out if ok else "nornyx-agentic-adapters not installed")

        for name in ("crewai", "langgraph"):
            ok, out = _probe(f"import importlib.metadata as m;print(m.version({name!r}))")
            self.checks[name] = (ok, out if ok else "not installed")

        try:
            from course_common import source_repo

            repo = source_repo()
            self.checks["source repo"] = (True, str(repo))
            self.source_repo = repo
        except Exception as exc:
            self.checks["source repo"] = (False, str(exc).splitlines()[0])
            self.source_repo = None

        fixture = None
        if self.source_repo:
            fixture = self.source_repo / "examples/agentic_network_support/support_network.nyx"
        self.checks["canonical fixture"] = (
            bool(fixture and fixture.exists()),
            str(fixture) if fixture and fixture.exists() else "support_network.nyx not found",
        )

    def has(self, capability: str) -> bool:
        return {
            "cli": self.checks["nornyx cli"][0],
            "spi": self.checks["agentic spi"][0],
            "adapters": self.checks["adapters"][0],
            "crewai": self.checks["crewai"][0],
            "langgraph": self.checks["langgraph"][0],
            "source_repo": self.checks["source repo"][0] and self.checks["canonical fixture"][0],
        }.get(capability, True)

    def missing_for(self, lab: dict) -> list[str]:
        return [cap for cap in lab.get("requires", []) if not self.has(cap)]

    @property
    def ready(self) -> bool:
        return all(ok for ok, _ in self.checks.values())


# --------------------------------------------------------------------------
# theory rendering
# --------------------------------------------------------------------------

LEVEL_STYLE = {
    "Beginner": "green", "Beginner+": "green", "Intermediate": "yellow",
    "Advanced": "magenta", "Hero": "bred",
}

STANDARD_LABEL = {
    "eu_ai_act": "EU AI Act", "nist": "NIST AI RMF",
    "iso42001": "ISO/IEC 42001", "owasp": "OWASP LLM Top 10",
}


def theory_lines(num: str, lab: dict, w: int, *, full: bool = True) -> list[str]:
    """Render one lab's theory into plain lines of width <= w."""
    L: list[str] = []
    add = L.append

    L += [R.c("bcyan", line) for line in R.wrap(lab["idea"], w)]
    add("")
    L += R.kv("QUESTION", lab["question"], w, style="byellow")
    L += R.kv("ANSWER", lab["answer"], w, style="bgreen")
    add("")

    add(R.c("bold", "How it works"))
    L += R.bullets(lab["mechanism"], w, marker=R.G["dot"], style="cyan")
    add("")

    add(R.c("bold", "What to watch for"))
    L += R.wrap(lab["observe"], w, indent="  ")
    add("")

    add(R.c("bold", "Nornyx does") + R.c("dim", "   (design-time and decision surfaces)"))
    L += R.bullets(lab["boundary"]["nornyx"], w, marker="+", style="green")
    add(R.c("bold", "You do") + R.c("dim", "        (application, PEP, framework, human)"))
    L += R.bullets(lab["boundary"]["you"], w, marker="!", style="yellow")
    add("")

    add(R.c("bred", "Do not overclaim"))
    L += R.wrap(lab["limit"], w, indent="  ")

    if not full:
        return L

    if lab.get("standards"):
        add("")
        add(R.c("bold", "Where this lands in the frameworks"))
        for key, text in lab["standards"].items():
            label = STANDARD_LABEL.get(key, key)
            chunk = R.wrap(f"{label}: {text}", w - 2, indent="  ")
            L += [R.c("dim", line) for line in chunk]

    if lab.get("experiments"):
        add("")
        add(R.c("bold", "Break it yourself"))
        L += R.bullets(lab["experiments"], w, marker=R.G["arrow"], style="magenta")

    if lab.get("knowledge_check"):
        add("")
        add(R.c("bold", "Knowledge check"))
        for i, q in enumerate(lab["knowledge_check"], 1):
            chunk = R.wrap(q, w - 4)
            L.append(R.c("dim", f"  {i}. ") + chunk[0])
            L += ["     " + line for line in chunk[1:]]
    return L


def lab_header(num: str, lab: dict, w: int) -> list[str]:
    level = lab["level"]
    tag = R.c(LEVEL_STYLE.get(level, "white"), level.upper())
    title = R.c("bold", f"LAB {num}") + R.c("dim", f"  part {lab['part']}  ") + tag
    return [
        R.rule(w, style="dim"),
        title,
        R.c("bold", lab["title"]),
        R.c("dim", f"{lab['dir']}/{lab['script']}"),
        R.rule(w, style="dim"),
    ]


# --------------------------------------------------------------------------
# failure diagnosis
# --------------------------------------------------------------------------

DIAGNOSES = [
    ("No pinned Nornyx source checkout",
     "The advanced labs read canonical fixtures from the pinned repository.",
     "python tools/bootstrap.py"),
    ("NORNYX_SOURCE_REPO is not a Nornyx checkout",
     "The configured source path is not a Nornyx repository.",
     "python tools/bootstrap.py"),
    ("invalid choice: 'agentic-network'",
     "The nornyx CLI on this interpreter is older than 1.11.0.",
     "python tools/bootstrap.py --recreate"),
    ("ModuleNotFoundError: No module named 'nornyx.agentic'",
     "The installed Nornyx predates the agentic SPI.",
     "python tools/bootstrap.py --recreate"),
    ("No module named 'crewai'",
     "CrewAI is not installed in this environment.",
     "python tools/bootstrap.py"),
    ("No module named 'langgraph'",
     "LangGraph is not installed in this environment.",
     "python tools/bootstrap.py"),
    ("No module named 'nornyx_agentic_adapters'",
     "The adapter package is not installed.",
     "python tools/bootstrap.py"),
    ("AssertionError",
     "An acceptance criterion failed: the lab ran but did not observe what it teaches.",
     "Re-read the theory panel above, then compare it with the output."),
    ("CommandFailed",
     "A Nornyx CLI call exited with an unexpected status. The command and both "
     "streams are printed above.",
     ""),
]


def diagnose(output: str) -> tuple[str, str] | None:
    for needle, explanation, fix in DIAGNOSES:
        if needle in output:
            return explanation, fix
    return None


# --------------------------------------------------------------------------
# running
# --------------------------------------------------------------------------


class Result:
    def __init__(self, num: str, status: str, seconds: float, output: str = "", reason: str = ""):
        self.num, self.status, self.seconds = num, status, seconds
        self.output, self.reason = output, reason

    @property
    def glyph(self) -> str:
        return {"pass": R.c("bgreen", R.G["check"]),
                "fail": R.c("bred", R.G["cross"]),
                "skip": R.c("yellow", R.G["skip"])}[self.status]


def _execute(script: Path, args, echo: bool) -> tuple[int, list[str]]:
    """Run a lab script, returning its exit code and captured output."""
    captured: list[str] = []
    proc = subprocess.Popen(
        [sys.executable, str(script)],
        cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        bufsize=1,
    )
    assert proc.stdout is not None
    try:
        for line in proc.stdout:
            captured.append(line.rstrip("\n"))
            if echo:
                print("  " + line.rstrip("\n"))
        return proc.wait(timeout=args.timeout), captured
    except subprocess.TimeoutExpired:
        proc.kill()
        captured.append(f"TIMEOUT after {args.timeout}s")
        return -1, captured


def run_split(num: str, lab: dict, args) -> Result:
    """Theory literally beside the run, in two columns on a wide terminal.

    The lab has to finish before anything is drawn, so this trades live output
    for the side-by-side reading the course is designed around.
    """
    total = R.term_width() - 4
    lw = min(72, (total - 3) // 2)
    rw = total - lw - 3

    print()
    for line in lab_header(num, lab, total):
        print(line)
    print()

    started = time.time()
    code, captured = _execute(lab_script(lab), args, echo=False)
    elapsed = time.time() - started

    left = theory_lines(num, lab, lw, full=not args.brief)
    right: list[str] = [R.rule(rw, "RUN", style="bcyan")]
    for line in captured:
        right += R.wrap(line, rw, indent="")
    right.append(R.rule(rw, style="dim"))
    right.append(
        R.c("bgreen", f"{R.G['check']} PASS") if code == 0
        else R.c("bred", f"{R.G['cross']} FAIL  exit {code}")
    )
    right.append(R.c("dim", f"{elapsed:.1f}s"))

    for line in R.columns(left, right, lw):
        print(line.rstrip())
    print()
    return Result(num, "pass" if code == 0 else "fail", elapsed, "\n".join(captured))


def run_one(num: str, lab: dict, env: Environment, args) -> Result:
    w = R.width()
    script = lab_script(lab)

    missing = env.missing_for(lab)
    runnable = not (missing or args.theory_only)

    if runnable and getattr(args, "split", False) and R.term_width() >= 150:
        return run_split(num, lab, args)

    if not args.no_theory:
        for line in lab_header(num, lab, w):
            print(line)
        print()
        for line in theory_lines(num, lab, w, full=not args.brief):
            print(line)
        print()
    else:
        for line in lab_header(num, lab, w):
            print(line)

    if args.theory_only:
        return Result(num, "skip", 0.0, reason="theory only")

    if missing:
        reason = "needs " + ", ".join(missing)
        print(R.c("yellow", f"{R.G['skip']} skipped - {reason}"))
        print(R.c("dim", "  fix with: python tools/bootstrap.py"))
        print()
        return Result(num, "skip", 0.0, reason=reason)

    print(R.rule(w, "RUN", style="bcyan"))
    started = time.time()
    code, captured = _execute(script, args, echo=not args.quiet)
    elapsed = time.time() - started
    output = "\n".join(captured)

    print(R.rule(w, style="dim"))
    if code == 0:
        print(R.c("bgreen", f"{R.G['check']} PASS") + R.c("dim", f"   {elapsed:.1f}s"))
        answer = next((l for l in reversed(captured) if l.startswith("ANSWER:")), "")
        if answer and args.quiet:
            print(R.c("dim", "  " + answer))
        print()
        return Result(num, "pass", elapsed, output)

    if args.quiet and captured:
        print(R.c("dim", "  last lines of output:"))
        for line in captured[-12:]:
            print(R.c("dim", "    " + line))
    print(R.c("bred", f"{R.G['cross']} FAIL") + R.c("dim", f"   exit {code}   {elapsed:.1f}s"))
    hint = diagnose(output)
    if hint:
        explanation, fix = hint
        for line in R.wrap(explanation, w - 4, indent="  "):
            print(R.c("yellow", line))
        if fix:
            print(R.c("bcyan", f"  {fix}"))
    print()
    return Result(num, "fail", elapsed, output)


# --------------------------------------------------------------------------
# commands
# --------------------------------------------------------------------------


def cmd_list(course: dict, args) -> int:
    labs, parts = course["labs"], course["parts"]
    w = R.width()
    meta = course["course"]
    print()
    print(R.c("bold", meta["title"]))
    print(R.c("dim", meta["subtitle"]))
    print(R.c("dim", f"pinned to {meta['baseline']['repository']} @ "
                     f"{meta['baseline']['commit'][:12]} - core {meta['baseline']['nornyx_core']}, "
                     f"SPI {meta['baseline']['agentic_spi']}"))
    print()

    selected = set(parse_selection(args.select or [], labs))
    for pnum, part in parts.items():
        rows = [n for n in part["labs"] if n in selected]
        if not rows:
            continue
        print(R.rule(w, f"PART {pnum}  {part['title']}", style="bcyan"))
        for n in rows:
            lab = labs[n]
            level = R.c(LEVEL_STYLE.get(lab["level"], "white"), lab["level"].ljust(13))
            # Flag only what needs more than the CLI: fixtures or a framework.
            heavy = set(lab.get("requires", [])) - {"cli"}
            marker = R.c("dim", " *") if heavy else "  "
            title = lab["title"]
            room = w - 24
            if len(title) > room:
                title = title[: room - 1] + "…" if R.UNI else title[: room - 3] + "..."
            print(f"  {R.c('bold', n)}  {level} {title}{marker}")
        print()
    print(R.c("dim", f"  * needs the pinned source checkout or a framework - run "
                     f"`python labs.py doctor`"))
    print()
    print(R.c("bold", "Next:"))
    print(R.c("bcyan", "  python labs.py run 00") + R.c("dim", "        theory, then the lab"))
    print(R.c("bcyan", "  python labs.py theory 22") + R.c("dim", "     read without running"))
    print(R.c("bcyan", "  python labs.py run part:IV") + R.c("dim", "   a whole part"))
    print(R.c("bcyan", "  python labs.py run all") + R.c("dim", "       the whole course + report"))
    print()
    return 0


def cmd_theory(course: dict, args) -> int:
    labs = course["labs"]
    w = R.width()
    for num in parse_selection(args.select, labs):
        lab = labs[num]
        for line in lab_header(num, lab, w):
            print(line)
        print()
        for line in theory_lines(num, lab, w, full=not args.brief):
            print(line)
        print()
    return 0


def cmd_doctor(course: dict, args) -> int:
    env = Environment()
    w = R.width()
    print()
    print(R.rule(w, "ENVIRONMENT", style="bcyan"))
    for name, (ok, detail) in env.checks.items():
        mark = R.c("bgreen", R.G["check"]) if ok else R.c("bred", R.G["cross"])
        print(f"  {mark} {R.c('bold', name.ljust(18))} {R.c('dim', detail)}")

    want = course["course"]["baseline"]
    print()
    print(R.rule(w, "PINNED BASELINE", style="dim"))
    actual = env.nornyx_version
    match = actual == want["nornyx_core"]
    mark = R.c("bgreen", R.G["check"]) if match else R.c("byellow", "!")
    print(f"  {mark} nornyx core        want {want['nornyx_core']}, have {actual or 'nothing'}")
    for name in ("crewai", "langgraph"):
        have = env.checks[name][1] if env.checks[name][0] else None
        good = have == want[name]
        mark = R.c("bgreen", R.G["check"]) if good else R.c("byellow", "!")
        print(f"  {mark} {name.ljust(18)} want {want[name]}, have {have or 'nothing'}")

    for label, module, cmd in (
        ("gui (optional)", "jupyterlab", "python labs.py gui"),
        ("marimo (optional)", "marimo", "python labs.py marimo"),
    ):
        ok, ver = _probe(f"import importlib.metadata as m;print(m.version({module!r}))")
        mark = R.c("bgreen", R.G["check"]) if ok else R.c("dim", R.G["skip"])
        detail = f"{module} {ver}" if ok else f"not installed - `{cmd}` installs it on first use"
        print(f"  {mark} {R.c('bold', label.ljust(18))} {R.c('dim', detail)}")

    labs = course["labs"]
    blocked = {n: env.missing_for(lab) for n, lab in labs.items()}
    blocked = {n: v for n, v in blocked.items() if v}
    print()
    if blocked:
        print(R.rule(w, "LABS THAT CANNOT RUN YET", style="byellow"))
        for n, missing in sorted(blocked.items()):
            print(f"  {R.c('bold', n)}  {labs[n]['title'][:48]:50} {R.c('dim', 'needs ' + ', '.join(missing))}")
        print()
        print(R.c("bcyan", "  python tools/bootstrap.py") + R.c("dim", "   installs everything above"))
    else:
        print(R.c("bgreen", f"  {R.G['check']} all {len(labs)} labs can run"))
    print()
    return 0 if not blocked else 1


def write_report(course: dict, results: list[Result], started: float) -> Path:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    labs = course["labs"]
    payload = {
        "course": course["course"]["title"],
        "baseline": course["course"]["baseline"],
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(started)),
        "duration_seconds": round(time.time() - started, 2),
        "totals": {
            "pass": sum(1 for r in results if r.status == "pass"),
            "fail": sum(1 for r in results if r.status == "fail"),
            "skip": sum(1 for r in results if r.status == "skip"),
        },
        "labs": [
            {
                "lab": r.num,
                "title": labs[r.num]["title"],
                "level": labs[r.num]["level"],
                "part": labs[r.num]["part"],
                "status": r.status,
                "seconds": round(r.seconds, 2),
                "reason": r.reason,
            }
            for r in results
        ],
    }
    path = REPORT_DIR / "run_report.json"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    md = [f"# Lab run report", "",
          f"- baseline commit: `{payload['baseline']['commit']}`",
          f"- nornyx core: `{payload['baseline']['nornyx_core']}`",
          f"- started: {payload['started_at']}",
          f"- duration: {payload['duration_seconds']}s",
          f"- pass **{payload['totals']['pass']}**, "
          f"fail **{payload['totals']['fail']}**, skip **{payload['totals']['skip']}**",
          "", "| Lab | Level | Title | Status | Seconds |", "|---|---|---|---|---|"]
    for row in payload["labs"]:
        note = f" ({row['reason']})" if row["reason"] else ""
        md.append(f"| {row['lab']} | {row['level']} | {row['title']} | "
                  f"{row['status']}{note} | {row['seconds']} |")
    md.append("")
    md.append("This report records that the labs ran and what they observed. It is not "
              "an attestation that any runtime told the truth - see the assurance matrix "
              "in `THEORY.md`.")
    (REPORT_DIR / "run_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return path


def cmd_run(course: dict, args) -> int:
    labs = course["labs"]
    selection = parse_selection(args.select or ["all"], labs)
    env = Environment()
    w = R.width()
    started = time.time()

    if len(selection) > 1:
        print()
        print(R.rule(w, f"RUNNING {len(selection)} LABS", style="bcyan"))

    results = [run_one(n, labs[n], env, args) for n in selection]

    if len(selection) == 1:
        return 0 if results[0].status != "fail" else 1

    print(R.rule(w, "SUMMARY", style="bcyan"))
    for r in results:
        note = R.c("dim", f"  {r.reason}") if r.reason else ""
        print(f"  {r.glyph} {R.c('bold', r.num)}  {labs[r.num]['title'][:52]:54}"
              f"{R.c('dim', f'{r.seconds:5.1f}s')}{note}")
    passed = sum(1 for r in results if r.status == "pass")
    failed = sum(1 for r in results if r.status == "fail")
    skipped = sum(1 for r in results if r.status == "skip")
    print()
    line = (R.c("bgreen", f"{passed} passed")
            + (R.c("bred", f"   {failed} failed") if failed else "")
            + (R.c("yellow", f"   {skipped} skipped") if skipped else ""))
    print("  " + line + R.c("dim", f"   in {time.time() - started:.1f}s"))

    path = write_report(course, results, started)
    print(R.c("dim", f"  report: {path.relative_to(ROOT)} (+ .md)"))
    print()
    return 1 if failed else 0


def _report_generation(written: list[str], skipped: list[str], what: str) -> None:
    if written:
        print(R.c("bgreen", f"{R.G['check']} wrote {len(written)} {what}"))
        for p in written[:6]:
            print(R.c("dim", f"    {p}"))
        if len(written) > 6:
            print(R.c("dim", f"    ... and {len(written) - 6} more"))
    if skipped:
        print(R.c("dim", f"  kept {len(skipped)} existing - they are your workspaces. "
                         f"Use --force to overwrite them."))


def cmd_notebooks(course: dict, args) -> int:
    from notebooks_build import build_marimo_notebooks, build_notebooks

    written, skipped = build_notebooks(course, ROOT, force=args.force)
    _report_generation(written, skipped, "Jupyter notebook(s)")

    # The marimo edition needs marimo's converter; generate it when available
    # rather than failing a Jupyter-only environment.
    have_marimo = subprocess.run(
        [sys.executable, "-c", "import marimo"], capture_output=True
    ).returncode == 0
    if have_marimo:
        mo_written, mo_skipped = build_marimo_notebooks(course, ROOT, force=args.force)
        _report_generation(mo_written, mo_skipped, "marimo notebook(s)")
    else:
        print(R.c("dim", "  marimo not installed - skipped the marimo edition "
                         "(`python labs.py marimo` sets it up)"))
    return 0


def _ensure_jupyter() -> bool:
    probe = subprocess.run([sys.executable, "-c", "import jupyterlab"], capture_output=True)
    if probe.returncode == 0:
        return True
    print(R.c("byellow", "JupyterLab is not installed in the course environment yet."))
    print(R.c("dim", "  installing jupyterlab + ipykernel (one time, a minute or two)..."))
    install = subprocess.run(
        [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-q",
         "jupyterlab", "ipykernel", "nbclient"],
    )
    if install.returncode != 0:
        print(R.c("bred", "  install failed - run it manually:"))
        print(R.c("bcyan", f"  {sys.executable} -m pip install jupyterlab"))
        return False
    return True


def cmd_gui(course: dict, args) -> int:
    """Generate any missing notebooks, then launch JupyterLab on the course."""
    if not _ensure_jupyter():
        return 1
    from notebooks_build import build_notebooks

    written, _ = build_notebooks(course, ROOT, force=False)
    if written:
        print(R.c("bgreen", f"{R.G['check']} generated {len(written)} notebook(s)"))

    labs = course["labs"]
    if args.select:
        picked = parse_selection(args.select, labs)
        num = picked[0]
        target = ROOT / labs[num]["dir"] / f"lab{num}.ipynb"
    else:
        target = ROOT / "START_HERE.ipynb"

    rel = target.relative_to(ROOT).as_posix()
    print(R.c("bold", f"\nLaunching JupyterLab at {rel}"))
    print(R.c("dim", "  the browser opens by itself; stop the server with Ctrl+C"))
    print(R.c("dim", "  prefer reactive notebooks? try: python labs.py marimo\n"))
    return subprocess.run(
        [sys.executable, "-m", "jupyterlab", rel], cwd=str(ROOT)
    ).returncode


def _ensure_marimo() -> bool:
    probe = subprocess.run([sys.executable, "-c", "import marimo"], capture_output=True)
    if probe.returncode == 0:
        return True
    print(R.c("byellow", "marimo is not installed in the course environment yet."))
    print(R.c("dim", "  installing marimo (one time, well under a minute)..."))
    install = subprocess.run(
        [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-q", "marimo"],
    )
    if install.returncode != 0:
        print(R.c("bred", "  install failed - run it manually:"))
        print(R.c("bcyan", f"  {sys.executable} -m pip install marimo"))
        return False
    return True


def cmd_marimo(course: dict, args) -> int:
    """Generate any missing marimo notebooks, then launch the marimo editor."""
    if not _ensure_marimo():
        return 1
    from notebooks_build import build_marimo_notebooks

    written, _ = build_marimo_notebooks(course, ROOT, force=False)
    if written:
        print(R.c("bgreen", f"{R.G['check']} generated {len(written)} marimo notebook(s)"))

    labs = course["labs"]
    if args.select:
        picked = parse_selection(args.select, labs)
        num = picked[0]
        target = (ROOT / labs[num]["dir"] / f"lab{num}_mo.py").relative_to(ROOT).as_posix()
    else:
        target = "START_HERE_MO.py"

    print(R.c("bold", f"\nLaunching marimo at {target}"))
    print(R.c("dim", "  reactive edition: edit a cell and its dependents re-run themselves"))
    print(R.c("dim", "  the browser opens by itself; stop the server with Ctrl+C\n"))
    return subprocess.run(
        [sys.executable, "-m", "marimo", "edit", target], cwd=str(ROOT)
    ).returncode


def cmd_docs(course: dict, args) -> int:
    from docs_build import build_docs

    written, drifted = build_docs(course, ROOT, check_only=args.check)
    if args.check:
        if drifted:
            print(R.c("bred", f"{R.G['cross']} {len(drifted)} generated page(s) differ from theory/course.yaml:"))
            for p in drifted:
                print(R.c("dim", f"    {p}"))
            print(R.c("bcyan", "  python labs.py docs") + R.c("dim", "   regenerates them"))
            return 1
        print(R.c("bgreen", f"{R.G['check']} all {len(written)} generated pages match theory/course.yaml"))
        return 0
    print(R.c("bgreen", f"{R.G['check']} generated {len(written)} pages from theory/course.yaml"))
    for p in written[:6]:
        print(R.c("dim", f"    {p}"))
    if len(written) > 6:
        print(R.c("dim", f"    ... and {len(written) - 6} more"))
    return 0


# --------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="labs",
        description="Run the Nornyx code-first labs with their theory beside them.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "selectors:\n"
            "  00 07 33        individual labs\n"
            "  17-25           a range\n"
            "  part:IV         a whole part\n"
            "  hero            everything at one level\n"
            "  all             all 34 labs\n"
        ),
    )
    sub = p.add_subparsers(dest="command")

    def add_common(sp):
        sp.add_argument("--brief", action="store_true",
                        help="theory without standards, experiments, or knowledge check")

    lp = sub.add_parser("list", help="show the course map")
    lp.add_argument("select", nargs="*", help="optional selector to filter the map")

    tp = sub.add_parser("theory", help="print a lab's theory without running it")
    tp.add_argument("select", nargs="+")
    add_common(tp)

    rp = sub.add_parser("run", help="run labs with their theory")
    rp.add_argument("select", nargs="*", default=["all"])
    add_common(rp)
    rp.add_argument("--no-theory", action="store_true", help="output only")
    rp.add_argument("--theory-only", action="store_true", help="do not execute anything")
    rp.add_argument("--split", action="store_true",
                    help="theory and output in two columns (needs a terminal >= 150 columns; "
                         "buffers the run instead of streaming it)")
    rp.add_argument("-q", "--quiet", action="store_true",
                    help="hide lab output unless it fails")
    rp.add_argument("--timeout", type=int, default=600, metavar="S",
                    help="per-lab timeout in seconds (default 600)")

    sub.add_parser("doctor", help="check the environment and report what cannot run")

    dp = sub.add_parser("docs", help="regenerate markdown pages from theory/course.yaml")
    dp.add_argument("--check", action="store_true",
                    help="fail if a generated page has drifted (use this in CI)")

    np_ = sub.add_parser("notebooks", help="generate the interactive lab notebooks")
    np_.add_argument("--force", action="store_true",
                     help="overwrite existing notebooks, discarding your edits")

    gp = sub.add_parser("gui", help="open the course in JupyterLab (installs it on first use)")
    gp.add_argument("select", nargs="*",
                    help="optional lab to open directly, e.g. `gui 07` (default: the index)")

    mp = sub.add_parser("marimo",
                        help="open the reactive marimo edition (installs marimo on first use)")
    mp.add_argument("select", nargs="*",
                    help="optional lab to open directly, e.g. `marimo 07` (default: the index)")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    course = load_course()

    if args.command in (None, "list"):
        if args.command is None:
            args = parser.parse_args(["list"])
        return cmd_list(course, args)
    if args.command == "theory":
        return cmd_theory(course, args)
    if args.command == "run":
        return cmd_run(course, args)
    if args.command == "doctor":
        return cmd_doctor(course, args)
    if args.command == "docs":
        return cmd_docs(course, args)
    if args.command == "notebooks":
        return cmd_notebooks(course, args)
    if args.command == "gui":
        return cmd_gui(course, args)
    if args.command == "marimo":
        return cmd_marimo(course, args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\ninterrupted")
        raise SystemExit(130)
