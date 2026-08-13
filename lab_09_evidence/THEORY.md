<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 09 - Evidence Packs and Approval Readiness

**Part II | Intermediate | proof: side effect / artifact**

> An approval that points at nothing is a signature on a blank page.

**Question.** What should a human approve: a story, or concrete evidence?

**Answer.** Concrete, identifiable, revision-bound evidence.

## Run it

```bash
python labs.py run 09
```

Interactive versions (theory and editable code cells together): `python labs.py gui 09` (Jupyter) or `python labs.py marimo 09` (reactive)

Source: [`lab_09_evidence/run_lab09.py`](run_lab09.py)

## Nornyx's role here

This lab uses the canonical Nornyx support-network evidence files and demonstrates content hashing before approval.

## How it works

- The lab hashes each canonical evidence file with SHA-256 and writes a local manifest of `{file, sha256}` pairs.
- It then asserts that the contract itself declares `governance_evidence:` and a `subject_revision:` - approval must be bound to a specific state of the world.
- Content hash answers 'is this the same bytes I reviewed?'. Subject revision answers 'which version of the system was it about?'. You need both.

## What to watch for

Evidence files get stable SHA-256 identities and the contract carries a subject revision.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Binds evidence identity by content hash and ties records to a declared subject revision. | Produce truthful evidence. A hash proves content binding, never that the review actually happened. |

**Do not overclaim.** Hashes prove content binding, not that the event/review actually happened.

## Where this lands in the frameworks

- **EU AI Act** - Art. 12 (record-keeping) and Art. 11/Annex IV (technical documentation).
- **ISO/IEC 42001** - A.6 and A.8 - documented information for interested parties.
- **NIST AI RMF** - GOVERN and MEASURE - traceable, auditable records.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Change one byte in an evidence file and re-hash. Every downstream approval that cited the old hash is now detectably stale.
- Ask yourself what a hash cannot tell you about a review record. Write the list down; it is the honest limit of this control.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 08: Evaluations, Thresholds, and Dataset Integrity](../lab_08_evaluations/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 10: Drift Gates in Pre-Commit and CI ->](../lab_10_ci_drift/THEORY.md)
