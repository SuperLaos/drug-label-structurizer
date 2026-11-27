# drug-label-structurizer（药品说明书结构化）v0.2.2

> 把药品说明书忠实整理为对齐 NMPA 章节的 12 模块结构化文档和可校验 JSON，输出 Markdown / HTML / 速查卡 / 患者版 / 对比表。所有产出须经药师复核。

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**语言 / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## 标签

![药品说明书](https://img.shields.io/badge/%E8%8D%AF%E5%93%81%E8%AF%B4%E6%98%8E%E4%B9%A6-lightgrey?style=flat-square) ![12模块骨架](https://img.shields.io/badge/12%E6%A8%A1%E5%9D%97%E9%AA%A8%E6%9E%B6-lightgrey?style=flat-square) ![NMPA章节](https://img.shields.io/badge/NMPA%E7%AB%A0%E8%8A%82-lightgrey?style=flat-square) ![FDA SPL兼容](https://img.shields.io/badge/FDA%20SPL%E5%85%BC%E5%AE%B9-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![字段级出处](https://img.shields.io/badge/%E5%AD%97%E6%AE%B5%E7%BA%A7%E5%87%BA%E5%A4%84-lightgrey?style=flat-square) ![原文逐字校验](https://img.shields.io/badge/%E5%8E%9F%E6%96%87%E9%80%90%E5%AD%97%E6%A0%A1%E9%AA%8C-lightgrey?style=flat-square) ![要点版](https://img.shields.io/badge/%E8%A6%81%E7%82%B9%E7%89%88-lightgrey?style=flat-square) ![完整版](https://img.shields.io/badge/%E5%AE%8C%E6%95%B4%E7%89%88-lightgrey?style=flat-square) ![患者版](https://img.shields.io/badge/%E6%82%A3%E8%80%85%E7%89%88-lightgrey?style=flat-square) ![适老化](https://img.shields.io/badge/%E9%80%82%E8%80%81%E5%8C%96-lightgrey?style=flat-square) ![速查卡](https://img.shields.io/badge/%E9%80%9F%E6%9F%A5%E5%8D%A1-lightgrey?style=flat-square) ![多药对比](https://img.shields.io/badge/%E5%A4%9A%E8%8D%AF%E5%AF%B9%E6%AF%94-lightgrey?style=flat-square) ![药师复核](https://img.shields.io/badge/%E8%8D%AF%E5%B8%88%E5%A4%8D%E6%A0%B8-lightgrey?style=flat-square) ![合规免责](https://img.shields.io/badge/%E5%90%88%E8%A7%84%E5%85%8D%E8%B4%A3-lightgrey?style=flat-square) ![离线可用](https://img.shields.io/badge/%E7%A6%BB%E7%BA%BF%E5%8F%AF%E7%94%A8-lightgrey?style=flat-square) ![Python标准库](https://img.shields.io/badge/Python%E6%A0%87%E5%87%86%E5%BA%93-lightgrey?style=flat-square) ![WorkBuddy技能](https://img.shields.io/badge/WorkBuddy%E6%8A%80%E8%83%BD-lightgrey?style=flat-square)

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
- **可校验的 JSON Schema（draft-07）**：12 模块全部必填；缺项填 `未提及` / `不适用`；原文"尚不明确"原样保留；非原文内容必须带出处字段。
- **四类标注**：`未提及` / `不适用` / `【联网补充】` / `【监管差异】`，补充内容编号对应文末参考来源。
- **校验脚本**：结构校验 + 出处编号、标注一致性、原文逐字/数字核对、中药"尚不明确"提示等语义检查。
- **渲染脚本**：一键输出 Markdown、HTML（目录、A4 打印、大字版）、单药速查卡、多药对比表。
- **患者版模板**：带合规红线的适老化通俗版撰写模板。
- **虚构示例**：完整的原文 → JSON → 渲染结果示例，便于上手。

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
│   └── structured_drug_label.schema.json     # JSON Schema（机器校验）
├── scripts/
│   ├── label_common.py                       # 公共函数
│   ├── validate_label.py                     # 校验 + QA 自检
│   ├── render.py                             # JSON → MD / HTML / 速查卡
│   └── compare.py                            # 多药对比表
├── assets/
│   ├── label_html_template.html              # HTML 母版
│   ├── patient_version_template.md           # 患者版模板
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
