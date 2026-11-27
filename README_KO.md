# drug-label-structurizer (의약품 설명서 구조화) v0.2.2

> 의약품 설명서를 NMPA 장에 맞춘 12모듈 문서와 검증 가능한 JSON으로 정리하며 Markdown / HTML / 요약 카드 / 환자용 / 비교표를 출력합니다. 모든 결과는 약사 검토가 필요합니다.

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**언어 / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## 태그

![의약품 설명서](https://img.shields.io/badge/%EC%9D%98%EC%95%BD%ED%92%88%20%EC%84%A4%EB%AA%85%EC%84%9C-lightgrey?style=flat-square) ![12모듈](https://img.shields.io/badge/12%EB%AA%A8%EB%93%88-lightgrey?style=flat-square) ![NMPA 장](https://img.shields.io/badge/NMPA%20%EC%9E%A5-lightgrey?style=flat-square) ![FDA SPL](https://img.shields.io/badge/FDA%20SPL-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![필드 출처](https://img.shields.io/badge/%ED%95%84%EB%93%9C%20%EC%B6%9C%EC%B2%98-lightgrey?style=flat-square) ![원문 대조](https://img.shields.io/badge/%EC%9B%90%EB%AC%B8%20%EB%8C%80%EC%A1%B0-lightgrey?style=flat-square) ![요점판](https://img.shields.io/badge/%EC%9A%94%EC%A0%90%ED%8C%90-lightgrey?style=flat-square) ![전문판](https://img.shields.io/badge/%EC%A0%84%EB%AC%B8%ED%8C%90-lightgrey?style=flat-square) ![환자용](https://img.shields.io/badge/%ED%99%98%EC%9E%90%EC%9A%A9-lightgrey?style=flat-square) ![고령자 친화](https://img.shields.io/badge/%EA%B3%A0%EB%A0%B9%EC%9E%90%20%EC%B9%9C%ED%99%94-lightgrey?style=flat-square) ![요약 카드](https://img.shields.io/badge/%EC%9A%94%EC%95%BD%20%EC%B9%B4%EB%93%9C-lightgrey?style=flat-square) ![다약 비교](https://img.shields.io/badge/%EB%8B%A4%EC%95%BD%20%EB%B9%84%EA%B5%90-lightgrey?style=flat-square) ![약사 검토](https://img.shields.io/badge/%EC%95%BD%EC%82%AC%20%EA%B2%80%ED%86%A0-lightgrey?style=flat-square) ![컴플라이언스](https://img.shields.io/badge/%EC%BB%B4%ED%94%8C%EB%9D%BC%EC%9D%B4%EC%96%B8%EC%8A%A4-lightgrey?style=flat-square) ![오프라인](https://img.shields.io/badge/%EC%98%A4%ED%94%84%EB%9D%BC%EC%9D%B8-lightgrey?style=flat-square) ![Python 표준 라이브러리](https://img.shields.io/badge/Python%20%ED%91%9C%EC%A4%80%20%EB%9D%BC%EC%9D%B4%EB%B8%8C%EB%9F%AC%EB%A6%AC-lightgrey?style=flat-square) ![WorkBuddy 스킬](https://img.shields.io/badge/WorkBuddy%20%EC%8A%A4%ED%82%AC-lightgrey?style=flat-square)

---

## 목차

- [배경](#배경)
- [기능](#기능)
- [디렉터리 구조](#디렉터리-구조)
- [설치](#설치)
- [빠른 시작](#빠른-시작)
- [스크립트 사용법](#스크립트-사용법)
- [컴플라이언스와 면책](#컴플라이언스와-면책)
- [변경 이력](#변경-이력)
- [라이선스](#라이선스)

---

## 배경

의약품 설명서는 정보가 많고 전문적이며 서술 방식도 제각각입니다. 약사나 의학 편집자가 수동으로 추출하면 시간이 걸리고, 항목 단위가 일정하지 않으며 출처 추적도 어렵습니다. 범용 AI가 용량을 지어내거나 경고를 누락할 위험도 있습니다.

이 스킬은 절차를 표준화합니다. 12모듈 골격과 JSON 항목을 통일하고, 누락·보충·규제 차이 표기 규칙을 정하며, 스크립트로 구조 검증과 원문 대조를 수행한 뒤 반드시 사람의 검토로 넘어갑니다.

---

## 기능

- **12모듈 골격**: NMPA 장과 1:1 대응하며 경고, 임상시험, 약물 남용·의존, 승인/수정일을 포함. 한약의 【功能主治】도 지원.
- **검증 가능한 JSON Schema (draft-07)**: 12모듈 필수. 누락은 `未提及`/`不适用`, 원문의 「尚不明确」는 그대로 유지, 원문 외 내용은 출처 항목 필수.
- **4가지 표기**: `未提及` / `不适用` / `【联网补充】` / `【监管差异】`. 보충 내용은 문말 참고 출처와 번호로 연결.
- **검증 스크립트**: 구조 검증 외에 출처 번호, 표기 일관성, 원문 글자·숫자 대조, 한약 「尚不明确」 알림.
- **렌더링**: Markdown, HTML(목차·A4 인쇄·큰 글씨), 단일 의약품 요약 카드, 다약 비교표를 한 번에 출력.
- **환자용 템플릿**: 컴플라이언스 기준을 갖춘 고령자 친화적 쉬운 버전.
- **가상 예제**: 원문 → JSON → 출력 결과의 완전한 흐름 수록.

---

## 디렉터리 구조

```
drug-label-structurizer/
├── SKILL.md                    # 스킬 본문
├── README*.md                  # 6개 언어 README
├── references/
│   ├── json_schema.md          # 항목 설명(사람용)
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # 검증 + QA
│   ├── render.py               # JSON → MD / HTML / 카드
│   └── compare.py              # 다약 비교
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
│   └── skill_icon_512.png
└── examples/                   # 가상 예제
```

---

## 설치

폴더 전체를 WorkBuddy 사용자 수준 스킬 디렉터리에 복사합니다:

- Windows: `C:\Users\<사용자명>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux: `~/.workbuddy/skills/drug-label-structurizer/`

스크립트는 Python 3.8 이상, 표준 라이브러리만 사용합니다. `jsonschema`가 설치되어 있으면 자동으로 사용합니다.

---

## 빠른 시작

WorkBuddy에서 설명서를 첨부하고 원하는 출력을 알려주세요. 예:

- "이 설명서를 구조화해서 Markdown과 JSON을 줘"
- "환자용(큰 글씨)으로 정리해 줘"
- "A와 B 설명서를 비교표로 만들어 줘"

기본적으로 제공된 설명서만 사용하며 웹 보충은 하지 않습니다. 필요하면 사전에 확인합니다. 검증 후 보고 전에 AI가 출력 가능한 모든 버전을 나열해 선택을 요청합니다.

---

## 스크립트 사용법

```bash
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # --large 는 큰 글씨판
python scripts/render.py label.json --format card
python scripts/compare.py a.json b.json -o compare.md
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

`validate_label.py` 종료 코드: 0 오류 없음, 1 수정 필요, 2 인자 오류.

---

## 컴플라이언스와 면책

- 정보 정리와 표시만 수행하며 **진료 조언이 아닙니다**. 의사·약사의 판단을 대체하지 않습니다.
- AI 결과는 자격을 갖춘 의약 전문가의 검토 후에만 사용할 수 있습니다.
- 출력물을 의약품 광고·홍보에 사용할 수 없습니다. 처방약 환자용은 의료기관 내에서만, 비교표는 원문 병기만 하며 우열을 판단하지 않습니다.
- 환자 개인정보를 업로드하거나 기록하지 않습니다.
- 예제의 약명·기업·승인번호는 모두 가상입니다.

---

## 변경 이력

### 0.2.2 (2026-11-25)
- 요약 카드에 「원본 수정 기록」절 추가. 버전 번호와 변경 이력 정비.
- 환자용과 큰 글씨판 추가(본문 19pt·인쇄 16pt). 용량·금기·중대한 이상반응은 원문 그대로.
- 512×512 스킬 아이콘 추가(표준 라이브러리만 사용, 글꼴 의존 없음).

### 0.2.1 (2026-11-25)
- 요점판을 기본 출력으로 변경. 요점과 표를 원문과 단락·셀 단위로 대조.
- 경고를 원래 박스 경고 형태로 표시. 이상반응 빈도표와 신독성/거부반응 감별표를 원문 그대로 수록.
- 오인식 수정 기능(`meta.corrections`) 추가. 수정은 사용자 확인 후에만 가능.
- 보고 전 출력 가능한 모든 버전을 나열해 선택을 요청.

### 0.2.0 (2026-11-24)
- Schema 재작성: 12모듈 필수, 항목별 출처, 범용 `items`. 장 이름을 NMPA로 통일.
- 검증·렌더링·비교 스크립트, 환자용 템플릿, 가상 예제 추가.
- HTML 모판: 오픈소스 글꼴 우선, A4 인쇄, 큰 글씨판, 컴플라이언스 수정.

### 0.1.0
- 초판.

---

## 라이선스

MIT License.
