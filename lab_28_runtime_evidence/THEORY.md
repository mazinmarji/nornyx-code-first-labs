<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 28 - Validate Runtime-Event Evidence

**Part V | Hero | proof: typed decision / evidence**

> Validation proves the records fit the contract. It does not prove the records are true.

**Question.** After an action runs, how do we prove the supplied event stream belongs to the exact governance state?

**Answer.** Bind every event to network, contract digest, lock digest, and subject revision, then validate the supplied stream.

## Run it

```bash
python labs.py run 28
```

Interactive versions (theory and editable code cells together): `python labs.py gui 28` (Jupyter) or `python labs.py marimo 28` (reactive)

Source: [`lab_28_runtime_evidence/run_lab28.py`](run_lab28.py)

## Nornyx's role here

EvidenceRecorder emits standardized events and evidence-validate checks the exact contract/lock/revision.

## How it works

- A decision and a matching `tool_invoked` observation are recorded, then written to `runtime_events.json`.
- `recorder.validate()` checks the stream in-process.
- `nornyx agentic-network evidence-validate --strict` re-checks the supplied file against the exact contract, lock, and subject revision from the outside - the same thing an auditor's machine would do.
- Both must agree. The lab asserts the CLI exits zero.

## What to watch for

The programmatic report and CLI validation pass for a correctly ordered allowed capability/tool observation.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Checks that supplied records bind to the exact contract digest, lock digest, and revision, in a valid order. | Produce honest records. Conformance is not runtime truth and not distributed causal proof. |

**Do not overclaim.** Conformance of supplied records is not runtime truth or distributed causal proof.

## Where this lands in the frameworks

- **EU AI Act** - Art. 12 (record-keeping) and Art. 19 (log retention by providers).
- **ISO/IEC 42001** - A.6/A.9 - monitoring and documented information.
- **NIST AI RMF** - MEASURE and MANAGE - evidence that survives review.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Hand-edit one field in `runtime_events.json` and re-run the CLI. Which fields are load-bearing?
- Validate the stream against a *different* lock. This is the check that makes evidence non-transferable between contract versions.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 27: LangGraph: Govern Synchronous StateGraph Nodes](../lab_27_langgraph/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 29: Occurrences, Retries, Loops, Parallel Branches, and Resume ->](../lab_29_occurrences_resume/THEORY.md)
