# drug-label-structurizer（薬品説明書の構造化）v0.2.2

> 薬品説明書を NMPA 章に対応する12モジュール構造文書と検証可能な JSON に整理し、Markdown / HTML / 早見表 / 患者版 / 比較表を出力します。すべて薬剤師のレビューが必要です。

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**言語 / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## タグ

![薬品説明書](https://img.shields.io/badge/%E8%96%AC%E5%93%81%E8%AA%AC%E6%98%8E%E6%9B%B8-lightgrey?style=flat-square) ![12モジュール](https://img.shields.io/badge/12%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB-lightgrey?style=flat-square) ![NMPA章](https://img.shields.io/badge/NMPA%E7%AB%A0-lightgrey?style=flat-square) ![FDA SPL](https://img.shields.io/badge/FDA%20SPL-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![項目単位出所](https://img.shields.io/badge/%E9%A0%85%E7%9B%AE%E5%8D%98%E4%BD%8D%E5%87%BA%E6%89%80-lightgrey?style=flat-square) ![原文照合](https://img.shields.io/badge/%E5%8E%9F%E6%96%87%E7%85%A7%E5%90%88-lightgrey?style=flat-square) ![要点版](https://img.shields.io/badge/%E8%A6%81%E7%82%B9%E7%89%88-lightgrey?style=flat-square) ![完全版](https://img.shields.io/badge/%E5%AE%8C%E5%85%A8%E7%89%88-lightgrey?style=flat-square) ![患者版](https://img.shields.io/badge/%E6%82%A3%E8%80%85%E7%89%88-lightgrey?style=flat-square) ![高齢者向け](https://img.shields.io/badge/%E9%AB%98%E9%BD%A2%E8%80%85%E5%90%91%E3%81%91-lightgrey?style=flat-square) ![早見表](https://img.shields.io/badge/%E6%97%A9%E8%A6%8B%E8%A1%A8-lightgrey?style=flat-square) ![複数薬比較](https://img.shields.io/badge/%E8%A4%87%E6%95%B0%E8%96%AC%E6%AF%94%E8%BC%83-lightgrey?style=flat-square) ![薬剤師レビュー](https://img.shields.io/badge/%E8%96%AC%E5%89%A4%E5%B8%AB%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC-lightgrey?style=flat-square) ![コンプライアンス](https://img.shields.io/badge/%E3%82%B3%E3%83%B3%E3%83%97%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%82%B9-lightgrey?style=flat-square) ![オフライン](https://img.shields.io/badge/%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3-lightgrey?style=flat-square) ![Python標準ライブラリ](https://img.shields.io/badge/Python%E6%A8%99%E6%BA%96%E3%83%A9%E3%82%A4%E3%83%96%E3%83%A9%E3%83%AA-lightgrey?style=flat-square) ![WorkBuddyスキル](https://img.shields.io/badge/WorkBuddy%E3%82%B9%E3%82%AD%E3%83%AB-lightgrey?style=flat-square)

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

- **12 モジュール骨格**：NMPA 章に 1 対 1 で対応し、警告・臨床試験・薬物乱用と依存・承認/改訂日を含む。漢方薬の【功能主治】にも対応。
- **検証可能な JSON Schema（draft-07）**：12 モジュールすべて必須。欠損は「未提及」/「不适用」、原文の「尚不明确」はそのまま保持し、原文以外には出所項目が必須。
- **4 種類の注記**：`未提及` / `不适用` / `【联网补充】` / `【监管差异】`。補足内容は文末の参考來源に番号で対応。
- **検証スクリプト**：構造チェックに加え、出所番号・注記整合性・原文との逐字/数値照合・漢方薬の「尚不明确」提示。
- **レンダリング**：Markdown、HTML（目次・A4 印刷・大字版）、単薬早見表、複数薬比較表をワンコマンドで出力。
- **患者版テンプレート**：コンプライアンス基準付きの高齢者向け平易版。
- **架空サンプル**：原文 → JSON → 出力結果の完全な例を収録。

---

## ディレクトリ構成

```
drug-label-structurizer/
├── SKILL.md                    # スキル本体
├── README*.md                  # 6 言語版 README
├── references/
│   ├── json_schema.md          # 項目説明（人間向け）
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # 検証 + QA
│   ├── render.py               # JSON → MD / HTML / 早見表
│   └── compare.py              # 複数薬比較
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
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
