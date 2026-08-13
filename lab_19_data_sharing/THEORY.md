<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 19 - Control Data Sharing Across Zones

**Part IV | Advanced | proof: typed decision / evidence**

> Being allowed to read something is not being allowed to forward it.

**Question.** Can an authorized agent share any data it can read?

**Answer.** No. Sharing has its own allowlists, and sensitive categories are never shareable.

## Run it

```bash
python labs.py run 19
```

Interactive versions (theory and editable code cells together): `python labs.py gui 19` (Jupyter) or `python labs.py marimo 19` (reactive)

Source: [`lab_19_data_sharing/run_lab19.py`](run_lab19.py)

## Nornyx's role here

DataShareRequest evaluates categories against trust-zone allowlists and the closed sensitive set.

## How it works

- A `DataShareRequest` carrying the `declared_policy` category between two identities in the same internal zone is allowed.
- The same share carrying the `tokens` category is denied with code `SENSITIVE_SHARING` - a closed set of categories is never shareable, regardless of zone allowlists.
- Note the request shape: source identity, target identity, categories, source zone, target zone. Sharing is modelled as its own action, not as a side effect of reading.

## What to watch for

declared_policy is allowed internally; tokens is denied with SENSITIVE_SHARING.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Evaluates declared categories against zone allowlists and the closed sensitive set. | Classify the payload truthfully. Nornyx trusts your category labels; it does not inspect the bytes. |

**Do not overclaim.** Classification labels are producer assertions; Nornyx does not inspect every payload semantically.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM02 Sensitive Information Disclosure.
- **EU AI Act** - Art. 10 (data governance); GDPR purpose limitation in spirit.
- **ISO/IEC 42001** - A.7 - data controls across the AI life cycle.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Mislabel a token payload as `declared_policy`. It is allowed. Now you know where the trust boundary really sits.
- Try a cross-zone share of an allowlisted category. Does the zone pair change the answer?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 18: Memberships and Trust Zones](../lab_18_membership_zones/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 20: Bounded Delegation ->](../lab_20_delegation/THEORY.md)
