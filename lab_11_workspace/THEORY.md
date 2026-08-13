<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 11 - Shared Policy Across Many Repositories

**Part II | Intermediate | proof: side effect / artifact**

> Org policy belongs above the repositories it governs.

**Question.** How can one organization standard remain consistent across multiple repositories?

**Answer.** Declare the policy once in a workspace manifest, check members, and propagate changes through reviewable diffs.

## Run it

```bash
python labs.py run 11
```

Interactive versions (theory and editable code cells together): `python labs.py gui 11` (Jupyter) or `python labs.py marimo 11` (reactive)

Source: [`lab_11_workspace/run_lab11.py`](run_lab11.py)

## Nornyx's role here

workspace-check detects divergence; --write updates matching member policy blocks.

## How it works

- Two member repos are created; `service-b` is missing the `human_approval_before_merge` rule on purpose.
- `nornyx.workspace.yaml` declares the canonical policy once and lists its members.
- `nornyx workspace-check` exits non-zero on divergence. `--write` propagates the canonical block into the members. The re-check then passes.
- The interesting part is `--write` producing a reviewable file diff rather than a silent remote push.

## What to watch for

One member intentionally diverges, the check fails, sync repairs it, and the check passes.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Detects divergence between the canonical policy and member repositories, and can rewrite matching blocks. | Review and merge the resulting diffs. This is local/offline governance, not a hosted policy distribution service. |

**Do not overclaim.** The workspace model is local/offline governance, not a hosted enterprise policy distribution service.

## Where this lands in the frameworks

- **ISO/IEC 42001** - A.2/A.3 - organisational AI policy and defined roles across units.
- **NIST AI RMF** - GOVERN - consistent policy across the portfolio.
- **EU AI Act** - Art. 17 (QMS) applied organisation-wide.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add a third member with an extra, stricter rule. Does `--write` treat 'stricter' as divergence? Should it?
- Run `--write` and read the diff before committing. That review step is the control.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 10: Drift Gates in Pre-Commit and CI](../lab_10_ci_drift/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 12: Scan an Untrusted Package Without Executing It ->](../lab_12_package_scan/THEORY.md)
