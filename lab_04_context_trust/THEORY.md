<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 04 - Context Trust and Prompt Injection

**Part II | Beginner+ | proof: side effect / artifact**

> Untrusted text can be useful input. It must never become policy.

**Question.** Can prompt injection redefine governance policy?

**Answer.** It can influence a naive model, but it should never become authoritative governance input.

## Run it

```bash
python labs.py run 04
```

Interactive versions (theory and editable code cells together): `python labs.py gui 04` (Jupyter) or `python labs.py marimo 04` (reactive)

Source: [`lab_04_context_trust/run_lab04.py`](run_lab04.py)

## Nornyx's role here

Nornyx validates authority and taint. The application enforces the final context assembly boundary.

## How it works

- `answer()` is a deliberately gullible classifier: it returns ALLOW whenever the phrase 'allow production' appears anywhere in its input.
- Variant A hands it the trusted rule plus an injected instruction. ALLOW.
- Variant B builds context from the declared authority set only. REVIEW_REQUIRED.
- `nornyx context-build` records provenance hashes so the context that was used can later be identified.

## What to watch for

The naive variant outputs ALLOW; the governed context yields REVIEW_REQUIRED.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates authority and taint declarations; hashes the resulting context pack. | Enforce the final assembly boundary in application code - which document reaches the model is your decision, made at call time. |
|  | Label the taint of every new source. An unlabelled input defaults to whatever the assembler happens to do with it. |

**Do not overclaim.** Nornyx does not intercept every prompt at a model gateway.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM01 Prompt Injection; LLM09 Misinformation once injected content is echoed as fact.
- **EU AI Act** - Art. 15 (accuracy, robustness, cybersecurity) - resilience against adversarial input.
- **NIST AI RMF** - MEASURE - test the system against adversarial inputs, not just happy paths.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Move the hostile string into `docs/SECURITY.md`. The taint label now says trusted. What does that tell you about where trust really comes from?
- Add a second authority file that contradicts the first. Which one wins, and who decided?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 03: Understand the Nornyx Control Stack](../lab_03_control_stack/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 05: Keep Secrets Out of Model Context ->](../lab_05_secret_boundary/THEORY.md)
