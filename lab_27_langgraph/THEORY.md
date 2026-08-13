<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 27 - LangGraph: Govern Synchronous StateGraph Nodes

**Part V | Hero | proof: typed decision / evidence**

> A governed node is an ordinary node that asks first.

**Question.** Can Nornyx govern a real LangGraph node including occurrence identity?

**Answer.** Yes, for supported synchronous StateGraph nodes explicitly wrapped with the adapter.

## Run it

```bash
python labs.py run 27
```

Interactive versions (theory and editable code cells together): `python labs.py gui 27` (Jupyter) or `python labs.py marimo 27` (reactive)

Source: [`lab_27_langgraph/run_lab27.py`](run_lab27.py)

## Nornyx's role here

make_governed_node maps public Runtime.execution_info to Nornyx occurrence/attempt state.

## How it works

- The same `business_node` is compiled into two `StateGraph`s. The unwrapped one increments state and records a `node_executed` row.
- The governed one is produced by `make_governed_node` with a `SurfaceBinding` for `node.refund`, and is denied before the callable runs.
- `EvidenceRecorder.for_occurrences` is used here because graphs loop and retry - occurrence identity is set up in advance for Lab 29.
- The adapter reads LangGraph's public `Runtime.execution_info`; it does not monkey-patch internals.

## What to watch for

The plain node executes; the governed unauthorized node is denied before the callable runs.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Governs explicitly wrapped synchronous StateGraph nodes and maps public execution metadata to occurrence state. | Wrap what matters. Async nodes, remote execution, graph topology, and subgraph/ToolNode internals are not automatically covered. |

**Do not overclaim.** Async nodes, remote execution, graph topology, and implicit subgraph/ToolNode internals are not automatically covered.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM06 Excessive Agency.
- **NIST AI RMF** - MANAGE - enforcement inside the orchestration layer.
- **EU AI Act** - Art. 14 and Art. 15.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add a second node that is not wrapped and let it call the same business function. Count the ledger rows.
- Add a conditional edge that loops the governed node twice. Lab 29 explains why that needs occurrence identity.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 26: CrewAI: Govern a Synchronous Tool](../lab_26_crewai/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 28: Validate Runtime-Event Evidence ->](../lab_28_runtime_evidence/THEORY.md)
