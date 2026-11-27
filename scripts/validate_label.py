"""校验结构化药品说明书 JSON：Schema 结构校验 + 语义 QA 自检。

用法：
    python validate_label.py label.json [label2.json ...] [--source 原文.txt] [--report qa_report.md]

退出码：0 = 无错误；1 = 存在错误；2 = 参数或文件问题。
--source 仅支持单个 JSON；提供后会逐字核对 quote，并核对高风险字段里的数字是否出现在原文中。
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_common import (ABSENT, SCHEMA_PATH, alias_count, is_field, load_json,  # noqa: E402
                          plain, setup_io, to_canonical, walk)

# ---------------------------------------------------------------- Schema 校验

_TYPES = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "boolean": lambda v: isinstance(v, bool),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "null": lambda v: v is None,
}


def _resolve(ref, root):
    node = root
    for part in ref.lstrip("#/").split("/"):
        node = node[part]
    return node


def mini_validate(v, s, root, path="$"):
    """draft-07 子集校验器（覆盖本 Schema 用到的全部关键字）。返回错误列表。"""
    if "$ref" in s:
        return mini_validate(v, _resolve(s["$ref"], root), root, path)
    errs = []
    if "oneOf" in s:
        ok = [sub for sub in s["oneOf"] if not mini_validate(v, sub, root, path)]
        if len(ok) != 1:
            errs.append(f"{path}: 取值形式不符合要求（应为非空字符串 / 带出处的字段对象 / 列表 / 未提及·不适用·尚不明确 之一，实际匹配 {len(ok)} 种）")
        return errs
    t = s.get("type")
    if t and not _TYPES[t](v):
        return [f"{path}: 类型应为 {t}，实际为 {type(v).__name__}"]
    if "enum" in s and v not in s["enum"]:
        errs.append(f"{path}: 取值 {v!r} 不在允许范围 {s['enum']}")
    if isinstance(v, str):
        if len(v) < s.get("minLength", 0):
            errs.append(f"{path}: 不能为空字符串（缺项请填 未提及 / 不适用）")
        if "pattern" in s and not re.search(s["pattern"], v):
            errs.append(f"{path}: 格式不符（{s['pattern']}）")
    if isinstance(v, list):
        if len(v) < s.get("minItems", 0):
            errs.append(f"{path}: 列表不能为空（缺项请直接填 \"未提及\"）")
        if s.get("uniqueItems") and len({repr(i) for i in v}) != len(v):
            errs.append(f"{path}: 存在重复项")
        if "items" in s:
            for i, item in enumerate(v):
                errs += mini_validate(item, s["items"], root, f"{path}[{i}]")
    if isinstance(v, dict):
        for r in s.get("required", []):
            if r not in v:
                errs.append(f"{path}: 缺少必填字段 {r}")
        props = s.get("properties", {})
        pprops = s.get("patternProperties", {})
        for k, val in v.items():
            if k in props:
                errs += mini_validate(val, props[k], root, f"{path}.{k}")
                continue
            matched = [p for p in pprops if re.search(p, k)]
            if matched:
                for p in matched:
                    errs += mini_validate(val, pprops[p], root, f"{path}.{k}")
            elif s.get("additionalProperties") is False:
                errs.append(f"{path}: 不允许的字段 {k}（自定义字段请以 x_ 开头放在顶层）")
    return errs


def schema_validate(doc, schema):
    try:
        import jsonschema  # type: ignore
    except ImportError:
        return mini_validate(doc, schema, schema), "内置校验器"
    validator = jsonschema.Draft7Validator(schema)
    errs = []
    for e in sorted(validator.iter_errors(doc), key=lambda e: [str(p) for p in e.absolute_path]):
        loc = "$" + "".join(f"[{p}]" if isinstance(p, int) else f".{p}" for p in e.absolute_path)
        errs.append(f"{loc}: {e.message}")
    return errs, f"jsonschema {getattr(jsonschema, '__version__', '')}".strip()


# ---------------------------------------------------------------- 语义 QA

NUM_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:mg/kg|mg/m2|mg/m²|μg|ug|mg|g|ml|mL|IU|U|%|片|粒|袋|支|次|小时|h|日|天|周)?")
HIGH_RISK = ("$.dosage", "$.contraindications", "$.warnings", "$.adverse_reactions.serious", "$.overdosage")
SOURCED_ONLY = ("$.product.atc", "$.product.nhsa_code", "$.product.drug_standard_code")


def _norm(s):
    return re.sub(r"\s+", "", s)


def semantic_check(doc, source_text=None):
    errors, warns = [], []
    meta = doc.get("meta", {})
    refs = {r.get("id") for r in meta.get("references", []) if isinstance(r, dict)}
    used_refs, has_web, has_reg, has_absent = set(), False, False, set()
    uncertain = []

    for path, val in walk({k: v for k, v in doc.items() if k != "meta"}):
        if is_field(val):
            st = val.get("source_type")
            if st in ("联网补充", "监管差异"):
                has_web |= st == "联网补充"
                has_reg |= st == "监管差异"
                rid = val.get("ref_id")
                if not rid:
                    errors.append(f"{path}: 【{st}】内容缺少 ref_id")
                elif rid not in refs:
                    errors.append(f"{path}: ref_id {rid} 在 meta.references 中不存在")
                else:
                    used_refs.add(rid)
                if st == "监管差异" and not val.get("region"):
                    errors.append(f"{path}: 【监管差异】必须注明来源国家/地区（region）")
            if val.get("ocr_uncertain"):
                uncertain.append(path)
            if source_text is not None and val.get("quote") and _norm(val["quote"]) not in _norm(source_text):
                errors.append(f"{path}: quote 在原文中找不到，疑似改写或臆造：{val['quote'][:40]}")
        else:
            if val in ABSENT:
                has_absent.add(val)
            if path.startswith(SOURCED_ONLY) or re.match(r"^\$\.drug_interactions\.items\[\d+\]\.severity$", path):
                if val not in ABSENT:
                    errors.append(f"{path}: 说明书通常不载此项，填值时必须用带出处的字段对象，否则请填 未提及")
        if path.startswith("$.warnings.spl_boxed_warning") and val not in ABSENT:
            if not (is_field(val) and val.get("source_type") == "监管差异"):
                errors.append(f"{path}: 境外 Boxed Warning 只能以【监管差异】形式填写")

    # 标注与声明一致性
    ann = set(meta.get("annotations", []))
    if bool(meta.get("web_supplemented")) != (has_web or has_reg):
        errors.append("meta.web_supplemented 与正文是否含【联网补充】/【监管差异】不一致")
    for flag, name in ((has_web, "【联网补充】"), (has_reg, "【监管差异】")):
        if flag and name not in ann:
            errors.append(f"meta.annotations 缺少 {name}")
        if not flag and name in ann:
            warns.append(f"meta.annotations 含 {name}，但正文没有对应内容")
    for a in ("未提及", "不适用"):
        if a in has_absent and a not in ann:
            warns.append(f"正文使用了“{a}”，meta.annotations 未列出")
    stmt = meta.get("data_source_statement", "")
    if not (has_web or has_reg) and "未联网补充" not in stmt:
        errors.append("纯原文整理时 data_source_statement 必须写明“未联网补充”")
    if (has_web or has_reg) and "未联网补充" in stmt:
        errors.append("data_source_statement 写了“未联网补充”，但正文含联网/监管差异内容")
    for rid in sorted(refs - used_refs):
        warns.append(f"参考来源 {rid} 未被任何字段引用")

    # 复核状态
    review = meta.get("review", {})
    if review.get("status") == "已复核" and not (review.get("reviewer") and review.get("review_date")):
        errors.append("review.status 为“已复核”时必须填写 reviewer 与 review_date")
    if review.get("status") != "已复核":
        warns.append(f"复核状态：{review.get('status', '未填写')}——交付前须经药师/医师人工复核")

    # 适应症引用
    ids = {i.get("id") for i in doc.get("indications", {}).get("items", []) if isinstance(i, dict) and i.get("id")}
    for i, d in enumerate(doc.get("dosage", {}).get("items", []) or []):
        ref = d.get("indication_ref") if isinstance(d, dict) else None
        if ref and ref not in ids:
            errors.append(f"$.dosage.items[{i}].indication_ref {ref} 在 indications.items 中不存在")

    # 中药“尚不明确”提示
    if meta.get("label_type") == "中药":
        for key, zh in (("contraindications", "禁忌"), ("adverse_reactions", "不良反应"), ("precautions", "注意事项")):
            v = plain(doc.get(key, {}).get("text"))
            if v in ("尚不明确", "未提及"):
                warns.append(f"中药【{zh}】为“{v}”：依《中药注册管理专门规定》，请提示上市许可持有人依规完善；"
                             "AI 不得自行补写该项内容")

    for c in meta.get("corrections", []) or []:
        warns.append(f"已更正识别错误：{c.get('location')}“{c.get('original')}”→“{c.get('corrected')}”（确认人：{c.get('confirmed_by')}）")
        if source_text is not None and c.get("original") and c["original"] in source_text:
            errors.append(f"更正记录中的错误文字“{c['original']}”仍出现在原文纯文本中，请同步更正 source.txt")
    if uncertain:
        warns.append("以下字段 OCR 识别存疑，须人工对照原件：" + "、".join(uncertain))
    for spot in meta.get("ocr", {}).get("low_confidence_spots", []) or []:
        warns.append(f"OCR 低置信位置：{spot}")

    # 要点与表格必须为原文摘录
    if source_text is not None:
        src_n = _norm(source_text)
        for path, val in walk(doc):
            is_kp = ".key_points" in path and path.endswith(".point")
            is_cell = ".tables[" in path and ".rows[" in path
            if not (is_kp or is_cell):
                continue
            if is_field(val) and val.get("source_type") != "原文":
                continue
            for piece in re.split(r"；|……", plain(val)):
                piece = _norm(piece).strip("。，、；：")
                if piece and piece not in src_n:
                    errors.append(f"{path}: 片段在原文中找不到（要点须摘录原文，不得改写）：{piece[:40]}")

    # 高风险字段数字核对
    if source_text is not None:
        src = _norm(source_text)
        for path, val in walk(doc):
            if not (path.startswith(HIGH_RISK) or ".key_points" in path):
                continue
            if is_field(val) and val.get("source_type") != "原文":
                continue
            for m in NUM_RE.findall(plain(val)):
                if _norm(m) and _norm(m) not in src:
                    errors.append(f"{path}: 数字“{m.strip()}”在原文中找不到，请逐字核对")
    return errors, warns


# ---------------------------------------------------------------- 入口

def normalize_terms(doc):
    """把任一语言的术语别名归一化为内部中文字面值，返回 (文档, 归一化记录)。

    只归一化「值整体等于某个别名」的字符串，不碰正文句子，避免改写原文摘录。
    """
    changes = []

    def conv(x, path="$"):
        if isinstance(x, str):
            c = to_canonical(x)
            if c != x:
                changes.append(f"{path}: {x!r} → {c!r}")
            return c
        if isinstance(x, list):
            return [conv(i, f"{path}[{n}]") for n, i in enumerate(x)]
        if isinstance(x, dict):
            return {k: conv(v, f"{path}.{k}") for k, v in x.items()}
        return x

    return conv(doc), changes


def check_file(path, schema, source_text):
    try:
        doc = load_json(path)
    except Exception as e:  # noqa: BLE001
        return [f"无法读取 JSON：{e}"], [], "—"
    doc, changes = normalize_terms(doc)
    s_errs, engine = schema_validate(doc, schema)
    if s_errs:
        return s_errs, ["结构校验未通过，已跳过语义检查"], engine
    e, w = semantic_check(doc, source_text)
    if changes:
        w = [f"已将 {len(changes)} 处多语言术语归一化为内部字面值（校验按内部值进行）：" + "；".join(changes[:8])
             + ("；…" if len(changes) > 8 else "")] + w
    return e, w, engine


def main():
    setup_io()
    ap = argparse.ArgumentParser(description="结构化药品说明书 JSON 校验与 QA 自检")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--source", help="说明书原文纯文本（UTF-8），用于逐字核对")
    ap.add_argument("--report", help="把结果另存为 Markdown 报告")
    a = ap.parse_args()
    if a.source and len(a.files) > 1:
        print("--source 只能配合单个 JSON 使用", file=sys.stderr)
        return 2
    schema = load_json(SCHEMA_PATH)
    source_text = Path(a.source).read_text(encoding="utf-8-sig") if a.source else None

    lines, failed = ["# QA 校验报告", ""], False
    for f in a.files:
        errs, warns, engine = check_file(f, schema, source_text)
        failed |= bool(errs)
        lines += [f"## {Path(f).name}", "", f"- 校验引擎：{engine}",
                  f"- 多语言术语表：{alias_count()} 个别名已加载",
                  f"- 结论：{'❌ 未通过' if errs else '✅ 通过'}（错误 {len(errs)}，提示 {len(warns)}）", ""]
        if errs:
            lines += ["### 错误（必须修正）", ""] + [f"- {x}" for x in errs] + [""]
        if warns:
            lines += ["### 提示（人工确认）", ""] + [f"- {x}" for x in warns] + [""]
    lines += ["---", "", "脚本只能检查结构与一致性，不能替代逐字核对和药师/医师人工复核。"]
    out = "\n".join(lines)
    print(out)
    if a.report:
        Path(a.report).write_text(out + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
