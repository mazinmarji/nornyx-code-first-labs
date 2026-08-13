<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 01 - From Assistant to Agent: Tools Create Side Effects

**Part I | Beginner | proof: side effect / artifact**

> A chatbot's worst case is a wrong sentence. An agent's worst case is a wrong transaction.

**Question.** What changes when an AI can call a function that changes state?

**Answer.** The problem moves from response quality to consequential authority: a bad answer is text, but a bad tool call can create a real side effect.

## Run it

```bash
python labs.py run 01
```

Interactive versions (theory and editable code cells together): `python labs.py gui 01` (Jupyter) or `python labs.py marimo 01` (reactive)

Source: [`lab_01_agent_tools/run_lab01.py`](run_lab01.py)

## Nornyx's role here

This lab introduces the side-effect ledger before runtime Nornyx authorization. Nornyx runtime enforcement is deliberately deferred until the reader understands the business boundary.

## How it works

- `SideEffectLedger` writes a JSON row every time a consequential function runs. It is the course's unit of proof: claims about governance are settled by counting rows.
- Variant A calls `issue_refund()` directly; the ledger shows one `refund_executed` row.
- Variant B splits the same intent into `propose_refund()`, which returns a proposal object and records nothing.
- The acceptance criterion is `ledger.count('refund_executed') == 0` - not a printed sentence.

## What to watch for

Variant A executes a refund; the bounded design produces only a proposal.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Nothing yet, deliberately. Runtime authorization arrives in Lab 17. | Design the proposal/execution split so there is a place to put an authorization check later. |
|  | Understand that this split is architecture, not enforcement: a direct call still bypasses it. |

**Do not overclaim.** Capability splitting alone is architecture, not enforcement. A direct call still bypasses it.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM06 Excessive Agency - the risk is the callable, not the prose.
- **EU AI Act** - Art. 14 (human oversight): a proposal is the seam where a human can intervene.
- **NIST AI RMF** - MAP - identify where the system can act on the world.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Call `issue_refund` from inside `propose_refund` and watch the ledger. That is what an ungoverned refactor looks like.
- Add a second event type and prove ordering: can you tell from the ledger alone whether approval preceded execution?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 00: Your First AI Assistant: Prompt, Context, and Output](../lab_00_ai_assistant/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 02: One Source of Truth: Stop Governance Artifacts from Drifting ->](../lab_02_one_source/THEORY.md)
