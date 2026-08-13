<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 12 - Scan an Untrusted Package Without Executing It

**Part III | Intermediate | proof: side effect / artifact**

> Reading a package should not be the same act as running it.

**Question.** How do we inspect an agent kit, plugin, or MCP bundle without triggering it?

**Answer.** Treat it as inert input: inventory, hash, and risk-surface the bytes before deciding whether it may be used.

## Run it

```bash
python labs.py run 12
```

Interactive versions (theory and editable code cells together): `python labs.py gui 12` (Jupyter) or `python labs.py marimo 12` (reactive)

Source: [`lab_12_package_scan/run_lab12.py`](run_lab12.py)

## Nornyx's role here

nornyx package scan is local and non-executing.

## How it works

- The lab builds an 'untrusted-package' whose `plugin.py` writes a marker file at import time - a stand-in for anything a package does when loaded.
- Variant A imports it with `importlib`. The marker appears: inspection by import is execution.
- Variant B runs `nornyx package scan` over the same directory. The marker does not reappear; reports are written instead.
- Acceptance criterion: `not marker.exists()` after the scan.

## What to watch for

Importing the demo plugin creates a side effect; scanning the same directory does not.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Inventories, hashes, and risk-surfaces a directory as inert bytes, locally and without executing it. | Decide whether to use the package. A scan never proves safety, and installation can behave differently from the tree you scanned. |

**Do not overclaim.** A scan does not prove the package is safe, and a package may behave differently after installation.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM03 Supply Chain.
- **ISO/IEC 42001** - A.10 - third-party and supplier relationships.
- **NIST AI RMF** - MAP and MANAGE - third-party component risk.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add a `setup.py` with side effects and scan again. Does the report surface it as a risk surface?
- Note that `pip install` runs build hooks. Which of the two variants does that resemble?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 11: Shared Policy Across Many Repositories](../lab_11_workspace/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 13: Compare Package Claims with Observed Evidence ->](../lab_13_claims_vs_evidence/THEORY.md)
