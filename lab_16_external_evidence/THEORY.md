<!-- GENERATED FROM theory/course.yaml BY `python labs.py docs` - DO NOT EDIT BY HAND. -->

# Lab 16 - Import External SBOM and Secret-Scan Evidence

**Part III | Intermediate | proof: side effect / artifact**

> Nornyx normalises other people's evidence; it does not become their scanner.

**Question.** Do we need to replace specialist scanners to use Nornyx?

**Answer.** No. Specialist reports can be normalized into Nornyx evidence while remaining separate tools.

## Run it

```bash
python labs.py run 16
```

Interactive versions (theory and editable code cells together): `python labs.py gui 16` (Jupyter) or `python labs.py marimo 16` (reactive)

Source: [`lab_16_external_evidence/run_lab16.py`](run_lab16.py)

## Nornyx's role here

package evidence import supports Syft-like SBOM and Gitleaks-like secret-scan evidence.

## How it works

- Two realistic third-party reports are written: a Syft-style SBOM and a Gitleaks-style secret finding.
- `nornyx package evidence import syft|gitleaks` converts each into normalised evidence artifacts.
- The lab lists the produced files so you can see the shape the rest of the system consumes.
- The secret value in the fixture is `REDACTED-FIXTURE` - a reminder that evidence about secrets should not itself carry secrets.

## What to watch for

Two local reports are normalized into external-evidence artifacts.

## Assurance boundary

| Nornyx Core / SPI does | You do |
|---|---|
| Normalises specialist reports into a common evidence shape. | Keep running the specialist tools. Imported evidence inherits its producer's limits and honesty. |

**Do not overclaim.** Imported evidence inherits the limitations and truthfulness of its producer.

## Where this lands in the frameworks

- **OWASP LLM Top 10** - LLM03 Supply Chain - SBOM as evidence.
- **ISO/IEC 42001** - A.10 and A.6 - supplier evidence in the life cycle.
- **EU AI Act** - Art. 15 (cybersecurity) supported by scanner evidence.

_Standards references are teaching pointers that connect a lab to the clause it is closest in spirit to. They are cited at article and function level on purpose: a real compliance mapping is an assessment activity for your own system and context, not something a training lab can perform on your behalf._

## Break it yourself

- Import a genuine Syft SBOM from one of your projects. Does the normalised shape survive real-world messiness?
- Ask what happens if the scanner had a false negative. Which layer would catch it? (Nothing here does.)

## Knowledge check

1. Which line or Nornyx command is the actual governance decision/check in this lab?
2. Which line performs the business side effect or model/tool execution?
3. What evidence would still be needed before making a stronger production claim?

---

[<- Lab 15: Register and Hash-Lock Existing Artifacts](../lab_15_register_lock/THEORY.md) | [Course handbook](../THEORY.md) | [Lab 17: Declare Identities and Capabilities ->](../lab_17_identity_capability/THEORY.md)
