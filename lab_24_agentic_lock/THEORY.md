<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 24 - Generate Agentic Controls and Verify the Network Lock

**Part V | Advanced | proof: typed decision / evidence**

> A decision is only trustworthy if you know exactly which contract produced it.

**Question.** How do runtime decisions know they are using the exact reviewed contract?

**Answer.** Load only from a validated contract plus a verified content-addressed network lock.

## Run it

```bash
python labs.py run 24
```

Interactive versions (theory and editable code cells together): `python labs.py gui 24` (Jupyter) or `python labs.py marimo 24` (reactive)

Source: [`lab_24_agentic_lock/run_lab24.py`](run_lab24.py)

## Nornyx's role here

agentic-network generate/lock/lock-check binds deterministic artifacts and contract content.

## How it works

- `generate` produces deterministic control artifacts; `lock` binds the contract content and those artifacts into a content-addressed lock; `lock-check` verifies the triple still agrees.
- The lab then changes a single descriptive phrase in the contract - not a rule, just prose.
- `lock-check` fails anyway. The lock binds bytes, not intent, and that is precisely what makes it useful.
- Every `Authorizer` in Labs 17-33 is constructed only after this check passes.
- Note the `--as-of` on the opening `nornyx check`. The canonical fixture's approvals and evidence carry real expiry dates, so validating it against today reports `APPROVAL_EXPIRED` and `EVIDENCE_STALE` - correctly. Governance validation is time-relative, which is why every dated command in this course carries the same pinned timestamp.

## What to watch for

The lock passes before an edit and fails after contract drift.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Binds the exact contract revision and its deterministic artifacts, and detects any drift. | Understand that the lock says nothing about live execution. It is a design-time integrity control. |

**Do not overclaim.** The lock binds bytes and revision state; it does not attest live execution.

## Where this lands in the frameworks

- **EU AI Act** - Art. 11/Annex IV and Art. 12 - identified, versioned technical documentation.
- **ISO/IEC 42001** - A.6 - configuration control.
- **NIST AI RMF** - MANAGE - integrity of deployed controls.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Re-run `lock` after the edit and then `lock-check`. Green again. Who is supposed to notice that a human re-locked a changed contract?
- Modify a generated artifact instead of the contract. Does the lock catch that too?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 23: Revocation and Temporal Validity](../lab_23_revocation_time/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 25: Framework-Neutral Authorization SPI ->](../lab_25_authorization_spi/THEORY.md)
