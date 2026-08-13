<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 08 - Evaluations, Thresholds, and Dataset Integrity

**Part II | Intermediate | proof: side effect / artifact**

> A cherry-picked demo is not a threshold, and a threshold you cannot reproduce is not a gate.

**Question.** Is a good-looking demo enough to promote an AI system?

**Answer.** No. Promotion needs declared metrics, datasets, integrity constraints, and reproducible evidence.

## Run it

```bash
python labs.py run 08
```

Interactive versions (theory and editable code cells together): `python labs.py gui 08` (Jupyter) or `python labs.py marimo 08` (reactive)

Source: [`lab_08_evaluations/run_lab08.py`](run_lab08.py)

## Nornyx's role here

Nornyx imports an external evaluation result and evaluates it against the contract; it does not execute Promptfoo itself.

## How it works

- `nornyx eval-import promptfoo` normalises a third-party evaluator report into the Nornyx evidence shape and binds it to a subject revision.
- `nornyx eval-run --strict` evaluates the imported result against the metrics and thresholds declared in the canonical support contract.
- The exit code is the gate. Read the printed tail: it names which declared metric was compared against what.
- Nornyx never runs Promptfoo. It consumes what Promptfoo said and checks whether that satisfies the contract.

## What to watch for

The canonical support evaluation is imported and checked against declared thresholds.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Import, bind to a revision, and check declared metrics, datasets, and integrity constraints. | Run the evaluator honestly. An imported report can be fabricated; structure is validated, truthfulness is not. |

**Do not overclaim.** An imported evaluator report can still be false; Nornyx validates structure/binding, not the evaluator's honesty.

## Where this lands in the frameworks

- **EU AI Act** - Art. 15 (accuracy) and Art. 17 (QMS) - declared acceptance criteria before deployment.
- **NIST AI RMF** - MEASURE - defined metrics, defined datasets, repeatable method.
- **ISO/IEC 42001** - A.6 - verification and validation as life-cycle controls.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Edit the imported result so a metric drops below its threshold and re-run. The exit code should change.
- Change the `--subject-revision` to a different value. What now fails, and why is that a feature?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 07: Harness Flow: Tests Before Completion](../lab_07_harness_flow/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 09: Evidence Packs and Approval Readiness ->](../lab_09_evidence/THEORY.md)
