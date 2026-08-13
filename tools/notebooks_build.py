"""Generate the interactive editions of every lab: Jupyter and marimo.

Each ``lab_NN_*/labNN.ipynb`` (Jupyter) interleaves the theory from
``theory/course.yaml`` with the lab's own code, split into runnable cells at the
``# %%`` seam markers inside ``run_labNN.py``. The script stays the single
source of the code - the generator unwraps ``main()``, drops the script-only
plumbing, and rewrites the few ``__file__`` idioms notebooks cannot use.

Each ``lab_NN_*/labNN_mo.py`` (marimo) is derived from the same pristine
in-memory notebook via ``marimo convert``, so both editions always agree. The
marimo edition is the reactive one: cells form a dataflow graph, editing a cell
re-runs its dependents automatically, and out-of-order hidden state - the
classic notebook trap - cannot exist. That constraint is why the lab scripts
define every name in exactly one cell.

Policy: generated notebooks are *user workspaces*. Once generated, they are
yours to edit, break, and re-run - so regeneration skips existing files unless
``--force``. The scripts and ``theory/course.yaml`` remain the governed
sources; the CLI runner and pytest keep exercising them unchanged.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

BANNER_MD = (
    "*Generated from `theory/course.yaml` and `{script}` by `python labs.py notebooks`. "
    "This copy is yours: edit any cell and re-run it. To start over, delete the file and "
    "run `python labs.py notebooks` again.*"
)

STANDARD_LABEL = {
    "eu_ai_act": "EU AI Act", "nist": "NIST AI RMF",
    "iso42001": "ISO/IEC 42001", "owasp": "OWASP LLM Top 10",
}

LEVEL_BADGE = {
    "Beginner": "🟢", "Beginner+": "🟢", "Intermediate": "🟡",
    "Advanced": "🟣", "Hero": "🔴",
}


# --------------------------------------------------------------------------
# script -> code cells
# --------------------------------------------------------------------------


def _strip_script_plumbing(source: str) -> str:
    """Remove the bits that only make sense when the file runs as a script."""
    lines = source.splitlines()
    out: list[str] = []
    skip = 0
    for line in lines:
        if skip:
            skip -= 1
            continue
        if line.startswith("from pathlib import Path as _BootstrapPath"):
            skip = 2  # the import sys + path.insert lines that follow
            continue
        if line.startswith("from __future__ import"):
            # Harmless at notebook runtime on 3.10+; must not appear mid-cell.
            continue
        out.append(line)
    return "\n".join(out)


def _string_continuation_lines(source: str) -> set[int]:
    """1-based line numbers that are *inside* a multi-line string literal.

    Those lines carry the string's own content - dedenting or truncating on
    them corrupts the program (lab 11's inline workspace manifest is exactly
    this shape). The first line of the literal is ordinary code and excluded.
    """
    import io
    import tokenize

    inside: set[int] = set()
    try:
        for tok in tokenize.generate_tokens(io.StringIO(source).readline):
            if tok.start[0] != tok.end[0] and tok.type in (
                tokenize.STRING, getattr(tokenize, "FSTRING_MIDDLE", tokenize.STRING),
            ):
                inside.update(range(tok.start[0] + 1, tok.end[0] + 1))
    except tokenize.TokenizeError:
        pass
    return inside


def _split_main(source: str) -> tuple[str, str]:
    """Return (prelude, dedented main body) - both without script plumbing."""
    import ast

    tree = ast.parse(source)
    main = next(
        n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main"
    )
    lines = source.splitlines()
    inside_string = _string_continuation_lines(source)

    prelude = "\n".join(lines[: main.lineno - 1])
    body_lines: list[str] = []
    # Start right after the def line, not at the first statement: the leading
    # `# %%` seam markers are comments, and ast would otherwise skip them.
    for lineno in range(main.lineno + 1, main.end_lineno + 1):
        line = lines[lineno - 1]
        if lineno in inside_string:
            body_lines.append(line)  # verbatim - it is string content
        elif line.startswith("    "):
            body_lines.append(line[4:])
        else:
            body_lines.append(line)
    return prelude.strip("\n"), "\n".join(body_lines).strip("\n")


def _rewrite_file_idioms(code: str) -> str:
    """Notebooks have no __file__; LAB_DIR/COURSE_ROOT come from the setup cell."""
    code = code.replace('Path(__file__).with_name("nornyx.nyx")', 'LAB_DIR / "nornyx.nyx"')
    code = code.replace("Path(__file__).parents[1]", "COURSE_ROOT")
    return code


def _split_on_markers(code: str) -> list[tuple[str, str]]:
    """Split a code block at `# %% title` lines -> [(title, chunk)]."""
    segments: list[tuple[str, str]] = []
    title = ""
    chunk: list[str] = []
    for line in code.splitlines():
        m = re.match(r"#\s*%%\s*(.*)$", line.strip())
        if m and not line.startswith((" ", "\t")):
            if chunk and "".join(chunk).strip():
                segments.append((title, "\n".join(chunk).strip("\n")))
            title, chunk = m.group(1).strip(), []
        else:
            chunk.append(line)
    if chunk and "".join(chunk).strip():
        segments.append((title, "\n".join(chunk).strip("\n")))
    return segments


def _setup_cell(lab_dir_name: str, prelude_first: str) -> str:
    bootstrap = (
        "# Setup - run me first.\n"
        "# Finds the course root (the folder holding course_common.py) so the shared\n"
        "# lab runtime imports, no matter where Jupyter was launched from.\n"
        "import sys\n"
        "from pathlib import Path\n"
        "\n"
        "COURSE_ROOT = next(\n"
        "    p for p in [Path.cwd(), *Path.cwd().parents] if (p / \"course_common.py\").exists()\n"
        ")\n"
        f"LAB_DIR = COURSE_ROOT / \"{lab_dir_name}\"\n"
        "sys.path.insert(0, str(COURSE_ROOT))\n"
    )
    if prelude_first.strip():
        bootstrap += "\n" + prelude_first.strip("\n") + "\n"
    return bootstrap.rstrip("\n")


def script_cells(script_path: Path, lab_dir_name: str) -> list[tuple[str, str]]:
    """Return [(markdown lead-in, code)] for the whole lab."""
    source = _rewrite_file_idioms(_strip_script_plumbing(script_path.read_text(encoding="utf-8")))
    prelude, body = _split_main(source)

    prelude_segments = _split_on_markers(prelude)
    cells: list[tuple[str, str]] = []

    # First prelude segment (imports) merges into the setup cell.
    first = prelude_segments[0][1] if prelude_segments and not prelude_segments[0][0] else ""
    rest = prelude_segments[1:] if first else prelude_segments
    cells.append(("", _setup_cell(lab_dir_name, first)))
    cells.extend(rest)
    cells.extend(_split_on_markers(body))
    return cells


# --------------------------------------------------------------------------
# theory -> markdown cells
# --------------------------------------------------------------------------


def _md_header(num: str, lab: dict) -> str:
    badge = LEVEL_BADGE.get(lab["level"], "")
    return (
        f"# Lab {num} · {lab['title']}\n"
        f"\n"
        f"**Part {lab['part']}** · {badge} **{lab['level']}** · proof: *{lab['proof']}*\n"
        f"\n"
        f"> **{lab['idea']}**\n"
        f"\n"
        f"**Question.** {lab['question']}\n"
        f"\n"
        f"**Answer.** {lab['answer']}\n"
        f"\n"
        + BANNER_MD.format(script=lab["script"])
    )


def _md_mechanism(lab: dict) -> str:
    bullets = "\n".join(f"- {m}" for m in lab["mechanism"])
    return f"## How it works\n\n{lab['nornyx_role']}\n\n{bullets}"


def _md_after_run(lab: dict) -> str:
    n_rows, y_rows = lab["boundary"]["nornyx"], lab["boundary"]["you"]
    rows = []
    for i in range(max(len(n_rows), len(y_rows))):
        left = n_rows[i] if i < len(n_rows) else ""
        right = y_rows[i] if i < len(y_rows) else ""
        rows.append(f"| {left} | {right} |")
    table = "| Nornyx Core / SPI does | You do |\n|---|---|\n" + "\n".join(rows)
    return (
        f"## What you just saw\n\n{lab['observe']}\n\n"
        f"### Assurance boundary\n\n{table}\n\n"
        f"**Do not overclaim.** {lab['limit']}"
    )


def _md_experiments(lab: dict) -> str:
    bullets = "\n".join(f"- {e}" for e in lab.get("experiments", []))
    return (
        "## Break it yourself\n\n"
        "This is the point of the notebook: change a cell above, re-run it, and watch the\n"
        "proof hold or fail. Good starting points:\n\n" + bullets
    )


def _md_closing(num: str, lab: dict, course: dict, flavor: str = "jupyter") -> str:
    parts = []
    if lab.get("standards"):
        lines = "\n".join(
            f"- **{STANDARD_LABEL.get(k, k)}** - {v}" for k, v in lab["standards"].items()
        )
        parts.append(f"## Where this lands in the frameworks\n\n{lines}")
    if lab.get("knowledge_check"):
        qs = "\n".join(f"{i}. {q}" for i, q in enumerate(lab["knowledge_check"], 1))
        parts.append(f"## Knowledge check\n\n{qs}")

    labs = course["labs"]
    order = sorted(labs)
    idx = order.index(num)
    nav = []
    if flavor == "marimo":
        # ?file= URLs are resolved against the marimo server's root, which the
        # launcher always sets to the course root - so links are root-relative.
        # The CLI fallback covers a server started from somewhere else.
        if idx > 0:
            p = order[idx - 1]
            nav.append(f"[⬅ Lab {p}](?file={labs[p]['dir']}/lab{p}_mo.py)")
        nav.append("[Course index](?file=START_HERE_MO.py)")
        if idx < len(order) - 1:
            n = order[idx + 1]
            nav.append(f"[Lab {n} ➡](?file={labs[n]['dir']}/lab{n}_mo.py)")
        nav.append(f"(or: `python labs.py marimo {order[min(idx + 1, len(order) - 1)]}`)")
    else:
        if idx > 0:
            p = order[idx - 1]
            nav.append(f"[⬅ Lab {p}](../{labs[p]['dir']}/lab{p}.ipynb)")
        nav.append("[Course index](../START_HERE.ipynb)")
        if idx < len(order) - 1:
            n = order[idx + 1]
            nav.append(f"[Lab {n} ➡](../{labs[n]['dir']}/lab{n}.ipynb)")
    parts.append("---\n\n" + " · ".join(nav))
    return "\n\n".join(parts)


# --------------------------------------------------------------------------
# ipynb assembly
# --------------------------------------------------------------------------


def _cell(kind: str, source: str, cell_id: str) -> dict:
    src = [line + "\n" for line in source.splitlines()]
    if src:
        src[-1] = src[-1].rstrip("\n")
    cell: dict = {"cell_type": kind, "id": cell_id, "metadata": {}, "source": src}
    if kind == "code":
        cell["execution_count"] = None
        cell["outputs"] = []
    return cell


def _notebook(cells: list[dict]) -> dict:
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (ipykernel)",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def build_lab_notebook(num: str, lab: dict, root: Path, flavor: str = "jupyter") -> dict:
    script = root / lab["dir"] / lab["script"]
    cells: list[dict] = []
    cid = 0

    def add(kind: str, source: str) -> None:
        nonlocal cid
        cells.append(_cell(kind, source, f"lab{num}-{cid:02d}"))
        cid += 1

    add("markdown", _md_header(num, lab))
    add("markdown", _md_mechanism(lab))
    for title, code in script_cells(script, lab["dir"]):
        if title:
            add("markdown", f"### {title}")
        add("code", code)
    add("markdown", _md_after_run(lab))
    add("markdown", _md_experiments(lab))
    add("code", "# Scratch cell - your experiment. Anything defined above is still live here.\n")
    add("markdown", _md_closing(num, lab, course_ref[0], flavor=flavor))
    return _notebook(cells)


course_ref: list[dict] = [{}]  # set by build_notebooks; avoids threading course everywhere


def build_index_notebook(course: dict) -> dict:
    meta, labs, parts = course["course"], course["labs"], course["parts"]
    b = meta["baseline"]
    cells: list[dict] = []
    cid = 0

    def add(kind: str, source: str) -> None:
        nonlocal cid
        cells.append(_cell(kind, source, f"index-{cid:02d}"))
        cid += 1

    add("markdown", (
        f"# {meta['title']}\n\n_{meta['subtitle']}_\n\n"
        "**34 interactive labs.** Each notebook mixes the theory with runnable, editable\n"
        "code: run cells top to bottom, then change anything and re-run to see the proof\n"
        "hold or fail. Nothing here is a slide - every claim is settled by a side-effect\n"
        "count, an exit code, a typed decision, a hash, or an evidence report.\n\n"
        f"Pinned to `{b['repository']}` @ `{b['commit'][:12]}` - "
        f"core {b['nornyx_core']}, SPI {b['agentic_spi']}, adapters {b['adapters']}.\n\n"
        "**How to use this course**\n\n"
        "1. Run the environment check below once.\n"
        "2. Open a lab notebook, read the theory at the top, run the cells in order.\n"
        "3. Do the *Break it yourself* section - edit a cell, re-run, watch the assertion.\n"
        "4. `Kernel ▸ Restart Kernel and Run All Cells` resets a lab completely.\n"
    ))
    add("code", (
        "# Environment check - run me once. Green means every lab can run.\n"
        "import subprocess, sys\n"
        "from pathlib import Path\n"
        "root = next(p for p in [Path.cwd(), *Path.cwd().parents]\n"
        "            if (p / \"course_common.py\").exists())\n"
        "r = subprocess.run([sys.executable, str(root / \"labs.py\"), \"doctor\"],\n"
        "                   text=True, capture_output=True, cwd=str(root))\n"
        "print(r.stdout or r.stderr)"
    ))

    sep = "\n".join(f"{i}. {s}" for i, s in enumerate(meta["four_separations"], 1))
    add("markdown", (
        "## The four things this course keeps separate\n\n" + sep + "\n\n"
        "Most confusion about AI governance comes from collapsing these into one sentence.\n"
        "Every lab states which one it is exercising."
    ))

    for pnum, part in parts.items():
        rows = ["| Lab | Level | Notebook |", "|---|---|---|"]
        for n in part["labs"]:
            lab = labs[n]
            rows.append(
                f"| **{n}** | {LEVEL_BADGE.get(lab['level'], '')} {lab['level']} | "
                f"[{lab['title']}]({lab['dir']}/lab{n}.ipynb) |"
            )
        add("markdown", f"## Part {pnum} - {part['title']}\n\n" + "\n".join(rows))

    matrix = meta["assurance_matrix"]
    table = ["| " + " | ".join(matrix[0]) + " |", "|" + "---|" * len(matrix[0])]
    table += ["| " + " | ".join(r) + " |" for r in matrix[1:]]
    add("markdown", (
        "## Assurance boundary\n\n"
        "The single most important table in the course - what each layer can and cannot prove.\n\n"
        + "\n".join(table)
        + f"\n\n**Decision effects.** {meta['decision_effects']}"
    ))
    add("markdown", (
        "## Also here\n\n"
        "- `python labs.py run 07` - the same labs from the terminal, theory beside output\n"
        "- `python labs.py docs` - the generated markdown handbook (`THEORY.md`)\n"
        "- `_work/` - every artifact the labs create; disposable\n\n"
        f"**Completion standard.** {meta['completion_standard']}"
    ))
    return _notebook(cells)


def build_notebooks(course: dict, root: Path, force: bool = False) -> tuple[list[str], list[str]]:
    """Write the Jupyter notebooks. Returns (written, skipped_existing)."""
    course_ref[0] = course
    written: list[str] = []
    skipped: list[str] = []

    targets: dict[Path, dict] = {root / "START_HERE.ipynb": build_index_notebook(course)}
    for num, lab in course["labs"].items():
        targets[root / lab["dir"] / f"lab{num}.ipynb"] = build_lab_notebook(num, lab, root)

    for path, nb in sorted(targets.items()):
        rel = path.relative_to(root).as_posix()
        if path.exists() and not force:
            skipped.append(rel)
            continue
        path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(rel)
    return written, skipped


# --------------------------------------------------------------------------
# marimo edition
# --------------------------------------------------------------------------


def _marimo_convert(nb: dict, out: Path, workdir: Path) -> None:
    """Feed a pristine in-memory notebook through ``marimo convert``.

    marimo's own converter computes each cell's inputs/outputs with the same
    compiler its editor uses, which is exactly the correctness we want for the
    dataflow signatures - better than reimplementing its analysis here.
    """
    import subprocess
    import sys
    import tempfile

    with tempfile.NamedTemporaryFile(
        "w", suffix=".ipynb", dir=str(workdir), delete=False, encoding="utf-8"
    ) as handle:
        json.dump(nb, handle)
        tmp = Path(handle.name)
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "marimo", "convert", str(tmp), "-o", str(out)],
            text=True, capture_output=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"marimo convert failed for {out.name}:\n{proc.stderr or proc.stdout}"
            )
    finally:
        tmp.unlink(missing_ok=True)


def _start_here_marimo(course: dict) -> str:
    """A hand-assembled marimo index: environment check + course map."""
    meta, labs, parts = course["course"], course["labs"], course["parts"]
    b = meta["baseline"]

    map_rows = []
    for pnum, part in parts.items():
        map_rows.append(f"\n**Part {pnum} - {part['title']}**\n")
        map_rows.append("| Lab | Level | Notebook |")
        map_rows.append("|---|---|---|")
        for n in part["labs"]:
            lab = labs[n]
            map_rows.append(
                f"| **{n}** | {lab['level']} | "
                f"[{lab['title']}](?file={lab['dir']}/lab{n}_mo.py) |"
            )
    map_rows.append(
        "\n*Click a title to open that lab in this editor. (Links resolve against the\n"
        "course root, which `python labs.py marimo` guarantees; from any other working\n"
        "directory use `python labs.py marimo NN` instead.)*"
    )
    course_map = "\n".join(map_rows)

    matrix = meta["assurance_matrix"]
    table = ["| " + " | ".join(matrix[0]) + " |", "|" + "---|" * len(matrix[0])]
    table += ["| " + " | ".join(r) + " |" for r in matrix[1:]]
    matrix_md = "\n".join(table)

    intro = (
        f"# {meta['title']} - marimo edition\n\n"
        f"_{meta['subtitle']}_\n\n"
        "This is the **reactive** edition of the course. Cells form a dataflow graph:\n"
        "edit any cell and everything that depends on it re-runs automatically, and\n"
        "out-of-order hidden state - the classic notebook failure - cannot exist.\n"
        "A notebook whose execution state cannot drift from its source is this course's\n"
        "own drift-gate lesson, applied to the notebook itself.\n\n"
        f"Pinned to `{b['repository']}` @ `{b['commit'][:12]}` - core {b['nornyx_core']}, "
        f"SPI {b['agentic_spi']}, adapters {b['adapters']}.\n\n"
        "**How to use it**\n\n"
        "1. Run the environment check below once.\n"
        "2. Open a lab: `python labs.py marimo 00` (or pick a file from marimo's home screen).\n"
        "3. Read the theory, run the cells, then do *Break it yourself* - in this edition\n"
        "   the proof cell re-runs by itself the moment you change what it depends on.\n"
        "4. The same labs also exist as Jupyter notebooks: `python labs.py gui`.\n"
    )

    def md_cell(text: str) -> str:
        body = text.replace('"""', "'''")
        return (
            "@app.cell(hide_code=True)\n"
            "def _(mo):\n"
            '    mo.md(\n        r"""\n'
            + "\n".join("    " + line for line in body.splitlines())
            + '\n    """\n    )\n'
            "    return\n"
        )

    doctor_cell = (
        "@app.cell\n"
        "def _():\n"
        "    # Environment check - run me once. Green means every lab can run.\n"
        "    import subprocess\n"
        "    import sys\n"
        "    from pathlib import Path\n"
        "\n"
        "    root = next(\n"
        "        p for p in [Path.cwd(), *Path.cwd().parents]\n"
        "        if (p / \"course_common.py\").exists()\n"
        "    )\n"
        "    doctor = subprocess.run(\n"
        "        [sys.executable, str(root / \"labs.py\"), \"doctor\"],\n"
        "        text=True, capture_output=True, cwd=str(root),\n"
        "    )\n"
        "    print(doctor.stdout or doctor.stderr)\n"
        "    return\n"
    )

    return "\n\n".join([
        "import marimo",
        "",
        'app = marimo.App(width="medium")',
        "",
        md_cell(intro),
        doctor_cell,
        md_cell("## Course map\n" + course_map),
        md_cell(
            "## Assurance boundary\n\n"
            "What each layer can and cannot prove.\n\n" + matrix_md
            + f"\n\n**Decision effects.** {meta['decision_effects']}"
        ),
        "@app.cell\ndef _():\n    import marimo as mo\n    return (mo,)\n",
        'if __name__ == "__main__":\n    app.run()\n',
    ])


def build_marimo_notebooks(
    course: dict, root: Path, force: bool = False
) -> tuple[list[str], list[str]]:
    """Write the marimo edition. Returns (written, skipped_existing)."""
    course_ref[0] = course
    written: list[str] = []
    skipped: list[str] = []

    index = root / "START_HERE_MO.py"
    if index.exists() and not force:
        skipped.append(index.name)
    else:
        index.write_text(_start_here_marimo(course), encoding="utf-8")
        written.append(index.name)

    for num, lab in sorted(course["labs"].items()):
        out = root / lab["dir"] / f"lab{num}_mo.py"
        rel = out.relative_to(root).as_posix()
        if out.exists() and not force:
            skipped.append(rel)
            continue
        nb = build_lab_notebook(num, lab, root, flavor="marimo")
        _marimo_convert(nb, out, root)
        written.append(rel)
    return written, skipped
