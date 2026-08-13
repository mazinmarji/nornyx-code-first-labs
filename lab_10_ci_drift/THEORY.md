<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 10 - Drift Gates in Pre-Commit and CI

**Part II | Intermediate | proof: side effect / artifact**

> A rule nobody is required to pass is a suggestion.

**Question.** When does a governance rule become operational in software delivery?

**Answer.** When a required delivery gate checks it and blocks nonconforming changes.

## Run it

```bash
python labs.py run 10
```

Interactive versions (theory and editable code cells together): `python labs.py gui 10` (Jupyter) or `python labs.py marimo 10` (reactive)

Source: [`lab_10_ci_drift/run_lab10.py`](run_lab10.py)

## Nornyx's role here

Nornyx check + drift become CI conditions; branch protection remains repository/platform responsibility.

## How it works

- `ci_gate()` is a two-line model of a real CI job: run `nornyx check`, then `nornyx drift`, and return whether both exited zero.
- Before tampering it returns True. The lab then overwrites the generated `AGENTS.md` with weakened instructions.
- After tampering it returns False. `github-actions.yml` in this folder is the same gate as a real workflow.
- The acceptance criterion is that the gate function flips - governance became operational at the moment something required it.

## What to watch for

The CI function returns true before tampering and false after generated AGENTS.md is changed.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Provides check and drift as deterministic, exit-code-bearing commands. | Make the job required. Branch protection and bypass rules are the repository platform's job, not Nornyx's. |

**Do not overclaim.** A bypassed or non-required CI job cannot protect the repository.

## Where this lands in the frameworks

- **EU AI Act** - Art. 17 (QMS) - the control is embedded in the delivery process.
- **ISO/IEC 42001** - A.6 - life-cycle gates.
- **NIST AI RMF** - GOVERN and MANAGE - policy enforced where change happens.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add `continue-on-error: true` to the workflow step. The gate still runs and still reports. Is the repository still protected?
- Who can bypass a required check in your organisation today? That answer, not the YAML, is your real control strength.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 09: Evidence Packs and Approval Readiness](../lab_09_evidence/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 11: Shared Policy Across Many Repositories ->](../lab_11_workspace/THEORY.md)
