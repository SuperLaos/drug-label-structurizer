# JSON Schema 说明 — StructuredDrugLabel v0.2.0（draft-07）

机器可读的 Schema 文件是 `references/structured_drug_label.schema.json`，校验以它为准。本文件是给人看的字段说明和填写规则。

The machine-readable schema lives in `references/structured_drug_label.schema.json` (authoritative). This file is the human-readable guide.

---

## 1. 三条填写铁律 | Three Filling Rules

1. **12 个模块全部必填**，每个模块至少要有 `text`。说明书没有这一章时填 `"未提及"`，不适用时填 `"不适用"`，不能留空，也不能省略字段。
2. **原文写“尚不明确”时原样保留**，填 `"尚不明确"`，不得改成“未提及”。“未提及”只表示说明书里没有这一项。
3. **不是原文的内容必须用带出处的字段对象**，写法如下：

```json
{ "value": "……", "source_type": "联网补充", "ref_id": "R1" }
{ "value": "……", "source_type": "监管差异", "ref_id": "R2", "region": "美国 FDA" }
```

`ref_id` 必须能在 `meta.references` 里找到。普通字符串一律视为“说明书原文”。

## 2. 三种取值写法 | Value Forms

| 写法 | 含义 | 示例 |
|---|---|---|
| 字符串 | 说明书原文，或 `未提及` / `不适用` / `尚不明确` | `"口服。一次1片，一日2次。"` |
| 字段对象（`field`） | 需要记录出处、页码、原文摘录、OCR 存疑时用 | `{"value":"一次1片","source_type":"原文","page":"2","quote":"一次1片"}` |
| 列表（`textList`） | 多条内容；整项缺失时直接写 `"未提及"` 这样的字符串 | `["头痛","恶心"]` 或 `"未提及"` |

`field` 对象的属性：`value`（必填）、`source_type`（必填：`原文` / `联网补充` / `监管差异`）、`ref_id`、`region`、`page`、`quote`、`ocr_uncertain`（OCR 存疑时设为 `true`）。

## 3. 顶层结构与 NMPA 章节映射 | Top-level Structure ↔ NMPA

| # | JSON 字段 | 对应 NMPA 章节 | 必填子字段 |
|---|---|---|---|
| — | `meta` | 【核准日期】【修改日期】+ 来源、标注、参考来源、复核状态 | 见第 4 节 |
| 一 | `product` | 【药品名称】【成份】【性状】【规格】【贮藏】【包装】【有效期】【执行标准】【批准文号】【上市许可持有人】【生产企业】 | 15 个基本字段 |
| 一 | `warnings` | 【警示语】（对应 SPL Boxed Warning） | `text` |
| 二 | `indications` | 【适应症】（中药为【功能主治】，用 `heading` 区分） | `heading`、`text` |
| 三 | `dosage` | 【用法用量】 | `text` |
| 四 | `pharmacology_toxicology` | 【药理毒理】 | `text` |
| 五 | `pharmacokinetics` | 【药代动力学】 | `text` |
| 六 | `clinical_trials` | 【临床试验】（只收说明书内记载） | `text` |
| 七 | `drug_interactions` | 【药物相互作用】 | `text` |
| 八 | `adverse_reactions` | 【不良反应】 | `text` |
| 九 | `contraindications` | 【禁忌】 | `text` |
| 十 | `precautions` | 【注意事项】+【药物滥用和药物依赖】 | `text` |
| 十一 | `special_populations` | 【孕妇及哺乳期妇女用药】【儿童用药】【老年用药】+ 肝/肾功能损害 | 5 个子字段 |
| 十二 | `overdosage` | 【药物过量】 | `text` |

每个模块的 `text` 放该章节的原文全文（或忠实分段），`items` 等结构化子字段是在 `text` 基础上的拆分，**拆分不得改动数字、单位和限定词**。

自定义扩展字段统一以 `x_` 开头放在顶层，例如 `x_immunogenicity`（生物制品【免疫原性】）、`x_transport`（【保存运输】）。

## 4. `meta` 字段 | Meta

| 字段 | 必填 | 说明 |
|---|---|---|
| `schema_version` | 是 | 固定 `"0.2.0"` |
| `source_file` | 是 | 源文件名 |
| `source_sha256` | 否 | 源文件 SHA-256，用于版本追溯 |
| `label_type` | 是 | `化学药品` / `治疗用生物制品` / `预防用生物制品` / `中药` / `天然药物` / `其他` |
| `approval_date` | 是 | `YYYY-MM-DD`，或 `未提及` |
| `revision_dates` | 是 | 日期数组（说明书可能有多次修改），或 `未提及` |
| `version` | 否 | 说明书版本号 |
| `data_source_statement` | 是 | 数据来源声明。未联网时必须包含“未联网补充” |
| `web_supplemented` | 是 | 是否含【联网补充】/【监管差异】内容，须与正文一致 |
| `annotations` | 是 | 本文件实际用到的标签：`未提及` / `不适用` / `【联网补充】` / `【监管差异】` |
| `references` | 是 | 参考来源数组 `{id: "R1", title, url, region, accessed}`；未联网时为空数组 |
| `ocr` | 否 | `{used, low_confidence_spots[]}` |
| `review` | 是 | `{status: 待复核/已复核/退回修改, reviewer, review_date, notes}`。AI 产出一律为 `待复核` |

## 5. 容易出错的字段 | Pitfalls

| 字段 | 规则 |
|---|---|
| `product.atc` / `nhsa_code` / `drug_standard_code` | 说明书通常不载。默认 `"未提及"`；要填值必须用 `field` 对象并标注来源 |
| `drug_interactions.items[].severity` | 说明书一般不分强/中/弱。默认 `"未提及"`，不得由 AI 自行判断分级 |
| `drug_interactions.items[].effect` | 枚举：升高本药暴露 / 降低本药暴露 / 升高合用药暴露 / 降低合用药暴露 / 药效学相互作用 / 食物/饮品 / 其他 / 未明确 |
| `adverse_reactions.by_frequency[].frequency` | 照原文写（如“常见（≥1%，<10%）”），不要自行换算成 CIOMS 分级 |
| `adverse_reactions.by_frequency[].soc` | 原文有系统器官分类就照抄，没有就填 `"未提及"`，不要自行套 MedDRA |
| `warnings.spl_boxed_warning` | 境外 Boxed Warning 只能作为【监管差异】填写，并给出 `region` 与 `ref_id` |
| 中药 `contraindications` / `adverse_reactions` / `precautions` | 原文为“尚不明确”时照填；校验脚本会提示 MAH 依《中药注册管理专门规定》完善 |

## 6. 多药对比 | Multi-drug

每个药品一份 JSON 文件。对比时把多份 JSON 一起交给 `scripts/compare.py`，不要合并成一个数组文件。

## 7. 校验 | Validation

```bash
python scripts/validate_label.py path/to/label.json
```

脚本先做 Schema 结构校验，再做语义检查（出处编号能否对上、标注是否一致、中药“尚不明确”提示等）。安装了 `jsonschema` 库会优先使用它；没装时用脚本内置的校验器。

## 8. 要点版 key_points | Key Points

12 个模块（含 `warnings`）都可加 `key_points`：`[{"topic": "器官移植", "point": "术前12小时开始，10～15mg/kg/天……"}]`。
`render.py` 默认按 `key_points` 输出要点版；没有 `key_points` 的模块回退到结构化条目。要点里的数字由校验脚本对照原文核对。

要点 `point` 必须是原文摘录：可用“……”省略中间内容，多段用“；”连接，不得改写。

## 9. 原样表格 tables | Tables

各模块可加 `tables`：`[{"title": "表1 临床试验中观察到的药物不良反应", "headers": ["系统/器官", "频次", "不良反应"], "rows": [["…", "…", "…"]], "note": "…"}]`。
`rows` 单元格须为原文，校验脚本逐格核对；表头可自拟。
