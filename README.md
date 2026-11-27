# drug-label-structurizer（药品说明书结构化）v0.2.2

> 把药品说明书忠实整理为对齐 NMPA 章节的 12 模块结构化文档和可校验 JSON，输出 Markdown / HTML / 速查卡 / 患者版 / 对比表。所有产出须经药师复核。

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

**语言 / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## 标签

`药品说明书` `12模块骨架` `NMPA章节` `FDA SPL兼容` `JSON Schema` `字段级出处` `原文逐字校验` `要点版` `完整版` `患者版` `适老化` `速查卡` `多药对比` `药师复核` `合规免责` `离线可用` `Python标准库` `WorkBuddy技能`

---

## 目录 | Contents

- [背景](#背景)
- [功能](#功能)
- [目录结构](#目录结构)
- [安装](#安装)
- [快速开始](#快速开始)
- [脚本用法](#脚本用法)
- [合规与免责](#合规与免责)
- [更新日志](#更新日志)
- [许可证](#许可证)

---

## 背景

药品说明书内容多、专业性强、各家写法不一。药师、医学编辑、合规人员在审方、用药指导、知识库录入时，常常要人工通读、复制粘贴，效率低、颗粒度不一致、来源难追溯，通用 AI 工具还可能编造剂量或遗漏警示语。

本技能把这个过程规范化：统一 12 模块骨架和 JSON 字段，规定缺项、补充、监管差异的标注方法，用脚本做结构校验和原文比对，并强制进入人工复核。

---

## 功能

- **12 模块骨架**：与 NMPA 说明书章节逐一对应，含【警示语】【临床试验】【药物滥用和药物依赖】【核准日期/修改日期】，兼容中药【功能主治】与处方组成。
- **可校验的 JSON Schema（draft-07）**：12 模块全部必填；缺项填「未提及」/「不适用」；原文「尚不明确」原样保留；非原文内容必须带出处字段。
- **四类标注**：「未提及」/「不适用」/「联网补充」/「监管差异」，补充内容编号对应文末参考来源。
- **校验脚本**：结构校验 + 出处编号、标注一致性、原文逐字/数字核对、中药"尚不明确"提示等语义检查。
- **渲染脚本**：一键输出 Markdown、HTML（目录、A4 打印、大字版）、单药速查卡、多药对比表。
- **患者版模板**：带合规红线的适老化通俗版撰写模板。
- **虚构示例**：完整的原文 → JSON → 渲染结果示例，便于上手。

│   ├── multilingual_terms.json)。

---

## 目录结构

```
drug-label-structurizer/
├── SKILL.md                                  # 技能主文件
├── README.md                                 # 本文件（中文）
├── README_EN.md / README_JA.md               # 英/日
├── README_KO.md / README_FR.md / README_RU.md # 韩/法/俄
├── references/
│   ├── json_schema.md                        # 字段说明（人读）
│   ├── multilingual_terms.json                # 多语言术语映射表（内部值↔各语言说法）
│   └── structured_drug_label.schema.json     # JSON Schema（机器校验）
├── scripts/
│   ├── label_common.py                       # 公共函数
│   ├── validate_label.py                     # 校验 + QA 自检
│   ├── render.py                             # JSON → MD / HTML / 速查卡
│   └── compare.py                            # 多药对比表
├── assets/
│   ├── label_html_template.html              # HTML 母版
│   ├── patient_version_template.md           # 患者版模板
│   └── badges/                               # README local SVG badges
│   └── skill_icon_512.png                    # 技能图标
└── examples/                                 # 虚构示例
```

---

## 安装

把整个文件夹复制到 WorkBuddy 用户级技能目录：

- Windows：`C:\Users\<用户名>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux：`~/.workbuddy/skills/drug-label-structurizer/`

脚本需要 Python 3.8 及以上，只用标准库。如已安装 `jsonschema`（`pip install jsonschema`），校验会自动使用它。

---

## 快速开始

在 WorkBuddy 中附上说明书文件，说明要哪种输出即可，例如：

- "把这份说明书结构化，输出 Markdown 和 JSON"
- "把这份说明书整理成患者版（大字版）"
- "把 A、B 两份说明书做成对比表"

默认只使用你提供的说明书，不联网补充；需要联网补充时 AI 会先征求同意。校验通过后、出报告前，AI 会列出全部可出版本请你选择。

---

## 脚本用法

```bash
# 校验（建议同时提供原文纯文本，做逐字和数字核对）
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md

# 渲染
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # 加 --large 为大字版
python scripts/render.py label.json --format card

# 多药对比
python scripts/compare.py a.json b.json -o compare.md

# 试跑示例
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

`validate_label.py` 退出码：0 无错误，1 有错误需修正，2 参数问题。

---

## 合规与免责

- 本技能只做信息整理与呈现，**不构成诊疗建议**，不替代医师、药师或监管专业判断。
- AI 整理结果须经具备资质的医药专业人员复核后方可使用。
- 输出物不得用于药品广告或推广；处方药患者版只用于医疗机构或药房内用药指导；多药对比表只并列原文，不做优劣比较。
- 不上传、不记录患者个人信息。
- 示例文件中的药品、企业、批准文号均为虚构。

---

## 更新日志

### 0.2.3（2026-11-27）
- 新增多语言术语映射表：用户可用任意语言描述需求，AI 自动映射为内部中文术语；校验器支持多语言别名归一化。
- README 改为六语言完整版，功能描述本地化；徽章改为独立可点击的本地 SVG，避免外链 403 破图。

### 0.2.2（2026-11-25）
- 速查卡加入"原件更正记录"节；补齐版本号与更新日志。
- 新增患者版与大字版（正文 19pt、A4 打印 16pt）；剂量、禁忌、严重不良反应照录原文。
- 新增 512×512 技能图标，纯标准库生成、无字体依赖。

### 0.2.1（2026-11-25）
- 要点版成为默认交付形态；要点与表格逐段逐格对照原文校验。
- 警示语按原版黑框警告思路呈现；原样收录不良反应频次表、肾毒性/排异鉴别表等。
- 新增识别错误更正机制（`meta.corrections`），须用户确认后才可更正。
- 出报告前列出全部可出版本并询问用户。

### 0.2.0（2026-11-24）
- Schema 重写：12 模块必填、字段级出处、通用 `items` 结构；章节名与 NMPA 统一。
- 新增校验、渲染、对比脚本，患者版模板和虚构示例。
- HTML 母版：开源字体优先、A4 打印、大字版；合规修正。

### 0.1.0
- 初版。

---

## 许可证

MIT License.

> 说明：内部 JSON 使用固定的中文术语。你用其他语言描述需求时，AI 会自动转换成对应术语，无需手动填写中文。详见[多语言术语映射表](references/multilingual_terms.json)。
