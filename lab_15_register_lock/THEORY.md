<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 15 - Register and Hash-Lock Existing Artifacts

**Part III | Intermediate | proof: side effect / artifact**

> Reviewing a filename is not reviewing a file.

**Question.** How do we bring already-existing artifacts under governance?

**Answer.** Register them as inert artifacts, bind their identity by hash, and validate the registered package.

## Run it

```bash
python labs.py run 15
```

Interactive versions (theory and editable code cells together): `python labs.py gui 15` (Jupyter) or `python labs.py marimo 15` (reactive)

Source: [`lab_15_register_lock/run_lab15.py`](run_lab15.py)

## Nornyx's role here

package register + validate creates portable governed metadata and source-drift checks when the source remains available.

## How it works

- An existing artifact is registered with `nornyx package register`, which records hash-addressed identity rather than copying trust.
- `nornyx package validate` passes immediately after registration.
- The lab then edits the source artifact and re-validates. The exit code changes: source drift is detectable.
- The registration is portable metadata; the source remains where it was.

## What to watch for

The package validates after registration; a later source edit becomes detectable.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Makes artifact identity hash-addressable and detects source drift while the source is reachable. | Store and serve the artifacts. Registration installs nothing and executes nothing. |

**Do not overclaim.** Registration does not install or execute the artifacts.

## Where this lands in the frameworks

- **EU AI Act** - Art. 12 (record-keeping) - artifacts identified over time.
- **ISO/IEC 42001** - A.6 - configuration and change control.
- **NIST AI RMF** - MANAGE - detect unauthorised change.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Restore the original bytes exactly and re-validate. Does it pass again? What does that tell you about hash-based identity?
- Delete the source file and validate. Distinguish 'changed' from 'missing' in the output.

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 14: Radar: Discover Governable Units](../lab_14_radar/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 16: Import External SBOM and Secret-Scan Evidence ->](../lab_16_external_evidence/THEORY.md)
