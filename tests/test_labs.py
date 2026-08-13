"""Every lab is a test case.

    .venv/Scripts/python -m pytest tests -v

A lab passes when its script exits zero, which means every acceptance criterion
inside it held. Labs whose prerequisites are missing are skipped with the reason
rather than reported as failures - a missing framework is an environment fact,
not a broken lesson.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import labs as runner  # noqa: E402

COURSE = runner.load_course()
LABS = COURSE["labs"]
ENV = runner.Environment()


def _id(num: str) -> str:
    return f"lab{num}-{LABS[num]['title'][:40].replace(' ', '_')}"


@pytest.mark.parametrize("num", sorted(LABS), ids=[_id(n) for n in sorted(LABS)])
def test_lab(num: str) -> None:
    lab = LABS[num]
    missing = ENV.missing_for(lab)
    if missing:
        pytest.skip("environment is missing: " + ", ".join(missing))

    script = ROOT / lab["dir"] / lab["script"]
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(ROOT), text=True, capture_output=True, timeout=600,
    )
    if proc.returncode != 0:
        hint = runner.diagnose(proc.stdout + proc.stderr)
        detail = f"\n\nlikely cause: {hint[0]}\nfix: {hint[1]}" if hint else ""
        pytest.fail(
            f"lab {num} ({lab['title']}) exited {proc.returncode}{detail}\n\n"
            f"--- stdout ---\n{proc.stdout[-4000:]}\n--- stderr ---\n{proc.stderr[-4000:]}"
        )


def test_generated_docs_are_current() -> None:
    """The course's own drift gate - the lesson from Lab 02, applied here."""
    from docs_build import build_docs

    _, drifted = build_docs(COURSE, ROOT, check_only=True)
    assert not drifted, (
        "generated pages differ from theory/course.yaml: "
        + ", ".join(drifted)
        + "\nrun: python labs.py docs"
    )


def test_notebooks_generate_and_validate(tmp_path: Path) -> None:
    """Every lab converts to a structurally valid notebook with runnable cells."""
    from notebooks_build import build_lab_notebook, build_index_notebook, course_ref

    nbformat = pytest.importorskip("nbformat")
    course_ref[0] = COURSE
    for num, lab in COURSE["labs"].items():
        nb = build_lab_notebook(num, lab, ROOT)
        nbformat.validate(nbformat.from_dict(nb))
        code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
        assert len(code_cells) >= 3, f"lab {num}: too few code cells"
        joined = "\n".join("".join(c["source"]) for c in code_cells)
        assert "__file__" not in joined, f"lab {num}: __file__ leaked into a notebook cell"
        assert "def main(" not in joined, f"lab {num}: main() wrapper leaked into a notebook"
    nbformat.validate(nbformat.from_dict(build_index_notebook(COURSE)))


def _cell_definitions(code: str) -> set[str]:
    """Top-level names a cell defines - marimo's unit of dataflow."""
    import ast

    names: set[str] = set()

    def target(t: "ast.expr") -> None:
        if isinstance(t, ast.Name):
            names.add(t.id)
        elif isinstance(t, (ast.Tuple, ast.List)):
            for e in t.elts:
                target(e)

    def visit(node: "ast.stmt") -> None:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                target(t)
        elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
            target(node.target)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                names.add((a.asname or a.name).split(".")[0])
        elif isinstance(node, (ast.For, ast.AsyncFor)):
            target(node.target)
        for sub in ast.iter_child_nodes(node):
            if isinstance(sub, ast.stmt):
                visit(sub)
        for sub in ast.walk(node):
            if isinstance(sub, ast.NamedExpr):
                target(sub.target)

    for stmt in ast.parse(code).body:
        visit(stmt)
    return names


def test_no_cross_cell_redefinitions() -> None:
    """The marimo edition requires each name to be defined in exactly one cell.

    This is also just good teaching code: rebinding a name between Variant A
    and Variant B hides which ledger a closure records into. Keep definitions
    unique across `# %%` seams.
    """
    from notebooks_build import script_cells

    offences: list[str] = []
    for num, lab in sorted(COURSE["labs"].items()):
        seen: dict[str, int] = {}
        cells = script_cells(ROOT / lab["dir"] / lab["script"], lab["dir"])
        for idx, (_title, code) in enumerate(cells):
            for name in _cell_definitions(code):
                if name in seen and seen[name] != idx:
                    offences.append(
                        f"lab {num}: {name!r} defined in cells {seen[name]} and {idx}"
                    )
                seen.setdefault(name, idx)
    assert not offences, "cross-cell redefinitions break the marimo edition:\n" + "\n".join(offences)


def test_marimo_notebooks_convert(tmp_path: Path) -> None:
    """Representative labs convert to valid marimo notebooks."""
    pytest.importorskip("marimo")
    from notebooks_build import _marimo_convert, build_lab_notebook, course_ref

    course_ref[0] = COURSE
    # 00: module-level contract + helper; 11: multi-line string inside main();
    # 26: classes, env setup, and the heaviest prelude.
    for num in ("00", "11", "26"):
        lab = COURSE["labs"][num]
        out = tmp_path / f"lab{num}_mo.py"
        _marimo_convert(build_lab_notebook(num, lab, ROOT, flavor="marimo"), out, tmp_path)
        source = out.read_text(encoding="utf-8")
        compile(source, str(out), "exec")
        assert "app = marimo.App" in source
