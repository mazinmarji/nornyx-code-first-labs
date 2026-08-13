<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 02 - One Source of Truth: Stop Governance Artifacts from Drifting

**Part I | Beginner | proof: side effect / artifact**

> Two hand-written control files will eventually disagree; a generator cannot.

**Question.** How do we stop AGENTS.md, policy.yaml, harness rules, and evidence requirements from disagreeing?

**Answer.** Make the .nyx contract the checked source, regenerate controls, and fail on drift.

## Run it

```bash
python labs.py run 02
```

Interactive versions (theory and editable code cells together): `python labs.py gui 02` (Jupyter) or `python labs.py marimo 02` (reactive)

Source: [`lab_02_one_source/run_lab02.py`](run_lab02.py)

## Nornyx's role here

Nornyx check validates the contract, generate creates deterministic control artifacts, and drift detects any added, removed, or changed generated artifact.

## How it works

- `nornyx check` validates the `.nyx` contract, `nornyx generate` writes the control artifacts into `.nornyx/`, and `nornyx drift` regenerates into a temporary location and compares.
- The lab appends one harmless-looking comment to the generated `policy.yaml`, then re-runs `drift`.
- The acceptance criterion is the exit code: drift returns non-zero. That is the value a CI job can act on.
- The fix is never to edit the generated file - it is to edit the `.nyx` source and regenerate.

## What to watch for

The initial drift check passes; a manual edit to policy.yaml makes the drift gate fail.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Owns the whole loop here: declare, check, generate, detect drift. | Commit the generated directory and make the drift check a required status. |
|  | Nornyx will not execute tests, merge code, or force a repository to require CI. |

**Do not overclaim.** Nornyx does not execute tests, merge code, or force a repository to require CI.

## Where this lands in the frameworks

- **ISO/IEC 42001** - A.6 (AI system life cycle) - controls are versioned artifacts with a defined source.
- **EU AI Act** - Art. 11 and Annex IV (technical documentation): documentation that regenerates from source stays true.
- **NIST AI RMF** - GOVERN - policies exist as maintained, checkable artifacts rather than as folklore.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Edit the `.nyx` instead, regenerate, and confirm drift passes. Two ways to make the gate green, only one of them legitimate.
- Delete a generated file entirely and re-run drift. Does removal count as drift?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 01: From Assistant to Agent: Tools Create Side Effects](../lab_01_agent_tools/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 03: Understand the Nornyx Control Stack ->](../lab_03_control_stack/THEORY.md)
