<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 05 - Keep Secrets Out of Model Context

**Part II | Beginner+ | proof: side effect / artifact**

> The cheapest way to not leak a secret is to never put it in the context.

**Question.** How do we prevent a local .env or credential file from entering model context?

**Answer.** Exclude secret-bearing paths from the declared context and gate the context pack before model use.

## Run it

```bash
python labs.py run 05
```

Interactive versions (theory and editable code cells together): `python labs.py gui 05` (Jupyter) or `python labs.py marimo 05` (reactive)

Source: [`lab_05_secret_boundary/run_lab05.py`](run_lab05.py)

## Nornyx's role here

Nornyx context-build produces a provenance-hashed context pack from the validated declaration.

## How it works

- The lab writes a real-looking `.env` next to the source, then builds a naive context by concatenating files.
- `fake_model()` returns LEAK if the secret string is anywhere in its input - a detector, not a model.
- `nornyx context-build` produces the pack from the declared `include:` globs only. The lab then asserts the secret string is absent from the built pack.
- The proof is a substring assertion over the generated artifact, not a promise.

## What to watch for

The generated context does not contain the demo secret value.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Builds the context pack from the declared include set and hashes it. | Gate the pack before model use, and keep secrets in a secrets manager. |
|  | Path exclusion is not secret rotation: it cannot revoke a credential that already leaked. |

**Do not overclaim.** Pattern exclusion and policy declaration are not a secrets manager and do not revoke leaked credentials.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM02 Sensitive Information Disclosure.
- **EU AI Act** - Art. 15 (cybersecurity) and Art. 10 (data governance).
- **ISO/IEC 42001** - A.7 (data for AI systems) - know what data enters the system.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add `**/*` to the include globs and re-run. The assertion should fail - confirm that it does, because a control you never saw fail is a control you have not tested.
- Put the secret inside `src/app.py` instead. Does path-based exclusion still help?

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 04: Context Trust and Prompt Injection](../lab_04_context_trust/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 06: Skills and Least Privilege for Coding Agents ->](../lab_06_least_privilege/THEORY.md)
