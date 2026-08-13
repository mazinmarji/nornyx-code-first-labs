"""Generate every markdown page in the course from ``theory/course.yaml``.

The course teaches, in Lab 02, that hand-maintained control documents drift
apart and that the fix is one checked source plus regeneration plus a drift
gate. This module applies that rule to the course's own documentation:

    python labs.py docs           regenerate
    python labs.py docs --check   fail if a generated page was hand-edited

Generated pages carry a banner saying so. Edit ``theory/course.yaml`` instead.
"""

from __future__ import annotations

from pathlib import Path

BANNER = (
    "<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->\n"
)

STANDARD_LABEL = {
    "eu_ai_act": "EU AI Act", "nist": "NIST AI RMF",
    "iso42001": "ISO/IEC 42001", "owasp": "OWASP LLM Top 10",
}


def _bullets(items) -> list[str]:
    return [f"- {item}" for item in items]


def _lab_page(num: str, lab: dict, course: dict) -> str:
    L: list[str] = [BANNER]
    L += [
        f"# Lab {num} - {lab['title']}",
        "",
        f"**Part {lab['part']} | {lab['level']} | proof: {lab['proof']}**",
        "",
        f"> {lab['idea']}",
        "",
        f"**Question.** {lab['question']}",
        "",
        f"**Answer.** {lab['answer']}",
        "",
        "## Run it",
        "",
        "```bash",
        f"python labs.py run {num}",
        "```",
        "",
        f"Interactive versions (theory and editable code cells together): "
        f"`python labs.py gui {num}` (Jupyter) or `python labs.py marimo {num}` (reactive)",
        "",
        f"Source: [`{lab['dir']}/{lab['script']}`]({lab['script']})",
        "",
        "## Nornyx's role here",
        "",
        lab["nornyx_role"],
        "",
        "## How it works",
        "",
    ]
    L += _bullets(lab["mechanism"])
    L += ["", "## What to watch for", "", lab["observe"], "",
          "## Assurance boundary", "",
          "| Nornyx Core / SPI does | You do |", "|---|---|"]
    n_rows, y_rows = lab["boundary"]["nornyx"], lab["boundary"]["you"]
    for i in range(max(len(n_rows), len(y_rows))):
        left = n_rows[i] if i < len(n_rows) else ""
        right = y_rows[i] if i < len(y_rows) else ""
        L.append(f"| {left} | {right} |")
    L += ["", f"**Do not overclaim.** {lab['limit']}", ""]

    if lab.get("standards"):
        L += ["## Where this lands in the frameworks", ""]
        for key, text in lab["standards"].items():
            L.append(f"- **{STANDARD_LABEL.get(key, key)}** - {text}")
        L += ["", f"_{course['course']['standards_note']}_", ""]

    if lab.get("experiments"):
        L += ["## Break it yourself", ""]
        L += _bullets(lab["experiments"])
        L.append("")

    if lab.get("knowledge_check"):
        L += ["## Knowledge check", ""]
        L += [f"{i}. {q}" for i, q in enumerate(lab["knowledge_check"], 1)]
        L.append("")

    labs = course["labs"]
    order = sorted(labs)
    idx = order.index(num)
    nav = []
    if idx > 0:
        prev = order[idx - 1]
        nav.append(f"[<- Lab {prev}: {labs[prev]['title']}](../{labs[prev]['dir']}/THEORY.md)")
    nav.append("[Course handbook](../THEORY.md)")
    if idx < len(order) - 1:
        nxt = order[idx + 1]
        nav.append(f"[Lab {nxt}: {labs[nxt]['title']} ->](../{labs[nxt]['dir']}/THEORY.md)")
    L += ["---", "", " | ".join(nav), ""]
    return "\n".join(L)


def _handbook(course: dict) -> str:
    meta, labs, parts = course["course"], course["labs"], course["parts"]
    b = meta["baseline"]
    L: list[str] = [BANNER]
    L += [
        f"# {meta['title']}",
        "",
        f"_{meta['subtitle']}_",
        "",
        "The complete theory for all 34 labs, generated from `theory/course.yaml`.",
        "Every lab's page is also printed beside the lab when you run it:",
        "",
        "```bash",
        "python labs.py run 07",
        "```",
        "",
        "## Pinned baseline",
        "",
        "| | |", "|---|---|",
        f"| Repository | `{b['repository']}` |",
        f"| Commit | `{b['commit']}` |",
        f"| Nornyx core | {b['nornyx_core']} |",
        f"| `nornyx.agentic` SPI | {b['agentic_spi']} |",
        f"| `nornyx-agentic-adapters` | {b['adapters']} |",
        f"| CrewAI | {b['crewai']} |",
        f"| LangGraph | {b['langgraph']} |",
        "",
        "The commit is pinned because several advanced labs consume canonical",
        "repository fixtures. A moving source would silently change the exercise.",
        "",
        "## The four things this course keeps separate",
        "",
    ]
    L += [f"{i}. {s}" for i, s in enumerate(meta["four_separations"], 1)]
    L += ["", "Most confusion about AI governance comes from collapsing these four into one",
          "sentence. Every lab states which of them it is exercising.",
          "", "## The teaching pattern", ""]
    L += _bullets(meta["teaching_pattern"])
    L += ["", "## Assurance boundary", "",
          "The single most important table in the course. Read it before Part IV.", ""]
    matrix = meta["assurance_matrix"]
    L.append("| " + " | ".join(matrix[0]) + " |")
    L.append("|" + "---|" * len(matrix[0]))
    for row in matrix[1:]:
        L.append("| " + " | ".join(row) + " |")
    L += ["", "## Decision effects", "", meta["decision_effects"], ""]

    L += ["## Course map", "", "| Lab | Level | Title | Needs |", "|---|---|---|---|"]
    for num in sorted(labs):
        lab = labs[num]
        needs = ", ".join(lab.get("requires", [])) or "-"
        L.append(f"| [{num}]({lab['dir']}/THEORY.md) | {lab['level']} | {lab['title']} | {needs} |")
    L.append("")

    for pnum, part in parts.items():
        L += [f"## Part {pnum} - {part['title']}", ""]
        for num in part["labs"]:
            lab = labs[num]
            L += [
                f"### Lab {num} - {lab['title']}",
                "",
                f"_{lab['idea']}_",
                "",
                f"- **Question.** {lab['question']}",
                f"- **Answer.** {lab['answer']}",
                f"- **Nornyx does.** {lab['nornyx_role']}",
                f"- **Observe.** {lab['observe']}",
                f"- **Do not overclaim.** {lab['limit']}",
                f"- Full page: [`{lab['dir']}/THEORY.md`]({lab['dir']}/THEORY.md)",
                "",
            ]

    L += ["## Where to read the source", "",
          f"Paths are relative to the pinned checkout (`.nornyx-source/`).", "",
          "| Capability | Path |", "|---|---|"]
    for cap, path in meta["reference_paths"].items():
        L.append(f"| {cap} | `{path}` |")
    L += ["", "## Course completion standard", "", meta["completion_standard"], "",
          "---", "", f"_{meta['standards_note']}_", ""]
    return "\n".join(L)


MAP_BEGIN = "<!-- COURSE-MAP:BEGIN generated by `python labs.py docs` from theory/course.yaml -->"
MAP_END = "<!-- COURSE-MAP:END -->"


def _readme_map(course: dict) -> str:
    """The clickable per-lab index maintained inside README.md."""
    labs, parts = course["labs"], course["parts"]
    lines = [MAP_BEGIN, ""]
    for pnum, part in parts.items():
        lines.append(f"**Part {pnum} — {part['title']}**")
        lines.append("")
        lines.append("| Lab | Level | Theory | Run |")
        lines.append("|---|---|---|---|")
        for n in part["labs"]:
            lab = labs[n]
            lines.append(
                f"| **{n}** | {lab['level']} | "
                f"[{lab['title']}]({lab['dir']}/THEORY.md) | "
                f"`labs.py run {n}` · `gui {n}` · `marimo {n}` |"
            )
        lines.append("")
    lines.append(MAP_END)
    return "\n".join(lines)


def _readme_with_map(root: Path, course: dict) -> str | None:
    """README.md with the generated map spliced between its markers.

    Returns None when README has no markers - hand-written content is never
    touched implicitly.
    """
    readme = root / "README.md"
    if not readme.exists():
        return None
    text = readme.read_text(encoding="utf-8")
    begin, end = text.find(MAP_BEGIN), text.find(MAP_END)
    if begin == -1 or end == -1 or end < begin:
        return None
    return text[:begin] + _readme_map(course) + text[end + len(MAP_END):]


def build_docs(course: dict, root: Path, check_only: bool = False) -> tuple[list[str], list[str]]:
    """Write (or verify) every generated page. Returns (written, drifted)."""
    targets: dict[Path, str] = {root / "THEORY.md": _handbook(course)}
    for num, lab in course["labs"].items():
        targets[root / lab["dir"] / "THEORY.md"] = _lab_page(num, lab, course)
    readme_content = _readme_with_map(root, course)
    if readme_content is not None:
        targets[root / "README.md"] = readme_content

    written: list[str] = []
    drifted: list[str] = []
    for path, content in sorted(targets.items()):
        rel = path.relative_to(root).as_posix()
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == content:
            written.append(rel)
            continue
        if check_only:
            drifted.append(rel)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(rel)
    return written, drifted
