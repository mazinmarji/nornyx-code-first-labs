<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 17 - Declare Identities and Capabilities

**Part IV | Advanced | proof: typed decision / evidence**

> A role name is a string. Authority is a computed decision.

**Question.** Is an agent name or framework role enough to prove what it may do?

**Answer.** No. Identity and capability holdings must be explicit and evaluated against effective governance.

## Run it

```bash
python labs.py run 17
```

Interactive versions (theory and editable code cells together): `python labs.py gui 17` (Jupyter) or `python labs.py marimo 17` (reactive)

Source: [`lab_17_identity_capability/run_lab17.py`](run_lab17.py)

## Nornyx's role here

The lock-verified Authorizer evaluates CapabilityRequest values against identities, memberships, direct holdings, and delegation.

## How it works

- `prepare_support_network()` runs the full design-time chain: `agentic-network generate`, then `lock`, then `lock-check`, and only then constructs the `Authorizer` from the validated contract plus verified lock.
- Two `CapabilityRequest` evaluations are made for the *same* capability from different identities.
- `identity.refund_agent` is allowed - via delegation, which Lab 20 unpacks. `identity.policy_advisor` is denied with `CAPABILITY_DENIED`.
- The result is a typed `Decision` with an effect, a code, and a basis - not a boolean and not an exception.

## What to watch for

RefundAgent receives refund-proposal capability via delegation; PolicyAdvisor is denied the same capability.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Evaluates typed requests against identities, memberships, direct holdings, and delegations, at a given decision time. | Authenticate the process that claims to be `identity.refund_agent`. The SPI takes the claim at face value. |

**Do not overclaim.** The SPI does not authenticate the real process claiming an identity.

## Where this lands in the frameworks

- **NIST AI RMF** - GOVERN and MANAGE - documented authority, evaluated rather than assumed.
- **ISO/IEC 42001** - A.3 - roles and responsibilities made explicit.
- **EU AI Act** - Art. 14 (human oversight) - bounded, inspectable agent authority.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Print `allowed.basis` and `denied.basis`. The basis is why the decision went the way it did.
- Ask the authorizer about an identity that does not exist. Is 'unknown' the same as 'denied'?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 16: Import External SBOM and Secret-Scan Evidence](../lab_16_external_evidence/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 18: Memberships and Trust Zones ->](../lab_18_membership_zones/THEORY.md)
