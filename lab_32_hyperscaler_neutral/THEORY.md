<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 32 - Hyperscaler-Neutral Governance Strategy

**Part VI | Hero | proof: typed decision / evidence**

> Meaning in Nornyx, exchange at the boundary, enforcement in the PEP.

**Question.** How should Nornyx integrate with cloud gateways, IAM, agents, MCPs, and other PEPs without becoming provider-specific?

**Answer.** Keep governance meaning and evidence portable, use a standard exchange at the boundary, and let the chosen PEP/runtime enforce.

## Run it

```bash
python labs.py run 32
```

Interactive versions (theory and editable code cells together): `python labs.py gui 32` (Jupyter) or `python labs.py marimo 32` (reactive)

Source: [`lab_32_hyperscaler_neutral/run_lab32.py`](run_lab32.py)

## Nornyx's role here

The code builds a tiny PEP around the AuthZEN exchange to demonstrate the architectural split.

## How it works

- `PortablePEP` is eleven lines: evaluate, refuse unless the decision is true, otherwise call the action. That is the entire shape of a policy enforcement point.
- An allowed request executes the business action once. A denied request raises before it, and the ledger count stays at 1.
- The same PEP role could be filled by a cloud API gateway, a service mesh sidecar, or a framework adapter. The architecture does not change.

## What to watch for

An allowed portable request executes once; a denied request leaves the side-effect count unchanged.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Portable governance meaning and portable evidence, with a standard exchange shape. | Own the PEP, the gateway, IAM, sandboxing, and telemetry. This sample PEP is training code. |

**Do not overclaim.** The sample PEP is training code. Nornyx Core does not own hyperscaler gateway deployment, IAM, sandboxing, or telemetry.

## Where this lands in the frameworks

- **NIST AI RMF** - GOVERN and MANAGE - avoid vendor-coupled control logic.
- **ISO/IEC 42001** - A.10 - portability across suppliers.
- **EU AI Act** - Art. 26 - deployer obligations do not move to the cloud vendor.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Replace the lambda with a call to a mock HTTP PDP. The lab should behave identically.
- Name which of your production components is the PEP today. If the answer is 'none', that is the finding.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 31: OpenID AuthZEN Interoperability](../lab_31_authzen/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 33: Capstone: Build the Governed Acme AI Service Platform ->](../lab_33_capstone/THEORY.md)
