<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 22 - Human Approval: Role, Action, Evidence, Revision, and Time

**Part IV | Advanced | proof: typed decision / evidence**

> An approval is a composite claim, and every part of it is checkable.

**Question.** What makes an approval valid rather than just a yes/no flag?

**Answer.** The approver must be human, eligible, within time, bound to the exact action/revision, and reference required evidence.

## Run it

```bash
python labs.py run 22
```

Interactive versions (theory and editable code cells together): `python labs.py gui 22` (Jupyter) or `python labs.py marimo 22` (reactive)

Source: [`lab_22_human_approval/run_lab22.py`](run_lab22.py)

## Nornyx's role here

ApprovalAssertion + ApprovalRequest and ZoneCrossingRequest implement the composed approval semantics.

## How it works

- `ApprovalAssertion` carries approver ref, actor type, role, action ref, subject revision, issued/expiry times, and required evidence refs.
- An assertion with `claimed_actor_type='ai_tool'` is rejected with `APPROVAL_NON_HUMAN` - an AI cannot approve its own action.
- The equivalent human assertion is accepted, and supplying it turns the Lab 18 external crossing from APPROVAL_REQUIRED into ALLOW.
- Note what is validated: role eligibility, action binding, revision binding, time window, evidence references. Miss any one and the approval is not valid.
- Action scope is checked first, and it is context-dependent. A bare `ApprovalRequest` is checked against the requirement's own action scope (`approve_agentic_network_contract`); the same assertion inside a zone crossing is checked against that gate's action classes (`external_share`). Pass the wrong one and you get `APPROVAL_ACTION_MISMATCH` before the approver is even looked at - which is why the lab builds two assertions that differ only in `action_ref`.

## What to watch for

AI approval is rejected; a valid human approval permits the governed external crossing.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates the structure and binding of a supplied approval assertion. | Authenticate the human and run the approval UI. Nornyx cannot tell a real signature from a well-formed string. |

**Do not overclaim.** Nornyx validates a supplied assertion; it does not authenticate the human or operate an approval UI.

## Where this lands in the frameworks

- **EU AI Act** - Art. 14 (human oversight) - the closest thing in this course to the Article's intent.
- **ISO/IEC 42001** - A.9 - human involvement in AI system use.
- **NIST AI RMF** - GOVERN and MANAGE - documented human decision points.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Shift `decision_at` past `expires_at` and re-evaluate. Expiry is not decoration.
- Change `subject_revision` to a different commit. An approval for other code is not an approval.
- Drop one entry from `evidence_refs`. Which code comes back?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 21: Handoff Transfers Responsibility, Not Authority](../lab_21_handoff/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 23: Revocation and Temporal Validity ->](../lab_23_revocation_time/THEORY.md)
