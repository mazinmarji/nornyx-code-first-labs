<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 30 - Negative Controls, Bypass, and Runtime Conformance

**Part V | Hero | proof: typed decision / evidence**

> Coverage is a claim about surfaces, and the honest way to state it is to demonstrate the gap.

**Question.** Does adapter coverage mean the whole application is governed?

**Answer.** No. Cooperative Tier 2 covers declared wrapped surfaces only; bypass must remain visible as a negative control.

## Run it

```bash
python labs.py run 30
```

Interactive versions (theory and editable code cells together): `python labs.py gui 30` (Jupyter) or `python labs.py marimo 30` (reactive)

Source: [`lab_30_conformance_bypass/run_lab30.py`](run_lab30.py)

## Nornyx's role here

The conformance kit executes real supported adapter paths and records declared coverage versus observed behavior.

## How it works

- `underlying_action()` is called directly, with no adapter anywhere near it. The ledger records the bypass. This is a *negative control*: the lab proves the limit rather than hiding it.
- The adapter conformance kit is then run as a separate process, requiring both crewai and langgraph, writing a JSON report of declared coverage versus observed behaviour.
- Read the report's coverage section as the honest scope statement for Labs 26 and 27.

## What to watch for

A direct underlying function call executes outside the adapter; conformance is run separately.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Cooperative Tier-2 enforcement on declared wrapped surfaces, with a conformance kit that states the coverage. | Everything else. Tier-3 independent runtime assurance needs an external enforcement or attestation system Nornyx does not provide. |

**Do not overclaim.** Tier 3 independent runtime assurance requires an external enforcement/attestation system.

## Where this lands in the frameworks

- **NIST AI RMF** - MEASURE - measure and publish the limits of your controls.
- **EU AI Act** - Art. 9 (risk management) - residual risk must be stated, not assumed away.
- **ISO/IEC 42001** - A.5 - AI system impact assessment includes what is not covered.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Write down the sentence you would put in an audit report about what Labs 26 and 27 prove. Then check it against the conformance JSON.
- List three surfaces in your own stack that are currently unwrapped.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 29: Occurrences, Retries, Loops, Parallel Branches, and Resume](../lab_29_occurrences_resume/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 31: OpenID AuthZEN Interoperability ->](../lab_31_authzen/THEORY.md)
