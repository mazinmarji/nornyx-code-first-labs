<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 21 - Handoff Transfers Responsibility, Not Authority

**Part IV | Advanced | proof: typed decision / evidence**

> Passing the work does not pass the permission.

**Question.** Does handing a task to another agent transfer the sender's authority?

**Answer.** No. The target must independently possess every capability required by the handoff.

## Run it

```bash
python labs.py run 21
```

Interactive versions (theory and editable code cells together): `python labs.py gui 21` (Jupyter) or `python labs.py marimo 21` (reactive)

Source: [`lab_21_handoff/run_lab21.py`](run_lab21.py)

## Nornyx's role here

HandoffRequest validates the declared handoff and checks target authority.

## How it works

- `HandoffRequest('handoff.high_value_escalation')` validates the declared handoff itself.
- `identity.escalation_agent` is allowed the escalation capability because it independently holds it.
- `identity.refund_agent` is still denied that capability - the existence of a handoff granted it nothing.
- Three evaluations, one lesson: responsibility moves, authority does not.

## What to watch for

The escalation agent holds the escalation capability; the refund agent does not gain it merely because handoffs exist.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates declared handoff semantics and checks the target's own authority. | Give the framework a stable interception point. Most agent frameworks hand off with a function call and no seam. |

**Do not overclaim.** The SPI authorizes declared handoff semantics; frameworks need their own stable interception surface.

## Where this lands in the frameworks

- **NIST AI RMF** - GOVERN - accountability across transfers.
- **ISO/IEC 42001** - A.3 - defined responsibilities.
- **EU AI Act** - Art. 14 - oversight must survive the handoff.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Remove the escalation capability from the target identity, regenerate, re-lock. Does the handoff still validate while the capability fails?
- Distinguish, in one sentence each, delegation (Lab 20) from handoff. Most incident reports blur them.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 20: Bounded Delegation](../lab_20_delegation/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 22: Human Approval: Role, Action, Evidence, Revision, and Time ->](../lab_22_human_approval/THEORY.md)
