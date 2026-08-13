<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 29 - Occurrences, Retries, Loops, Parallel Branches, and Resume

**Part V | Hero | proof: typed decision / evidence**

> A loop is not a replay, and a resume is not a restart.

**Question.** How do we avoid treating legitimate repeated work as replay?

**Answer.** Give each logical operation/occurrence/attempt explicit identity and resume from a validated cumulative prefix.

## Run it

```bash
python labs.py run 29
```

Interactive versions (theory and editable code cells together): `python labs.py gui 29` (Jupyter) or `python labs.py marimo 29` (reactive)

Source: [`lab_29_occurrences_resume/run_lab29.py`](run_lab29.py)

## Nornyx's role here

Runtime-events 1.1 explicit mode and EvidenceRecorder.for_occurrences/resume model repeated execution.

## How it works

- `RuntimeOccurrence(node, occurrence_id, attempt)` gives each logical execution an explicit identity.
- Two occurrences of the same node - `visit-001` and `visit-002` - are recorded and both validate.
- `EvidenceRecorder.resume()` reconstructs a recorder from a previously validated stream and appends to it; the printed event counts show cumulative growth.
- Without occurrence identity, the second visit is indistinguishable from a replayed first visit.

## What to watch for

Two distinct occurrences validate and the resumed stream grows cumulatively.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Models repeated execution explicitly and validates a cumulative stream across resumes. | Supply stable occurrence identities. Differential chunks and multi-producer merging are not supported by this recorder model. |

**Do not overclaim.** Differential chunks and multi-producer merging are not supported by this recorder model.

## Where this lands in the frameworks

- **EU AI Act** - Art. 12 - logs that stay coherent across retries.
- **NIST AI RMF** - MEASURE - repeatable, interpretable telemetry.
- **ISO/IEC 42001** - A.6 - operational records.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Reuse `visit-001` for the second occurrence. What does validation say, and is that the behaviour you want?
- Bump `attempt` instead of the occurrence id. Model a retry versus a fresh visit and say which is which.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 28: Validate Runtime-Event Evidence](../lab_28_runtime_evidence/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 30: Negative Controls, Bypass, and Runtime Conformance ->](../lab_30_conformance_bypass/THEORY.md)
