<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 33 - Capstone: Build the Governed Acme AI Service Platform

**Part VI | Hero | proof: typed decision / evidence**

> Every layer proves one thing, and an honest system never borrows proof from a neighbour.

**Question.** What does an end-to-end governed agentic application look like when all layers are kept honest?

**Answer.** It separates design-time contract/lock, typed authorization, bounded delegation, sharing controls, human approval, business execution, and evidence validation.

## Run it

```bash
python labs.py run 33
```

Interactive versions (theory and editable code cells together): `python labs.py gui 33` (Jupyter) or `python labs.py marimo 33` (reactive)

Source: [`lab_33_capstone/run_lab33.py`](run_lab33.py)

## Nornyx's role here

The capstone uses the canonical support network and the public SPI, records real business-side-effect markers, and validates the resulting evidence against the lock.

## How it works

- Step 1 establishes the design-time chain: contract, generated controls, verified lock.
- Steps 2-3 show direct capability and delegated capability, and record a real business side effect for the proposal.
- Step 4 contrasts an allowed internal share with a denied `tokens` share.
- Step 5 shows the external crossing blocked at APPROVAL_REQUIRED, then allowed once a valid human approval assertion is supplied - and only then is `customer_response_sent` recorded.
- Steps 6-7 record a contract-bound evidence stream and validate it from the CLI against the exact lock.
- The business ledger printed at the end is the whole argument: two side effects, each traceable to a decision that permitted it.

## What to watch for

Classification is allowed, refund proposal is delegated, token sharing is denied, external sharing pauses for human approval, and evidence validates.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Design-time contract and lock, typed authorization, approval assertion validation, evidence validation. | Identity, enforcement, deployment, and runtime attestation. The capstone is cooperative Tier 2 and fully local. |

**Do not overclaim.** The capstone remains cooperative Tier 2 and local/offline; production identity, independent enforcement, deployment, and runtime attestation are outside Nornyx Core.

## Where this lands in the frameworks

- **EU AI Act** - Arts. 9, 12, 14, 15, 17, 26 all appear somewhere in this single script.
- **NIST AI RMF** - GOVERN, MAP, MEASURE, MANAGE - one pass through the full cycle.
- **ISO/IEC 42001** - A.3, A.6, A.7, A.9 - roles, life cycle, data, and use.
- **OWASP LLM Top 10** - LLM01, LLM02, LLM06 mitigations all appear as distinct controls.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Remove the human approval from step 5b. Confirm `customer_response_sent` drops to zero. That single number is the capstone's thesis.
- Write the audit paragraph: what did this run prove, and what did it not prove? Compare it against the assurance matrix.
- Re-run every lab with `python labs.py run all` and read the report. That report is the artifact you would show a reviewer.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?
4. Can you explain why a model response, an agent action, an authorization decision, and evidence validation are four different claims?
5. Can you show a denied business callable with a side-effect count of zero?
6. Can you show which .nyx revision and lock a decision/evidence stream belongs to?
7. Can you distinguish direct capability, delegated capability, handoff responsibility, and human approval?
8. Can you name the adapter surfaces that are wrapped and the ones that are unsupported/unwrapped?
9. Can you explain why AuthZEN interoperability does not make Nornyx a hosted enterprise PDP service?
10. Can you state exactly what would be needed for Tier-3 independent runtime assurance?

---

[<- Lab 32: Hyperscaler-Neutral Governance Strategy](../lab_32_hyperscaler_neutral/THEORY.md) | [Course handbook](../THEORY.md)
