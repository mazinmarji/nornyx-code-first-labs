<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 18 - Memberships and Trust Zones

**Part IV | Advanced | proof: typed decision / evidence**

> A destination existing is not permission to go there.

**Question.** Can an agent cross a boundary merely because the destination exists?

**Answer.** No. Source membership, declared transition, gate semantics, and sometimes approval are required.

## Run it

```bash
python labs.py run 18
```

Interactive versions (theory and editable code cells together): `python labs.py gui 18` (Jupyter) or `python labs.py marimo 18` (reactive)

Source: [`lab_18_membership_zones/run_lab18.py`](run_lab18.py)

## Nornyx's role here

ZoneCrossingRequest produces typed ALLOW/DENY/APPROVAL_REQUIRED decisions.

## How it works

- A `ZoneCrossingRequest` from `zone.support_internal` to `zone.customer_channel` returns `APPROVAL_REQUIRED` - the transition is declared, but its gate demands a human.
- The same identity crossing *from* a zone it holds no membership in is denied outright.
- Three distinct effects matter here: ALLOW, DENY, and APPROVAL_REQUIRED. The third is not a soft deny; it is a blocked operation with a named path forward.

## What to watch for

The declared external crossing requires approval; a crossing from a zone without membership is denied.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Produces typed crossing decisions from membership, declared transitions, and gate semantics. | Enforce the decision. Without a PEP or adapter actually calling this, the crossing is cooperative advice. |

**Do not overclaim.** A decision is cooperative unless a PEP/adapter actually enforces it.

## Where this lands in the frameworks

- **NIST AI RMF** - MANAGE - boundary controls between trust domains.
- **EU AI Act** - Art. 14 - human oversight at the boundary that matters.
- **ISO/IEC 42001** - A.9 - controlled use of AI systems.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Treat APPROVAL_REQUIRED as a deny in your PEP, then as an allow. Only one of those is a defensible reading.
- Find the declared transition in `support_network.nyx` and change its gate. Regenerate, re-lock, re-evaluate.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 17: Declare Identities and Capabilities](../lab_17_identity_capability/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 19: Control Data Sharing Across Zones ->](../lab_19_data_sharing/THEORY.md)
