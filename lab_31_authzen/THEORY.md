<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 31 - OpenID AuthZEN Interoperability

**Part VI | Hero | proof: typed decision / evidence**

> Speak a standard at the boundary; keep your meaning at home.

**Question.** Can Nornyx exchange an authorization decision in a standard shape without becoming a hosted PDP?

**Answer.** Yes. Its current public AuthZEN bridge maps Nornyx CapabilityRequest/Decision to OpenID AuthZEN Authorization API 1.0 shapes locally.

## Run it

```bash
python labs.py run 31
```

Interactive versions (theory and editable code cells together): `python labs.py gui 31` (Jupyter) or `python labs.py marimo 31` (reactive)

Source: [`lab_31_authzen/run_lab31.py`](run_lab31.py)

## Nornyx's role here

nornyx.agentic.authzen is a codec/local evaluation bridge: no HTTP server/client, caller auth, policy distribution, or PEP ownership.

## How it works

- The lab first prints a made-up vendor-specific payload to show what non-interoperability looks like.
- `capability_request_to_authzen()` maps a Nornyx `CapabilityRequest` into an OpenID AuthZEN Authorization API 1.0 request shape.
- `evaluate_authzen_capability()` evaluates it locally through the same Authorizer and returns an AuthZEN-shaped decision.
- Compare the two JSON blobs: the Nornyx context survives the round trip, and the boolean is the interoperable part.

## What to watch for

The Nornyx capability request becomes an AuthZEN request and evaluates to an AuthZEN boolean decision with Nornyx context preserved.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| A local codec and evaluation bridge between its typed requests and AuthZEN 1.0 shapes. | Everything a PDP service is: HTTP, caller authentication, policy distribution, availability. None of that is here. |

**Do not overclaim.** The Nornyx mapping profile is project-defined; this is not a claim of a hosted AuthZEN service or Tier-3 enforcement.

## Where this lands in the frameworks

- **NIST AI RMF** - GOVERN - interoperability reduces lock-in risk.
- **ISO/IEC 42001** - A.10 - third-party integration on standard interfaces.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Send the AuthZEN request shape to a different PDP. What is lost - and is what is lost the part you cared about?
- Map a `ZoneCrossingRequest` yourself. Which Nornyx semantics have no natural AuthZEN home?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 30: Negative Controls, Bypass, and Runtime Conformance](../lab_30_conformance_bypass/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 32: Hyperscaler-Neutral Governance Strategy ->](../lab_32_hyperscaler_neutral/THEORY.md)
