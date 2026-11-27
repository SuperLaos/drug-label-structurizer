# drug-label-structurizer（薬品説明書の構造化）v0.2.2

> 薬品説明書を NMPA 章に対応する12モジュール構造文書と検証可能な JSON に整理し、Markdown / HTML / 早見表 / 患者版 / 比較表を出力します。すべて薬剤師のレビューが必要です。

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

**言語 / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## タグ

`薬品説明書` `12モジュール` `NMPA章` `FDA SPL` `JSON Schema` `項目単位出所` `原文照合` `要点版` `完全版` `患者版` `高齢者向け` `早見表` `複数薬比較` `薬剤師レビュー` `コンプライアンス` `オフライン` `Python標準ライブラリ` `WorkBuddyスキル`

---

## 目次

- [背景](#背景)
- [機能](#機能)
- [ディレクトリ構成](#ディレクトリ構成)
- [インストール](#インストール)
- [クイックスタート](#クイックスタート)
- [スクリプト使い方](#スクリプト使い方)
- [コンプライアンスと免責](#コンプライアンスと免責)
- [更新履歴](#更新履歴)
- [ライセンス](#ライセンス)

---

## 背景

薬品説明書は情報量が多く専門的で、記載形式もまちまちです。薬剤師や医学編集者が手作業で抜き出すには時間がかかり、粒度もばらつき、出所の追跡も困難です。汎用 AI が用量を捏造したり警告を見落としたりするおそれもあります。

本スキルはこの作業を標準化します。12 モジュールの骨格と JSON 項目を統一し、欠損・補足・規制差分の注記ルールを定め、スクリプトで構造チェックと原文照合を行い、必ず人手レビューに進みます。

---

## 機能

- **12 モジュール骨格**：NMPA 章に 1 対 1 で対応し、警告・臨床試験・薬物乱用と依存・承認/改訂日を含む。漢方薬の「効能・主治」にも対応。
- **検証可能な JSON Schema（draft-07）**：12 モジュールすべて必須。欠損は「記載なし」/「該当なし」、原文の「詳細不明」はそのまま保持し、原文以外には出所項目が必須。
- **4 種類の注記**：「記載なし」/「該当なし」/「ネットワーク補足」/「規制差違」。補足内容は文末の参考來源に番号で対応。

- **検証スクリプト**：構造チェックに加え、出所番号・注記整合性・原文との逐字/数値照合・漢方薬の「詳細不明」提示。
- **レンダリング**：Markdown、HTML（目次・A4 印刷・大字版）、単薬早見表、複数薬比較表をワンコマンドで出力。
- **患者版テンプレート**：コンプライアンス基準付きの高齢者向け平易版。
- **架空サンプル**：原文 → JSON → 出力結果の完全な例を収録。

│   ├── multilingual_terms.json)を参照。

---

## ディレクトリ構成

```
drug-label-structurizer/
├── SKILL.md                    # スキル本体
├── README*.md                  # 6 言語版 README
├── references/
│   ├── json_schema.md          # 項目説明（人間向け）
│   ├── multilingual_terms.json  # 多言語用語対応表
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # 検証 + QA
│   ├── render.py               # JSON → MD / HTML / 早見表
│   └── compare.py              # 複数薬比較
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
│   └── badges/                               # README local SVG badges
│   └── skill_icon_512.png
└── examples/                   # 架空サンプル
```

---

## インストール

フォルダ全体を WorkBuddy ユーザーレベルのスキルディレクトリにコピーします：

- Windows：`C:\Users\<ユーザー名>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux：`~/.workbuddy/skills/drug-label-structurizer/`

スクリプトは Python 3.8 以上・標準ライブラリのみ。`jsonschema` が installs されていれば自動で使用します。

---

## クイックスタート

WorkBuddy で説明書を添付し、欲しい出力を伝えます。例：

- 「この説明書を構造化して Markdown と JSON を出して」
- 「患者版（大字）にして」
- 「A と B の説明書を比較表にして」

既定では提供された説明書のみを使用し、ネット検索は行いません。必要な場合は事前に確認があります。検証後、レポート出力前に AI が出力可能なバージョン一覧を提示し選択を求めます。

---

## スクリプト使い方

```bash
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # --large で大字版
python scripts/render.py label.json --format card
python scripts/compare.py a.json b.json -o compare.md
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

`validate_label.py` 終了コード：0 エラーなし、1 要修正、2 引数エラー。

---

## コンプライアンスと免責

- 情報の整理・提示のみを行い、**診療上の助言ではありません**。医師・薬剤師の判断を代替しません。
- AI の出力は資格を持つ医薬専門家のレビュー後のみ使用できます。
- 出力物を医薬品の広告・宣伝に使用してはなりません。処方薬の患者版は医療機関内のみ、比較表は原文の併記のみで優劣判断を行いません。
- 患者個人情報はアップロード・記録しません。
- サンプルの薬名・企業・承認番号はすべて架空です。

---

## 更新履歴

### 0.2.3（2026-11-27）
- 多言語用語対応表を追加：どの言語で依頼しても AI が内部の中国語値へ自動変換し、検証器も別名を正規化します。
- README を 6 言語完全版にし、機能説明を現地語化。外部リンクの 403 を避けるためバッジを個別のローカル SVG に変更。

### 0.2.2（2026-11-25）
- 早見表に「原本修正記録」節を追加。バージョン番号と更新履歴を整備。
- 患者版と大字版（本文 19pt・印刷 16pt）を追加。用量・禁忌・重篤な副作用は原文どおり。
- 512×512 スキルアイコンを追加（標準ライブラリのみ・フォント依存なし）。

### 0.2.1（2026-11-25）
- 要点版を既定の出力に。要点と表を原文と逐段・逐セルで照合。
- 警告を元の枠組みどおりに表示。副作用頻度表・腎毒性/拒絶鑑別表を原文どおり収録。
- 誤認識修正機能（`meta.corrections`）を追加。修正はユーザー確認後のみ。
- レポート前に出力可能な全バージョンを提示して選択を求める。

### 0.2.0（2026-11-24）
- Schema を書き直し：12 モジュール必須、項目単位の出所、汎用 `items`。章名を NMPA に統一。
- 検証・レンダリング・比較スクリプト、患者版テンプレート、架空サンプルを追加。
- HTML 母版：オープンソースフォント優先、A4 印刷、大字版、コンプライアンス修正。

### 0.1.0
- 初版。

---

## ライセンス

MIT License.

> 注：JSON 内部では固定の中国語値を使用します。どの言語で依頼しても AI が内部値へ自動変換するため、中国語を入力する必要はありません。[多言語用語対応表](references/multilingual_terms.json)を参照。
