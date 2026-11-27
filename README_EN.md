# drug-label-structurizer (Structured Drug Labels) v0.2.2

> Faithfully structures drug inserts into a 12-module document aligned with NMPA chapters plus a validated JSON, with Markdown / HTML / quick-card / patient / comparison outputs. All outputs require pharmacist review.

[![STRUCTURE](assets/badges/badge_structure.svg)](README.md)
[![NMPA](assets/badges/badge_nmpa.svg)](README.md#功能)
[![SPL](assets/badges/badge_spl.svg)](references/json_schema.md)
[![JSON](assets/badges/badge_json.svg)](references/structured_drug_label.schema.json)
[![VALIDATION](assets/badges/badge_validation.svg)](scripts/validate_label.py)
[![QA](assets/badges/badge_qa.svg)](README.md#合规与免责)
[![OFFLINE](assets/badges/badge_offline.svg)](README.md)
[![OCR](assets/badges/badge_ocr.svg)](README.md)
[![MARKDOWN](assets/badges/badge_markdown.svg)](scripts/render.py)
[![HTML](assets/badges/badge_html.svg)](assets/label_html_template.html)
[![PATIENT](assets/badges/badge_patient.svg)](assets/patient_version_template.md)
[![CARD](assets/badges/badge_card.svg)](scripts/render.py)
[![COMPARE](assets/badges/badge_compare.svg)](scripts/compare.py)
[![COMPLIANCE](assets/badges/badge_compliance.svg)](README.md#合规与免责)
[![PYTHON](assets/badges/badge_python.svg)](scripts/)
[![LICENSE](assets/badges/badge_license.svg)](LICENSE)
[![MIT](assets/badges/badge_mit.svg)](LICENSE)

**Language / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## Tags

`Drug Label` `12-Module` `NMPA Chapters` `FDA SPL` `JSON Schema` `Field Provenance` `Verbatim Validation` `Key Points` `Full Text` `Patient Version` `Age-friendly` `Quick Card` `Multi-drug Compare` `Pharmacist Review` `Compliance` `Offline` `Python Stdlib` `WorkBuddy Skill`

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

- **12-module skeleton**: mapped one-to-one to NMPA chapters, including boxed warning, clinical trials, drug abuse and dependence, approval/revision dates; supports the TCM *functions and indications* section.
- **Validatable JSON Schema (draft-07)**: all 12 modules required; missing fields use *not mentioned* / *not applicable*; original *unclear* wording is kept verbatim; non-original content requires provenance.
- **Four annotation tags**: *not mentioned* / *not applicable* / *web supplement* / *regulatory difference*, linked to numbered references.
- **Validation script**: structure plus semantic QA — reference IDs, annotation consistency, verbatim/number checks against the source, TCM *unclear* prompts.
- **Renderers**: Markdown, HTML (TOC, A4 print, large print), single-drug quick card, multi-drug comparison table.
- **Patient-version template**: age-friendly plain-language template with compliance guardrails.
- **Fictional example**: complete source → JSON → rendered output walkthrough.

│   ├── multilingual_terms.json).

---

## Directory Structure

```
drug-label-structurizer/
├── SKILL.md                                  # main skill file
├── README*.md                                # six language READMEs
├── references/
│   ├── json_schema.md                        # field guide (human)
│   ├── multilingual_terms.json                # multilingual term map (internal ↔ localized)
│   └── structured_drug_label.schema.json     # JSON Schema (machine)
├── scripts/
│   ├── label_common.py                       # shared helpers
│   ├── validate_label.py                     # validation + QA
│   ├── render.py                             # JSON → MD / HTML / card
│   └── compare.py                            # multi-drug comparison
├── assets/
│   ├── label_html_template.html              # HTML master
│   ├── patient_version_template.md           # patient template
│   └── badges/                               # README local SVG badges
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

### 0.2.3 (2026-11-27)
- Added a multilingual term map: describe needs in any language and the AI maps them to internal Chinese literals; the validator normalizes localized aliases.
- Six complete localized READMEs; individual clickable local SVG badges replace external shields.io links (403).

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

> Note: the JSON uses fixed Chinese literals internally. Describe your needs in any language and the AI maps them automatically — no need to type Chinese. See the [multilingual term map](references/multilingual_terms.json).
