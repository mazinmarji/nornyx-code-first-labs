<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 07 - Harness Flow: Tests Before Completion

**Part II | Intermediate | proof: side effect / artifact**

> 'Done' is a claim. A recorded sequence of steps is evidence.

**Question.** How do we prevent an agent from declaring completion before tests and evidence?

**Answer.** Declare the required flow and have an execution harness enforce the validated order.

## Run it

```bash
python labs.py run 07
```

Interactive versions (theory and editable code cells together): `python labs.py gui 07` (Jupyter) or `python labs.py marimo 07` (reactive)

Source: [`lab_07_harness_flow/run_lab07.py`](run_lab07.py)

## Nornyx's role here

Nornyx validates the harness declaration; the Python HarnessExecutor is responsible for executing implement -> tests -> evidence.

## How it works

- Variant A implements code and immediately records `task_completed`. The ledger shows zero `tests_run` rows.
- Variant B parses `harnesses[0].flow` from the validated contract and dispatches each declared step in order: implement, run tests, pack evidence.
- The test step actually shells out to pytest with this interpreter, so a broken change genuinely fails.
- Acceptance criterion: `governed.count('tests_run') == 1` before completion is recorded.

## What to watch for

Variant A completes with zero test runs; Variant B records tests and evidence before completion.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates the harness declaration and the gate requirements. | Write the executor. A declarative harness does not start pytest or stop a rogue process. |

**Do not overclaim.** A declarative harness does not itself start pytest or stop a rogue process.

## Where this lands in the frameworks

- **EU AI Act** - Art. 9 (risk management) and Art. 17 (quality management system).
- **ISO/IEC 42001** - A.6 (AI system life cycle) - defined verification before release.
- **NIST AI RMF** - MEASURE then MANAGE - measure before you promote.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Break `src/pricing.py` so the test fails and re-run. Where does the flow stop, and does the evidence step still run?
- Reorder the flow so evidence is packed before tests. Nornyx still validates it. Who is responsible for that being wrong?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 06: Skills and Least Privilege for Coding Agents](../lab_06_least_privilege/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 08: Evaluations, Thresholds, and Dataset Integrity ->](../lab_08_evaluations/THEORY.md)
