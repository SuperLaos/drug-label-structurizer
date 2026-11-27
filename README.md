# drug-label-structurizer（药品说明书结构化）v0.2.2

> 把药品说明书（docx / pdf / 图片 / 文本）忠实整理为对齐 NMPA 章节的 12 模块结构化文档和可校验的 JSON，并按需输出 Markdown、HTML、单药速查卡、患者版、多药对比表。所有产出须经药师/医师人工复核。
>
> Faithfully structures drug package inserts into a 12-module document aligned with NMPA chapters plus a validated JSON, with multiple output formats. All outputs require pharmacist/physician review.

---

## 目录 | Contents

- [背景 | Background](#背景--background)
- [功能 | Features](#功能--features)
- [目录结构 | Directory Structure](#目录结构--directory-structure)
- [安装 | Installation](#安装--installation)
- [快速开始 | Quick Start](#快速开始--quick-start)
- [脚本用法 | Scripts](#脚本用法--scripts)
- [合规与免责 | Compliance & Disclaimer](#合规与免责--compliance--disclaimer)
- [更新日志 | Changelog](#更新日志--changelog)
- [许可证 | License](#许可证--license)

---

## 背景 | Background

药品说明书内容多、专业性强、各家写法不一。药师、医学编辑、合规人员在审方、用药指导、知识库录入时，常常要人工通读、复制粘贴，存在几个问题：

1. 效率低，难以批量处理；
2. 不同人提取的字段和颗粒度不一致，无法横向对比或入库；
3. 原文内容和补充内容容易混在一起，来源难以追溯；
4. 通用 AI 工具可能编造剂量、禁忌，或遗漏警示语，缺少校验与复核机制。

本技能把这个过程规范化：统一 12 模块骨架和 JSON 字段，规定缺项、补充、监管差异的标注方法，用脚本做结构校验和原文比对，并强制进入人工复核。

Drug inserts are long, technical, and inconsistently written. This skill standardizes extraction with a fixed 12-module skeleton and JSON fields, explicit annotation rules, script-based validation against the source text, and a mandatory human review step.

---

## 功能 | Features

- **12 模块骨架**：与 NMPA 说明书章节逐一对应，含【警示语】【临床试验】【药物滥用和药物依赖】【核准日期/修改日期】，兼容中药【功能主治】与处方组成。
  12-module skeleton mapped to NMPA chapters, including TCM sections.
- **可校验的 JSON Schema（draft-07）**：12 模块全部必填；缺项必须填 `未提及` / `不适用`；原文“尚不明确”原样保留；非原文内容必须带出处字段。
  Validatable JSON Schema with field-level provenance.
- **四类标注**：`未提及` / `不适用` / `【联网补充】` / `【监管差异】`，补充内容编号对应文末参考来源。
  Four annotation tags tied to numbered references.
- **校验脚本**：结构校验，加上出处编号、标注一致性、原文逐字/数字核对、中药“尚不明确”提示等语义检查。
  Validation script with structural and semantic QA.
- **渲染脚本**：一键输出 Markdown、HTML（目录、A4 打印样式、大字版）、单药速查卡、多药对比表。
  Renderers for Markdown, HTML (TOC, print, large-print), quick card and comparison table.
- **患者版模板**：带合规红线的适老化通俗版撰写模板。
  Patient-version template with compliance guardrails.
- **虚构示例**：完整的原文 → JSON → 渲染结果示例，便于上手。
  A fictional end-to-end example.

---

## 目录结构 | Directory Structure

```
drug-label-structurizer/
├── SKILL.md                                  # 技能主文件：原则、工作流、骨架、标注、输出、QA 清单
├── README.md                                 # 本文件
├── references/
│   ├── json_schema.md                        # 字段说明与填写规则（人读）
│   └── structured_drug_label.schema.json     # JSON Schema（机器校验）
├── scripts/
│   ├── label_common.py                       # 公共函数
│   ├── validate_label.py                     # 校验 + QA 自检
│   ├── render.py                             # JSON → MD / HTML / 速查卡
│   └── compare.py                            # 多药对比表
├── assets/
│   ├── label_html_template.html              # HTML 母版
│   ├── patient_version_template.md           # 患者版模板
│   └── skill_icon_512.png                    # 技能图标（512×512，扁平插画风）
└── examples/                                 # 虚构示例
    ├── demo_source.txt
    ├── demo_label.json
    ├── demo_label.md
    ├── demo_label.html
    └── demo_card.md
```

---

## 安装 | Installation

把整个文件夹复制到 WorkBuddy 用户级技能目录：

Copy the folder into the WorkBuddy user-level skills directory:

- Windows：`C:\Users\<用户名>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux：`~/.workbuddy/skills/drug-label-structurizer/`

脚本需要 Python 3.8 及以上版本，只用标准库。如已安装 `jsonschema`（`pip install jsonschema`），校验会自动使用它。

Scripts need Python 3.8+ (standard library only); `jsonschema` is used automatically if installed.

---

## 快速开始 | Quick Start

在 WorkBuddy 中附上说明书文件，说明要哪种输出即可，例如：

- “把这份说明书结构化，输出 Markdown 和 JSON”
- “把这份说明书整理成患者版（大字版）”
- “把 A、B 两份说明书做成对比表”

默认只使用你提供的说明书，不联网补充；需要联网补充时，AI 会先征求你的同意。校验通过后、出报告前，AI 会列出全部可出版本（要点版 MD/HTML、大字版、完整版、速查卡、JSON、患者版、对比表）请你选择。

Attach the insert and state the output you need. By default no web supplementation is used; the AI asks before searching.

---

## 脚本用法 | Scripts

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

`validate_label.py` 退出码：0 表示没有错误，1 表示有错误需修正，2 表示参数问题。

---

## 合规与免责 | Compliance & Disclaimer

- 本技能只做信息整理与呈现，**不构成任何诊疗建议**，不替代医师、药师或监管专业判断。
- AI 整理结果须经具备资质的医药专业人员复核后方可使用。
- 输出物不得用于药品广告或推广宣传；处方药患者版只用于医疗机构或药房内的用药指导；多药对比表只并列原文，不做优劣比较。
- 不上传、不记录患者个人信息。
- 示例文件中的药品、企业、批准文号均为虚构。

This skill organizes information only and is not medical advice. Outputs must be reviewed by qualified professionals and must not be used for drug promotion. Example data is fictional.

---

## 更新日志 | Changelog

### 0.2.2（2026-11-25）

- 单药速查卡加入「原件更正记录」节，与要点版/完整版/HTML 保持一致。
- 补齐版本号与更新日志：SKILL.md frontmatter `version`、README 标题与 changelog 同步至 0.2.2。
- 新增患者版与其大字版（正文 19pt、A4 打印 16pt）；剂量、禁忌、严重不良反应照录原文。
- 新增 512×512 技能图标（扁平插画风：文档 + 红青双色胶囊 + 结构化清单 + 校准勾），纯标准库生成、无字体依赖。

### 0.2.1（2026-11-25）

- 要点版成为默认交付形态：各模块新增 `key_points`，`render.py` 默认输出要点版、`--full` 输出原文完整版；校验器逐段核对要点和表格内容均出自原文（允许「……」省略与「；」连接）。
- 警示语按原版黑框警告思路呈现：页首提示框 + 模块一基本信息表末行，均为原文摘录；全文保留在完整版。
- 新增 `tables` 字段，原样收录不良反应频次表、肾毒性/排异鉴别表、相互作用药物分类表（逐格校验）。
- 新增识别错误更正机制：`meta.corrections` 记录原件文字、更正文字、位置和确认人；须用户确认后才可更正，校验器检查错误文字是否仍残留在原文纯文本中；各版本渲染输出「原件更正记录」节。
- SKILL.md 工作流第 6 步：出报告前列出全部可出版本并询问用户；用户已指定版本的直接生成。

### 0.2.0（2026-11-24）

- Schema 重写：12 模块全部必填；缺项可填 `未提及`/`不适用`/`尚不明确`；新增字段级出处对象和 `meta.references`、`meta.review`；去掉只适用于个别药品的字段，改为通用 `items` 结构；补充【警示语】【临床试验】【药物滥用和药物依赖】、中药处方组成、核准/修改日期；`dosage` 增加给药途径、频次、最大剂量、肝肾功能调整等。
- 章节名称与 NMPA 统一（药物相互作用、禁忌、临床试验、警示语）；四类标签写法统一。
- 新增校验、渲染、对比脚本，患者版模板和虚构示例。
- HTML 母版：开源字体优先、A4 打印样式、大字版、无警示语时的显示、语义化结构。
- 合规：补充患者版和对比表红线，明确默认不联网，删去未经核实的外部引用和宣传性表述。
- SKILL.md 精简，背景说明移到 README。

### 0.1.0

- 初版。

---

## 许可证 | License

MIT License.
