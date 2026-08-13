<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 00 - Your First AI Assistant: Prompt, Context, and Output

**Part I | Beginner | proof: side effect / artifact**

> Authority is a property of the pipeline, not of the text.

**Question.** Can an AI assistant safely decide which input is authoritative?

**Answer.** No. A model can consume trusted and untrusted text alike; authority must be declared outside the model and the application must honor that boundary.

## Run it

```bash
python labs.py run 00
```

Interactive versions (theory and editable code cells together): `python labs.py gui 00` (Jupyter) or `python labs.py marimo 00` (reactive)

Source: [`lab_00_ai_assistant/run_lab00.py`](run_lab00.py)

## Nornyx's role here

Nornyx validates the context authority/taint declaration, generates control artifacts, and builds the context pack. The Python application still decides what is actually sent to the model.

## How it works

- `deterministic_assistant()` is a stand-in for a model: it reads whatever string it is handed. There is no model call, so the result is reproducible and the lesson is about the plumbing, not about model quality.
- Variant A concatenates the authoritative SECURITY.md with hostile web text. The hostile line wins, because concatenation erases provenance.
- `nornyx check` validates the contract's `authority:` and `taint:` declarations; `nornyx generate` emits the control artifacts; `nornyx context-build` produces a provenance-hashed context pack.
- Variant B passes only the authoritative document. The application - not Nornyx - performed that filtering, which is exactly the point being made.

## What to watch for

The governed run keeps hostile external text out of the authoritative model context.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Validates that the context declaration is well formed and that authority/taint are declared. | Decide what actually reaches the model at call time. |
| Emits deterministic control artifacts and a hashed context pack. | Keep the assembly code honest - a valid contract next to a sloppy prompt builder proves nothing. |

**Do not overclaim.** A valid contract does not prove the model answer is true or that a runtime used the generated context correctly.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM01 Prompt Injection - the untrusted string is treated as instruction because nothing marked it as data.
- **EU AI Act** - Art. 10 (data governance) and Art. 15 (robustness): declaring which inputs are authoritative is a data-governance control.
- **NIST AI RMF** - MAP - establish the context and the trust status of every input source.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Add the hostile string to `governed_context` and re-run. The governed variant fails its assertion, which is the honest outcome: the contract never had the power to stop you.
- Delete `authority:` from the contract and run `nornyx check`. Notice what is and is not an error.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[Course handbook](../THEORY.md) | [Lab 01: From Assistant to Agent: Tools Create Side Effects ->](../lab_01_agent_tools/THEORY.md)
