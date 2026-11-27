# drug-label-structurizer (Structured Drug Labels) v0.2.2

> Faithfully structures drug inserts into a 12-module document aligned with NMPA chapters plus a validated JSON, with Markdown / HTML / quick-card / patient / comparison outputs. All outputs require pharmacist review.

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**Language / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## Tags

![Drug Label](https://img.shields.io/badge/Drug%20Label-lightgrey?style=flat-square) ![12-Module](https://img.shields.io/badge/12-Module-lightgrey?style=flat-square) ![NMPA Chapters](https://img.shields.io/badge/NMPA%20Chapters-lightgrey?style=flat-square) ![FDA SPL](https://img.shields.io/badge/FDA%20SPL-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![Field Provenance](https://img.shields.io/badge/Field%20Provenance-lightgrey?style=flat-square) ![Verbatim Validation](https://img.shields.io/badge/Verbatim%20Validation-lightgrey?style=flat-square) ![Key Points](https://img.shields.io/badge/Key%20Points-lightgrey?style=flat-square) ![Full Text](https://img.shields.io/badge/Full%20Text-lightgrey?style=flat-square) ![Patient Version](https://img.shields.io/badge/Patient%20Version-lightgrey?style=flat-square) ![Age-friendly](https://img.shields.io/badge/Age-friendly-lightgrey?style=flat-square) ![Quick Card](https://img.shields.io/badge/Quick%20Card-lightgrey?style=flat-square) ![Multi-drug Compare](https://img.shields.io/badge/Multi-drug%20Compare-lightgrey?style=flat-square) ![Pharmacist Review](https://img.shields.io/badge/Pharmacist%20Review-lightgrey?style=flat-square) ![Compliance](https://img.shields.io/badge/Compliance-lightgrey?style=flat-square) ![Offline](https://img.shields.io/badge/Offline-lightgrey?style=flat-square) ![Python Stdlib](https://img.shields.io/badge/Python%20Stdlib-lightgrey?style=flat-square) ![WorkBuddy Skill](https://img.shields.io/badge/WorkBuddy%20Skill-lightgrey?style=flat-square)

---

## Contents

- [Background](#background)
- [Features](#features)
- [Directory Structure](#directory-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Scripts](#scripts)
- [Compliance & Disclaimer](#compliance--disclaimer)
- [Changelog](#changelog)
- [License](#license)

---

## Background

Drug package inserts are long, technical and inconsistently written. Manual extraction is slow, inconsistent in granularity and hard to trace; general-purpose AI may invent dosages or omit warnings.

This skill standardizes the process: a unified 12-module skeleton and JSON fields, explicit rules for missing/supplemented/divergent content, script-based structural and verbatim validation, and a mandatory human review step.

---

## Features

- **12-module skeleton**: mapped one-to-one to NMPA chapters, including boxed warning, clinical trials, drug abuse and dependence, approval/revision dates; supports TCM sections.
- **Validatable JSON Schema (draft-07)**: all 12 modules required; missing fields use `Not Mentioned` / `Not Applicable`; original "unclear" kept verbatim; non-original content requires provenance.
- **Four annotation tags**: `Not Mentioned` / `Not Applicable` / `Web Supplement` / `Regulatory Difference`, linked to numbered references.
- **Validation script**: structure plus semantic QA — reference IDs, annotation consistency, verbatim/number checks against the source, TCM "unclear" prompts.
- **Renderers**: Markdown, HTML (TOC, A4 print, large print), single-drug quick card, multi-drug comparison table.
- **Patient-version template**: age-friendly plain-language template with compliance guardrails.
- **Fictional example**: complete source → JSON → rendered output walkthrough.

---

## Directory Structure

```
drug-label-structurizer/
├── SKILL.md                                  # main skill file
├── README*.md                                # six language READMEs
├── references/
│   ├── json_schema.md                        # field guide (human)
│   └── structured_drug_label.schema.json     # JSON Schema (machine)
├── scripts/
│   ├── label_common.py                       # shared helpers
│   ├── validate_label.py                     # validation + QA
│   ├── render.py                             # JSON → MD / HTML / card
│   └── compare.py                            # multi-drug comparison
├── assets/
│   ├── label_html_template.html              # HTML master
│   ├── patient_version_template.md           # patient template
│   └── skill_icon_512.png                    # skill icon
└── examples/                                 # fictional example
```

---

## Installation

Copy the folder into the WorkBuddy user-level skills directory:

- Windows: `C:\Users\<username>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux: `~/.workbuddy/skills/drug-label-structurizer/`

Scripts need Python 3.8+ (standard library only); `jsonschema` is used automatically if installed.

---

## Quick Start

Attach an insert in WorkBuddy and state the output you need, for example:

- "Structure this insert and output Markdown and JSON"
- "Make a patient version (large print) of this insert"
- "Compare inserts A and B in a table"

By default only the supplied insert is used; the AI asks before any web supplementation. After validation and before reporting, the AI lists all available output versions for you to choose.

---

## Scripts

```bash
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # add --large for large print
python scripts/render.py label.json --format card
python scripts/compare.py a.json b.json -o compare.md
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

Exit codes for `validate_label.py`: 0 no errors, 1 errors to fix, 2 argument problem.

---

## Compliance & Disclaimer

- This skill only organizes information; it is **not medical advice** and does not replace professional judgment.
- AI output must be reviewed by qualified pharmaceutical professionals before use.
- Outputs must not be used for drug promotion; prescription patient versions are for in-institution guidance only; comparison tables only list source text without ranking.
- No patient personal information is uploaded or recorded.
- All drug names, companies and approval numbers in examples are fictional.

---

## Changelog

### 0.2.2 (2026-11-25)
- Quick card gains the "Source Correction Record" section; version and changelog completed.
- Added patient version and large-print version (19pt body, 16pt print); dosage, contraindications and serious adverse reactions copied verbatim.
- Added a 512×512 skill icon generated with the standard library only, no font dependency.

### 0.2.1 (2026-11-25)
- Key-points version becomes the default; points and tables validated segment-by-segment against the source.
- Warning presented like the original boxed warning; adverse reaction frequency tables and nephrotoxicity/rejection differential tables included verbatim.
- Added correction mechanism (`meta.corrections`); corrections require user confirmation.
- All output versions are listed for user selection before reporting.

### 0.2.0 (2026-11-24)
- Schema rewritten: 12 required modules, field-level provenance, generic `items`; chapter names aligned with NMPA.
- Added validation/rendering/comparison scripts, patient template and fictional example.
- HTML master: open-source fonts first, A4 print, large print; compliance fixes.

### 0.1.0
- Initial release.

---

## License

MIT License.
