<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 14 - Radar: Discover Governable Units

**Part III | Intermediate | proof: side effect / artifact**

> Discovery is the beginning of governance, not a substitute for it.

**Question.** How can Nornyx help discover what should be governed in an unfamiliar repository?

**Answer.** Radar can surface candidate governable units and suggest a contract without approving or executing them.

## Run it

```bash
python labs.py run 14
```

Interactive versions (theory and editable code cells together): `python labs.py gui 14` (Jupyter) or `python labs.py marimo 14` (reactive)

Source: [`lab_14_radar/run_lab14.py`](run_lab14.py)

## Nornyx's role here

nornyx package radar scans a repository and can emit a suggested .nyx.

## How it works

- A candidate repo is created with an agent module, an MCP server definition, and a `kubectl apply` deploy script.
- `nornyx package radar` writes a report of governable units and missing controls.
- `--suggest-contract` emits a starter `.nyx`. The lab prints it so you can read what the tool inferred.
- Nothing is approved and nothing is executed - radar only points.

## What to watch for

A report and suggested contract are produced from a repo containing an agent, MCP definition, and deploy script.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Surfaces candidate governable units and missing controls, and can draft a contract. | Review and edit the draft. Radar output is advisory and cannot know your intent. |

**Do not overclaim.** Radar output is advisory and requires review.

## Where this lands in the frameworks

- **NIST AI RMF** - MAP - inventory the AI components actually present.
- **ISO/IEC 42001** - A.4/A.6 - know the AI systems in scope before you govern them.
- **EU AI Act** - Art. 11 - documentation begins with knowing what exists.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Run radar against one of your own repositories. Which units surprise you?
- Diff the suggested contract against what you would have written. The gap is your governance intent.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 13: Compare Package Claims with Observed Evidence](../lab_13_claims_vs_evidence/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 15: Register and Hash-Lock Existing Artifacts ->](../lab_15_register_lock/THEORY.md)
