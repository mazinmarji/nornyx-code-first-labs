<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 06 - Skills and Least Privilege for Coding Agents

**Part II | Beginner+ | proof: side effect / artifact**

> Every tool in the process is reachable unless something refuses to hand it over.

**Question.** Should a coding agent see every tool available in the process?

**Answer.** No. Bind the agent to only the skills needed for its bounded role.

## Run it

```bash
python labs.py run 06
```

Interactive versions (theory and editable code cells together): `python labs.py gui 06` (Jupyter) or `python labs.py marimo 06` (reactive)

Source: [`lab_06_least_privilege/run_lab06.py`](run_lab06.py)

## Nornyx's role here

Nornyx validates the agent-to-skill declaration; this training application demonstrates an explicit tool registry that enforces that validated declaration.

## How it works

- `TOOLS` holds four callables including `ProdDeploy`. All four are live objects in the process.
- Variant A calls `ProdDeploy` directly and it deploys, because nothing stood between the caller and the dictionary.
- Variant B reads the validated contract, takes `agents[0].skills` as the allowlist, and routes all calls through `invoke()`, which raises `PermissionError` for anything undeclared.
- The contract is the source of the allowlist; the registry is the thing that enforces it.

## What to watch for

ProdDeploy is present in the process but inaccessible to the Builder.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates the agent-to-skill declaration, including that referenced skills exist. | Build the registry. Nornyx Core is not a process sandbox and cannot stop `TOOLS['ProdDeploy']()`. |

**Do not overclaim.** The training registry is application enforcement; Nornyx Core is not a mandatory process sandbox.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM06 Excessive Agency - the canonical mitigation is a minimal tool surface.
- **EU AI Act** - Art. 14 (human oversight) - constrain what the system may do unattended.
- **NIST AI RMF** - MANAGE - reduce blast radius by limiting available actions.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Call `TOOLS['ProdDeploy']()` after the registry is in place. It still works. Now you understand the difference between a declaration and a sandbox.
- Add `ProdDeploy` to the contract's skill list and re-run `nornyx check`. What breaks first - the check, or the assertion?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 05: Keep Secrets Out of Model Context](../lab_05_secret_boundary/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 07: Harness Flow: Tests Before Completion ->](../lab_07_harness_flow/THEORY.md)
