"""Terminal rendering for the lab runner: colour, boxes, wrapping, columns.

Kept separate from ``labs.py`` so the runner reads as workflow and this reads as
presentation. Everything degrades gracefully: no colour when piped, ASCII box
characters when the console encoding cannot handle Unicode ones.
"""

from __future__ import annotations

import os
import shutil
import sys
import textwrap

# --------------------------------------------------------------------------
# capability detection
# --------------------------------------------------------------------------


def _enable_windows_vt() -> bool:
    if os.name != "nt":
        return True
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        return bool(kernel32.SetConsoleMode(handle, mode.value | 0x0004))
    except Exception:
        return False


_VT_OK = _enable_windows_vt()
COLOR = (
    sys.stdout.isatty()
    and _VT_OK
    and os.environ.get("NO_COLOR") is None
    and os.environ.get("TERM") != "dumb"
)


def _unicode_ok() -> bool:
    enc = getattr(sys.stdout, "encoding", None) or "ascii"
    try:
        "─╭│".encode(enc)
        return True
    except (UnicodeEncodeError, LookupError):
        return False


UNI = _unicode_ok()

G = {
    "h": "─" if UNI else "-",
    "v": "│" if UNI else "|",
    "tl": "╭" if UNI else "+",
    "tr": "╮" if UNI else "+",
    "bl": "╰" if UNI else "+",
    "br": "╯" if UNI else "+",
    "lt": "├" if UNI else "+",
    "rt": "┤" if UNI else "+",
    "dot": "•" if UNI else "*",
    "arrow": "→" if UNI else "->",
    "check": "✓" if UNI else "OK",
    "cross": "✗" if UNI else "X",
    "skip": "○" if UNI else "o",
}

# --------------------------------------------------------------------------
# colour
# --------------------------------------------------------------------------

_CODES = {
    "reset": "0", "bold": "1", "dim": "90",
    "red": "31", "green": "32", "yellow": "33", "blue": "34",
    "magenta": "35", "cyan": "36", "white": "37",
    "bred": "1;31", "bgreen": "1;32", "byellow": "1;33",
    "bcyan": "1;36", "bmagenta": "1;35", "bblue": "1;34",
}


def c(style: str, text: str) -> str:
    if not COLOR or style not in _CODES:
        return text
    return f"\033[{_CODES[style]}m{text}\033[0m"


def strip_ansi(text: str) -> str:
    out, i = [], 0
    while i < len(text):
        if text[i] == "\033":
            j = text.find("m", i)
            if j == -1:
                break
            i = j + 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def vislen(text: str) -> int:
    return len(strip_ansi(text))


def width(default: int = 100, cap: int = 118) -> int:
    try:
        cols = shutil.get_terminal_size().columns
    except Exception:
        cols = default
    return max(60, min(cols - 1, cap))


def term_width() -> int:
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return 100


# --------------------------------------------------------------------------
# blocks
# --------------------------------------------------------------------------


def wrap(text: str, w: int, indent: str = "") -> list[str]:
    lines: list[str] = []
    for para in str(text).split("\n"):
        if not para.strip():
            lines.append("")
            continue
        lines.extend(
            textwrap.wrap(
                para, width=w, initial_indent=indent, subsequent_indent=indent,
                break_long_words=False, break_on_hyphens=False,
            )
            or [indent]
        )
    return lines


def rule(w: int, label: str = "", style: str = "dim") -> str:
    if not label:
        return c(style, G["h"] * w)
    head = f"{G['h']}{G['h']} {label} "
    return c(style, head + G["h"] * max(0, w - vislen(head)))


def box(title: str, body: list[str], w: int, style: str = "cyan") -> list[str]:
    """Frame pre-rendered (possibly coloured) lines."""
    inner = w - 4
    head = f"{G['tl']}{G['h']} {title} "
    head += G["h"] * max(0, w - vislen(head) - 1) + G["tr"]
    out = [c(style, head)]
    for line in body:
        pad = " " * max(0, inner - vislen(line))
        out.append(f"{c(style, G['v'])} {line}{pad} {c(style, G['v'])}")
    out.append(c(style, G["bl"] + G["h"] * (w - 2) + G["br"]))
    return out


def bullets(items, w: int, marker: str | None = None, style: str = "dim") -> list[str]:
    mark = marker if marker is not None else G["dot"]
    lines: list[str] = []
    for item in items:
        chunk = wrap(str(item), w - len(mark) - 1)
        for i, part in enumerate(chunk):
            prefix = c(style, mark + " ") if i == 0 else " " * (len(mark) + 1)
            lines.append(prefix + part)
    return lines


def kv(label: str, value: str, w: int, label_w: int = 14, style: str = "bold") -> list[str]:
    body = wrap(value, w - label_w)
    if not body:
        return []
    first = c(style, label.ljust(label_w)) + body[0]
    return [first] + [" " * label_w + line for line in body[1:]]


def columns(left: list[str], right: list[str], lw: int, gap: int = 3) -> list[str]:
    """Zip two rendered blocks into side-by-side columns.

    ``lw`` is the width the left block was rendered at, not measured from it -
    blank left lines still have to push the right column over.
    """
    out = []
    for i in range(max(len(left), len(right))):
        l = left[i] if i < len(left) else ""
        r = right[i] if i < len(right) else ""
        out.append(l + " " * max(1, lw - vislen(l) + gap) + r)
    return out
