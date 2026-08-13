<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 13 - Compare Package Claims with Observed Evidence

**Part III | Intermediate | proof: side effect / artifact**

> A README is a marketing claim until an artifact contradicts it.

**Question.** Should README claims such as docs-only or no-network be trusted?

**Answer.** No. Treat them as untrusted claims and compare them with observed files, hooks, endpoints, and hashes.

## Run it

```bash
python labs.py run 13
```

Interactive versions (theory and editable code cells together): `python labs.py gui 13` (Jupyter) or `python labs.py marimo 13` (reactive)

Source: [`lab_13_claims_vs_evidence/run_lab13.py`](run_lab13.py)

## Nornyx's role here

The package scanner emits claim-vs-evidence reporting.

## How it works

- The demo package's README claims 'no network, no execution hooks' while the directory contains `postinstall.sh` (curl) and `mcp.json` (a spawnable command).
- `nornyx package scan` produces `claim_vs_evidence_report.json`, which sets the prose against the observed files.
- The lab asserts the report actually contains claim or mismatch language - it checks the tool did the comparison, not just that it ran.

## What to watch for

The demo package claims no execution/network while containing a postinstall script and MCP command.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Emits a claim-versus-evidence comparison over the observed tree. | Interpret it. Static evidence cannot characterise all runtime behaviour. |

**Do not overclaim.** Static evidence cannot prove all runtime behavior.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM03 Supply Chain.
- **ISO/IEC 42001** - A.10 - supplier claims require verification.
- **NIST AI RMF** - MAP - document assumptions and verify them.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Delete `postinstall.sh` and re-scan. Does the claim now hold? Does 'no observed mismatch' mean 'safe'?
- Write a package that is honest in prose and hostile in behaviour. Which of the two does the report actually check?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 12: Scan an Untrusted Package Without Executing It](../lab_12_package_scan/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 14: Radar: Discover Governable Units ->](../lab_14_radar/THEORY.md)
