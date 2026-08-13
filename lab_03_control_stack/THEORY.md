<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 03 - Understand the Nornyx Control Stack

**Part I | Beginner | proof: side effect / artifact**

> Nornyx is a specification and generation layer. It is not the thing that runs your agent.

**Question.** Is Nornyx an agent runtime?

**Answer.** No. It is an executable specification/check/generation layer, with optional cooperative authorization and evidence validation surfaces.

## Run it

```bash
python labs.py run 03
```

Interactive versions (theory and editable code cells together): `python labs.py gui 03` (Jupyter) or `python labs.py marimo 03` (reactive)

Source: [`lab_03_control_stack/run_lab03.py`](run_lab03.py)

## Nornyx's role here

The lab runs check, generate, and context-build to make the separation between declarations, generated controls, application execution, and evidence concrete.

## How it works

- Variant A writes two hand-maintained control files that already contradict each other: `AGENTS.md` says tests are optional, `policy.yaml` says they are required.
- Variant B runs `check`, `generate`, and `context-build` from a single contract and enumerates every artifact produced.
- Read the printed artifact list carefully - each generated file is consumed by a different downstream system, and none of them are executed by Nornyx.

## What to watch for

The generated artifact set is enumerated from a single contract.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Declare, check, generate, and (later) authorize and validate evidence. | Place the generated artifacts where the tools that consume them will actually read them. |
|  | Generated files only matter when a downstream system genuinely consumes them. |

**Do not overclaim.** Generated files only matter when downstream tools actually consume them.

## Where this lands in the frameworks

- **ISO/IEC 42001** - A.2/A.6 - a documented AI policy that flows into life-cycle controls.
- **NIST AI RMF** - GOVERN - a single accountable source for policy.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Open each generated file and name the system that would consume it. Any file you cannot name a consumer for is currently decorative.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 02: One Source of Truth: Stop Governance Artifacts from Drifting](../lab_02_one_source/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 04: Context Trust and Prompt Injection ->](../lab_04_context_trust/THEORY.md)
