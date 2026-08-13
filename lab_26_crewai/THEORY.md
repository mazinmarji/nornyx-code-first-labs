<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 26 - CrewAI: Govern a Synchronous Tool

**Part V | Hero | proof: typed decision / evidence**

> Wrapping the tool is what makes the framework governable.

**Question.** Can the same CrewAI task be run with and without Nornyx and prove the denied business callable did not execute?

**Answer.** Yes, on the supported synchronous wrapped tool surface.

## Run it

```bash
python labs.py run 26
```

Interactive versions (theory and editable code cells together): `python labs.py gui 26` (Jupyter) or `python labs.py marimo 26` (reactive)

Source: [`lab_26_crewai/run_lab26.py`](run_lab26.py)

## Nornyx's role here

The supported adapter wraps CrewAI BaseTool._run and gates the business callable through the core SPI before execution.

## How it works

- A `DeterministicLLM` replaces the model so the crew is fully offline and reproducible: turn one always emits an Action for the tool, turn two finishes.
- Variant A runs a plain `BaseTool` through the real CrewAI executor. The ledger records one `business_action_executed`.
- Variant B wraps the *same* callable with `make_governed_tool` and a `SurfaceBinding` naming the surface, identity, and capability. `identity.policy_advisor` lacks `propose_refund_under_limit`, so the tool is denied inside the native executor.
- Acceptance criterion: `ledger.count('business_action_executed') == 0`. The callable did not run - measured, not asserted rhetorically.

## What to watch for

Plain CrewAI executes the callable once; the governed PolicyAdvisor tool request is denied and ledger executions remain zero.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| The supported adapter gates `BaseTool._run` through the SPI before the business callable is reached. | Wrap every surface you care about. Async tools, agent/task interception, and direct Python calls are outside declared coverage. |

**Do not overclaim.** Coverage is synchronous tool invocation only; async, agent/task interception, and direct bypass are outside declared coverage.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM06 Excessive Agency - enforcement at the tool boundary.
- **EU AI Act** - Art. 14 and Art. 15.
- **NIST AI RMF** - MANAGE - controls applied where the action happens.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Change the binding's identity to `identity.refund_agent` and re-run. It should execute - and the ledger should say 1.
- Call the underlying `business_action()` directly after wrapping. Nothing stops you. That is Lab 30.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 25: Framework-Neutral Authorization SPI](../lab_25_authorization_spi/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 27: LangGraph: Govern Synchronous StateGraph Nodes ->](../lab_27_langgraph/THEORY.md)
