---
name: drug-label-structurizer
version: "0.2.2"
display_name: 药品说明书结构化
display_name_en: Drug Label Structurizer
description_zh: 将药品说明书（docx/pdf/图片/文本）忠实整理为对齐 NMPA 章节的 12 模块结构化文档与可校验 JSON，支持 Markdown、HTML、速查卡、患者版、多药对比表输出，内置校验脚本与强制药师复核。触发词：药品说明书结构化、说明书整理、说明书转JSON、患者版说明书、多药对比、药品知识库字段提取、SPL结构化。
description_en: Faithfully structures drug package inserts (docx/pdf/image/text) into a 12-module document aligned with NMPA chapters plus a validated JSON, with Markdown, HTML, quick-card, patient-version and multi-drug comparison outputs, a validation script and mandatory pharmacist review. Triggers - structured drug label, label to JSON, patient version, drug comparison, SPL structuring.
description: 将药品说明书（docx/pdf/图片/文本）忠实整理为对齐 NMPA 章节的 12 模块结构化文档与可校验 JSON，支持 Markdown、HTML、速查卡、患者版、多药对比表输出，内置校验脚本与强制药师复核。触发词：药品说明书结构化、说明书整理、说明书转JSON、患者版说明书、多药对比、药品知识库字段提取、SPL结构化。
---

# 药品说明书结构化（drug-label-structurizer）

把一份药品说明书**忠实**整理成：12 模块结构化文档 + 可校验的 JSON，再按需要输出 Markdown / HTML / 速查卡 / 患者版 / 多药对比表。本技能**只做信息整理与呈现，不替代临床判断，不生成诊疗建议**。所有产出都必须经药师/医师人工复核。

## 1. 核心原则（必须遵守）

1. **不增不减**：原文有的照实提取，数字、单位、限定词（如“慎用”“禁用”“不超过”）一字不改；原文没有的填 `未提及`，该药不适用的填 `不适用`，不得留空。
2. **“尚不明确”原样保留**：原文写“尚不明确”就填 `尚不明确`，不得改成“未提及”，更不得自行补写内容。
3. **默认不联网**：只用用户提供的说明书。需要联网补充或比较境外监管口径时，**先征得用户同意**；补充内容必须标注【联网补充】或【监管差异】并给出参考来源编号。
4. **说明书不载的字段不推断**：ATC 编码、医保编码、药品本位码、相互作用强弱分级、MedDRA 系统器官分类等，说明书没写就填 `未提及`，不得由 AI 自行判断填写。
5. **来源可追溯**：保留源文件名、核准日期、修改日期；高风险字段（剂量、禁忌、警示语、严重不良反应）尽量记录原文摘录 `quote`。
6. **隐私与合规**：不上传、不记录患者个人信息；跨境内容只标注差异，不下统一结论；输出物不得用于药品广告或推广宣传。

### 精炼要点（默认交付形态）

- 给人看的 MD / HTML 默认是**要点版**，不是原文复制。每个模块写 `key_points`（主题 + 要点），每条一句话，尽量不超过 60 字；同类合并，删去重复、背景和解释性文字。
- 精炼不能丢的内容：剂量、频次、上限、疗程；减量和停药阈值；监测项目和频率；全部禁忌；警示语要点；严重不良反应；必须避免或需要调整剂量的相互作用。
- **要点只摘录、不改写**：每段必须是原文原句或原句片段，可用“……”省略中间内容，多段用“；”连接；不得换说法、不得换算数字。校验脚本逐段对照原文，找不到即报错。
- **警示语**在要点版中以“警示语（摘要）”出现两处：页首提示框，以及模块一基本信息表的最后一行；不单独成节。完整原文见完整版。
- **关键表格原样保留**：不良反应频次表、上市后不良反应表、鉴别诊断表、相互作用药物分类表等，用模块的 `tables` 字段收录，单元格照原文。
- 原文全文保留在 JSON 的 `text` 字段，用于追溯；需要全文时用 `render.py --full` 输出完整版。


## 2. 工作流

1. **确认输入与需求**
   - 确认源文件格式与清晰度、是否允许联网补充（默认不允许）。输出版本在第 6 步统一询问。
   - 一份说明书对应一份 JSON。同一文件含多个规格、多个适应症时，在 `strengths`、`indications.items`、`dosage.items` 里分条，不拆成多份 JSON。
2. **解析原文**
   - docx/pdf 用文档解析工具提取文本和表格，保留章节层级与表格结构。
   - 图片或扫描件做 OCR。识别不清的位置记入 `meta.ocr.low_confidence_spots`，相关字段用字段对象并设 `"ocr_uncertain": true`；关键数字看不清时停下来，请用户提供更清晰的原件，不要猜。
   - 把提取出的原文另存为 UTF-8 纯文本（如 `xxx_source.txt`），供第 5 步逐字核对。
   - 发现疑似识别/录入错误（如“保甲利尿剂”）时先照原文保留并告诉用户；**用户确认是错误后**才更正：同步改 `xxx_source.txt` 和 JSON，并在 `meta.corrections` 记录原文字、更正后文字、位置、确认人。不得自行更正。
3. **按 Schema 填写 JSON**
   - 字段规则见 `references/json_schema.md`，机器校验以 `references/structured_drug_label.schema.json` 为准。
   - 每个模块先把原文全文填进 `text`，再按需拆分到 `items` 等子字段。
   - 中药：`label_type` 填 `中药`，`indications.heading` 填 `功能主治`，处方组成填 `product.composition.tcm_formula`。
   - 生物制品的【免疫原性】【保存运输】等额外章节，用 `x_` 开头的顶层字段（如 `x_immunogenicity`）。
   - `meta.review.status` 一律填 `待复核`。
4. **标注**：按第 4 节规则使用四类标签，同步更新 `meta.annotations`、`meta.web_supplemented`、`meta.references`、`meta.data_source_statement`。
5. **运行校验（必须）**
   ```bash
   python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
   ```
   有错误必须修正后重跑，直到通过；“提示”项逐条人工确认。
6. **确认输出版本（必须，出报告前询问）**：校验通过后，先向用户列出全部可出版本，请用户选择（可多选）。**用户确认前不生成任何报告文件。**

   | 版本 | 说明 |
   |---|---|
   | 要点版 Markdown | 默认推荐；原文摘录要点 + 关键原样表格 |
   | 要点版 HTML | 同上，带目录、A4 打印样式 |
   | 要点版大字版 HTML | 适老化大字号 |
   | 完整版 Markdown / HTML | 各章节原文全文 |
   | 单药速查卡 | 一页摘要 |
   | JSON | 可入库，校验已通过 |
   | 患者版 | 通俗版，须药师审核后发放（见患者版红线） |
   | 多药对比表 | 需要 2 份及以上说明书 JSON |

   用户在请求中已明确指定版本的，按指定版本生成，不再重复询问。
7. **生成所选版本**（见第 5 节），走 QA 清单（第 6 节），附免责与复核声明。
8. **交付**：明确告诉用户复核状态为“待复核”，须经药师/医师复核后才能使用；中药出现“尚不明确”时，提示上市许可持有人（MAH）依规完善。

## 3. 12 模块骨架（与 NMPA 章节对应）

| # | 模块 | 对应 NMPA 章节 | JSON 字段 |
|---|---|---|---|
| 一 | 药品基本信息 | 【药品名称】【成份】【性状】【规格】【贮藏】【包装】【有效期】【执行标准】【批准文号】【上市许可持有人】【生产企业】【核准日期】【修改日期】+【警示语】 | `product`、`warnings`、`meta` |
| 二 | 适应症（中药：功能主治） | 【适应症】/【功能主治】 | `indications` |
| 三 | 用法用量 | 【用法用量】 | `dosage` |
| 四 | 药理毒理 | 【药理毒理】 | `pharmacology_toxicology` |
| 五 | 药代动力学 | 【药代动力学】 | `pharmacokinetics` |
| 六 | 临床试验 | 【临床试验】（只收说明书内记载） | `clinical_trials` |
| 七 | 药物相互作用 | 【药物相互作用】 | `drug_interactions` |
| 八 | 不良反应 | 【不良反应】 | `adverse_reactions` |
| 九 | 禁忌 | 【禁忌】 | `contraindications` |
| 十 | 注意事项 | 【注意事项】【药物滥用和药物依赖】 | `precautions` |
| 十一 | 特殊人群用药 | 【孕妇及哺乳期妇女用药】【儿童用药】【老年用药】+ 肝/肾功能损害 | `special_populations` |
| 十二 | 药物过量 | 【药物过量】 | `overdosage` |

说明：
- 【警示语】对应 FDA SPL 的 Boxed Warning（黑框警告）。境外 Boxed Warning 只能作为【监管差异】写入 `warnings.spl_boxed_warning`。
- 化学药品和治疗用生物制品说明书的章节以 NMPA 发布的说明书通用格式和撰写指南为准（引用指南全称前请以 NMPA 官网发布的版本核对）。
- **中药提示**：依《中药注册管理专门规定》，中药说明书【禁忌】【不良反应】【注意事项】中任何一项为“尚不明确”的，在规定的过渡期满后申请药品再注册时不予再注册。整理时照原文保留“尚不明确”，并在交付说明中提示 MAH 依规完善；AI 不得代为补写。

## 4. 四类标签

| 标签 | 含义 | 在 JSON 中的写法 |
|---|---|---|
| `未提及` | 说明书没有这一项 | 直接填字符串 `"未提及"` |
| `不适用` | 该药品/场景不适用 | 直接填字符串 `"不适用"` |
| `【联网补充】` | 说明书没有、经用户同意检索补充 | `{"value": "…", "source_type": "联网补充", "ref_id": "R1"}` |
| `【监管差异】` | 其他国家/地区监管口径不同 | `{"value": "…", "source_type": "监管差异", "ref_id": "R2", "region": "美国 FDA"}` |

- 【联网补充】【监管差异】必须在文末“参考来源”列出可核查的来源（编号与 `meta.references` 一致），来源须是官方或权威出处，并经过实际访问核实。
- 纯原文整理时，`data_source_statement` 必须写明“未联网补充”。
- `尚不明确` 不是标签，是原文措辞，照抄即可。

## 5. 输出形态

| 形态 | 生成方式 | 要点 |
|---|---|---|
| JSON | AI 按 Schema 填写 | 必须先通过 `validate_label.py` |
| Markdown | `python scripts/render.py label.json --format md` | 12 模块、表格、警示语与数据来源提示、文末参考来源与免责声明 |
| HTML | `python scripts/render.py label.json --format html`（大字版加 `--large`） | 目录锚点、返回目录/顶部、A4 打印样式、无警示语时显示“未提及” |
| 单药速查卡 | `python scripts/render.py label.json --format card` | 仿 SPL Highlights：警示语、适应症、用法用量、**全部禁忌**、严重不良反应、特殊人群 |
| 患者版 | AI 按 `assets/patient_version_template.md` 撰写 | 见下方红线 |
| 多药对比表 | `python scripts/compare.py a.json b.json …` | 只并列原文，见下方红线 |

**患者版红线**
- 只换说法不改事实：剂量、次数、数字、单位、禁忌人群、严重不良反应原样保留，禁忌与严重不良反应全部列出。
- 不写疗效承诺和绝对化用语（如“安全无副作用”“根治”“最好”）。
- 处方药患者版只用于医疗机构或药房内的用药指导，不得用于面向公众的宣传推广。
- 篇幅约为原说明书的 10%–20%；须经药师审核后发放。
- 适老化需求可参考 NMPA 药品说明书适老化及无障碍改革试点相关要求，提供大字版（HTML `--large` 或正文不小于 18pt 的 Word/PDF）、简化版、电子版。

**多药对比表红线**
- 只逐项并列各说明书原文，**不做优劣判断、不给推荐或结论**，不得用于比较宣传。
- 各药说明书核准时间、撰写口径不同，表头下方须保留脚本自动生成的说明。

## 6. QA 清单（交付前逐项确认）

- [ ] 出报告前已列出全部可出版本，并按用户选择生成
- [ ] `validate_label.py` 运行通过（0 错误），“提示”项已逐条确认
- [ ] 12 个模块齐全，章节名称与 NMPA 一致
- [ ] 剂量、频次、单位、百分比与原文逐字核对（已提供 `--source` 原文做自动比对）
- [ ] 警示语、禁忌、严重不良反应完整，未遗漏、未弱化
- [ ] “尚不明确”原样保留，未被改成“未提及”或被补写
- [ ] ATC/医保编码/本位码/相互作用分级等说明书不载的字段，没有 AI 自行推断的值
- [ ] 【联网补充】【监管差异】均已获用户同意，且有可核查的参考来源
- [ ] OCR 存疑处已标注，并在交付说明里请用户核对原件
- [ ] 患者版、对比表符合第 5 节红线
- [ ] 附数据来源声明、免责声明与复核提示；已告知用户须经药师/医师人工复核

## 7. 免责与复核声明模板

渲染脚本会自动生成；手工撰写时使用：

> 整理依据：《XXX 说明书》（商品名；上市许可持有人；批准文号）。本文件内容严格取自该说明书原文，［未联网补充，未引入任何外部来源 / 除标注【联网补充】【监管差异】并列明参考来源的内容外，其余均取自原文］。本文件仅供信息整理与学习参考，**不构成任何诊疗建议**，具体用药请遵说明书及医师/药师的专业判断。AI 整理结果须经具备资质的医药专业人员复核后方可使用。

## 8. 资源

| 路径 | 用途 |
|---|---|
| `references/json_schema.md` | 字段说明与填写规则（人读） |
| `references/structured_drug_label.schema.json` | JSON Schema（draft-07，机器校验） |
| `scripts/validate_label.py` | 结构校验 + 语义 QA（出处编号、标注一致性、原文逐字/数字核对、中药提示） |
| `scripts/render.py` | JSON → Markdown / HTML / 速查卡 |
| `scripts/compare.py` | 多药横向对比表 |
| `assets/label_html_template.html` | HTML 母版（含大字版与打印样式） |
| `assets/patient_version_template.md` | 患者版撰写模板 |
| `examples/` | 虚构示例：原文、JSON 及渲染结果 |

脚本只依赖 Python 3.8+ 标准库；安装了 `jsonschema` 时校验会自动使用它。
