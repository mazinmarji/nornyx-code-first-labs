<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 20 - Bounded Delegation

**Part IV | Advanced | proof: typed decision / evidence**

> Delegation is a bounded, dated, revocable grant - not inheritance.

**Question.** How can one agent temporarily grant another a bounded capability?

**Answer.** Use an explicit delegation with purpose, scope, validity window, depth, gates, evidence, and onward-delegation rules.

## Run it

```bash
python labs.py run 20
```

Interactive versions (theory and editable code cells together): `python labs.py gui 20` (Jupyter) or `python labs.py marimo 20` (reactive)

Source: [`lab_20_delegation/run_lab20.py`](run_lab20.py)

## Nornyx's role here

DelegationRequest validates the delegation; CapabilityRequest exposes delegation as the decision basis.

## How it works

- `DelegationRequest('delegation.refund_proposal')` validates the delegation itself: purpose, scope, validity window, depth, gates, evidence, onward-delegation rules.
- The follow-up `CapabilityRequest` for the delegated capability is allowed, and `decision.basis` names the delegation as the reason.
- The lab asserts `any(b.kind == 'delegation' for b in ...basis)` - the point is not that it was allowed, but that the reason is inspectable.

## What to watch for

The canonical refund delegation is ALLOW and its capability decision names the delegation basis.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates the delegation and exposes it as the decision basis. | Authenticate the delegate. Delegation is not process identity, and it is not blanket role inheritance. |

**Do not overclaim.** Delegation is not process identity authentication or unrestricted role inheritance.

## Where this lands in the frameworks

- **NIST AI RMF** - GOVERN - documented, time-bound authority.
- **ISO/IEC 42001** - A.3 - accountability that survives handover.
- **EU AI Act** - Art. 14 and Art. 26 - bounded autonomy under deployer control.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Print the full basis chain. Can you reconstruct the authority story from it alone?
- Look up the delegation's depth setting. What stops the delegate from delegating onward?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 19: Control Data Sharing Across Zones](../lab_19_data_sharing/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 21: Handoff Transfers Responsibility, Not Authority ->](../lab_21_handoff/THEORY.md)
