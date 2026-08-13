<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 23 - Revocation and Temporal Validity

**Part IV | Advanced | proof: typed decision / evidence**

> Authority is evaluated at a moment in time, and the moment is an input.

**Question.** Can authority that was once valid remain valid forever?

**Answer.** No. Identities, memberships, delegations, handoffs, approvals, and revocations are evaluated at decision_at.

## Run it

```bash
python labs.py run 23
```

Interactive versions (theory and editable code cells together): `python labs.py gui 23` (Jupyter) or `python labs.py marimo 23` (reactive)

Source: [`lab_23_revocation_time/run_lab23.py`](run_lab23.py)

## Nornyx's role here

The lab adds a schema-valid revocation targeting the canonical delegation, regenerates/locks, then reevaluates.

## How it works

- The lab edits the canonical contract in a disposable copy, appending a schema-valid revocation targeting `delegation.refund_proposal`.
- Adding the revocation alone is not enough, and Nornyx refuses to generate until the rest follows. A delegation that is revoked cannot still declare `status: active` (`AN_DELEGATION_REVOKED`), and a `delegates_to` relation cannot go on asserting it (`AN_RELATION_CONTRADICTORY`). Withdrawing authority means retiring everything that asserted it - the contract has to stay internally consistent.
- It then regenerates and re-locks - a governance change must flow through the same design-time chain as anything else.
- Evaluating the delegation at `AS_OF` now returns `DELEGATION_INACTIVE`.
- Compare with Lab 20: identical request, identical code, different contract state and therefore a different answer.

## What to watch for

The previously valid delegation becomes DELEGATION_INACTIVE.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Evaluates identities, memberships, delegations, handoffs, approvals, and revocations against `decision_at`. | Follow revision and re-approval discipline for a real revocation. Editing YAML in a script is a teaching shortcut. |

**Do not overclaim.** A real governance change should also follow the project's revision and re-approval discipline.

## Where this lands in the frameworks

- **NIST AI RMF** - MANAGE - respond to changed risk, including withdrawal of authority.
- **ISO/IEC 42001** - A.6 - controlled change.
- **EU AI Act** - Art. 26 (deployer obligations) and Art. 72 (post-market monitoring).

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Set `effective_at` later than `AS_OF`. The delegation should be live again - revocation is dated, not retroactive.
- How would you prove, after an incident, what the authority state was at 14:05 last Tuesday?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 22: Human Approval: Role, Action, Evidence, Revision, and Time](../lab_22_human_approval/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 24: Generate Agentic Controls and Verify the Network Lock ->](../lab_24_agentic_lock/THEORY.md)
