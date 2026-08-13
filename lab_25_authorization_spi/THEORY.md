<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 25 - Framework-Neutral Authorization SPI

**Part V | Advanced | proof: typed decision / evidence**

> The SPI answers a question. It never performs an action.

**Question.** How does application code ask Nornyx a runtime authorization question?

**Answer.** Construct a typed request, evaluate it through a lock-verified Authorizer, then let a PEP decide whether to execute.

## Run it

```bash
python labs.py run 25
```

Interactive versions (theory and editable code cells together): `python labs.py gui 25` (Jupyter) or `python labs.py marimo 25` (reactive)

Source: [`lab_25_authorization_spi/run_lab25.py`](run_lab25.py)

## Nornyx's role here

The public nornyx.agentic SPI exposes load_authorizer, typed requests, Decision, EvaluationContext, and EvidenceRecorder.

## How it works

- Three evaluations show the decision space: an allowed capability, a denied one, and a third that fails with `REVISION_MISMATCH` because the observed subject revision does not match the contract's.
- `EvidenceRecorder` then records the allowed decision and a separate `tool_invoked` observation, and `validate()` reports on the stream.
- Decision and observation are deliberately different event kinds: one is what the authorizer said, the other is what someone claims happened.
- Nothing in this lab executes a business action - which is why the SPI is safe to call anywhere.

## What to watch for

Allowed, denied, and revision-mismatch decisions are demonstrated and a runtime-event stream validates locally.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Deterministic, PDP-like typed decisions plus a standard evidence event stream. | Be the PEP. The Authorizer runs no tool and authenticates no caller. |

**Do not overclaim.** The Authorizer executes no tool and authenticates no caller.

## Where this lands in the frameworks

- **NIST AI RMF** - MANAGE and MEASURE - decisions and observations both recorded.
- **EU AI Act** - Art. 12 (record-keeping/logging).
- **ISO/IEC 42001** - A.6/A.9 - operation and monitoring.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Record an observation for a capability that was denied. The recorder accepts it. Validation is about structure, not honesty.
- Open `runtime_events.json` and find the contract digest, lock digest, and subject revision on each event.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 24: Generate Agentic Controls and Verify the Network Lock](../lab_24_agentic_lock/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 26: CrewAI: Govern a Synchronous Tool ->](../lab_26_crewai/THEORY.md)
