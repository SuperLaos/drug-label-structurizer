"""把结构化药品说明书 JSON 渲染成 Markdown / HTML / 单药速查卡。

用法：
    python render.py label.json --format md   [-o out.md]   [--full]
    python render.py label.json --format html [-o out.html] [--large] [--full]

默认输出要点版（各模块 key_points），--full 输出含各章节原文全文的完整版。
    python render.py label.json --format card [-o card.md]

渲染前请先用 validate_label.py 校验通过。本脚本只做排版，不改写任何内容。
患者版需要用通俗语言改写，由 AI 按 assets/patient_version_template.md 撰写，不由本脚本自动生成。
"""
import argparse
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_common import (ABSENT, MODULES, TEMPLATE_PATH, date_text, disclaimer, drug_title,  # noqa: E402
                          is_field, label, load_json, module_title, plain, setup_io, show, tag)

WARN_LABEL = {True: "警示语", False: "警示语（摘要）"}
CONCISE_NOTE = "本文件为要点版：要点均为说明书原文摘录（“……”表示省略），未改写措辞；完整原文见同名 JSON 或完整版。"

PRODUCT_SCALARS = ["generic_name", "trade_name", "english_name", "pinyin", "dosage_form", "strengths", "appearance",
                   "storage", "packaging", "shelf_life", "standard", "approval_number", "mah", "manufacturer",
                   "atc", "nhsa_code", "drug_standard_code"]


# ---------------------------------------------------------------- 中间结构：blocks

def _scalar(v):
    return isinstance(v, str) or is_field(v)


def cell_value(v):
    """表格单元格：嵌套对象展开成“标签：值”。"""
    if isinstance(v, dict) and not is_field(v):
        return "；".join(f"{label(k)}：{show(x)}" for k, x in v.items())
    return show(v) if v is not None else "未提及"


def table_block(items):
    cols = []
    for it in items:
        for k in it:
            if k not in cols:
                cols.append(k)
    rows = [[it.get(c, "—") for c in cols] for it in items]
    return ("table", [label(c) for c in cols], rows)


def generic_blocks(obj):
    blocks, kv = [], []
    if "text" in obj:
        blocks.append(("h3", "说明书原文"))
        blocks.append(("p", obj["text"]))
    for k, v in obj.items():
        if k in ("text", "heading", "key_points", "tables"):
            continue
        if _scalar(v):
            kv.append((label(k), v))
        elif isinstance(v, list) and v and all(isinstance(i, dict) and not is_field(i) for i in v):
            blocks.append(("h3", "结构化条目" if k == "items" else label(k)))
            blocks.append(table_block(v))
        elif isinstance(v, list):
            blocks.append(("h3", label(k)))
            blocks.append(("ul", v))
        elif isinstance(v, dict):
            blocks.append(("h3", label(k)))
            blocks.append(("kv", [(label(a), b) for a, b in v.items()]))
    if kv:
        blocks.insert(2 if "text" in obj else 0, ("kv", kv))
    return blocks + tables_blocks(obj)


def product_blocks(doc, full=True):
    p = doc["product"]
    blocks = [("h3", "基本信息"), ("kv", [(label(k), p[k]) for k in PRODUCT_SCALARS if k in p])]
    comp = p.get("composition", {})
    if full:
        blocks += [("h3", "成份"), ("p", comp.get("text", "未提及"))]
    elif comp.get("active_ingredients"):
        blocks.append(("h3", "成份"))
    if comp.get("active_ingredients"):
        blocks.append(table_block(comp["active_ingredients"]))
    extra = [(label(k), comp[k]) for k in ("excipients", "tcm_formula") if k in comp]
    if extra:
        blocks.append(("kv", extra))
    w = doc.get("warnings", {})
    if full or not w.get("key_points"):
        blocks += [("h3", "警示语"), ("p", w.get("text", "未提及"))]
    if "spl_boxed_warning" in w:
        blocks.append(("kv", [(label("spl_boxed_warning"), w["spl_boxed_warning"])]))
    m = doc["meta"]
    dates = [("核准日期", m.get("approval_date", "未提及")), ("修改日期", date_text(m.get("revision_dates")))]
    if full:
        blocks += [("h3", "核准与修改日期"), ("kv", dates)]
    else:
        blocks[1][1].extend(dates)
        if w.get("key_points"):
            blocks[1][1].append(("警示语（摘要）", warn_brief(doc, False)))
    return blocks


def kp_block(kps):
    return ("table", ["要点", "原文摘录"], [[kp["topic"], kp["point"]] for kp in kps])


def tables_blocks(obj):
    out = []
    for t in (obj.get("tables", []) if isinstance(obj, dict) else []):
        out += [("h3", t["title"]), ("table", t["headers"], t["rows"])]
        if t.get("note"):
            out.append(("p", t["note"]))
    return out


def concise_blocks(obj):
    if not isinstance(obj, dict):
        return [("p", obj)]
    if obj.get("key_points"):
        return [kp_block(obj["key_points"])] + tables_blocks(obj)
    if plain(obj.get("text")) in ABSENT:
        return [("p", obj.get("text", "未提及"))]
    return generic_blocks(obj)


def warn_brief(doc, full):
    w = doc.get("warnings", {})
    if full or not w.get("key_points"):
        return show(warning_text(doc))
    return "；".join(plain(kp["point"]) for kp in w["key_points"])


def all_sections(doc, full=False):
    out = []
    for i, (num, key, zh, _en) in enumerate(MODULES, 1):
        title = f"{num}、{module_title(doc, key, zh)}"
        obj = doc.get(key, {})
        if key == "product":
            blocks = product_blocks(doc, full)
        elif not full:
            blocks = concise_blocks(obj)
        else:
            blocks = generic_blocks(obj)
        out.append((f"sec{i}", title, blocks))
    extras = [(k, v) for k, v in doc.items() if k.startswith("x_")] if full else []
    for j, (k, v) in enumerate(extras, 13):
        blocks = generic_blocks(v) if isinstance(v, dict) and not is_field(v) else [("p", v)]
        out.append((f"sec{j}", f"附：{k[2:]}", blocks))
    return out


def warning_text(doc):
    return doc.get("warnings", {}).get("text", "未提及")


def subtitle(doc):
    m = doc["meta"]
    return (f"依据：{m.get('source_file')}｜核准日期：{m.get('approval_date', '未提及')}"
            f"｜修改日期：{date_text(m.get('revision_dates'))}｜复核状态：{m.get('review', {}).get('status', '待复核')}")


# ---------------------------------------------------------------- Markdown

def md_cell(v):
    return cell_value(v).replace("|", "\\|").replace("\n", "<br>")


def md_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "h3":
            out += [f"### {b[1]}", ""]
        elif kind == "p":
            out += [show(b[1]), ""]
        elif kind == "ul":
            out += [f"- {show(x)}" for x in b[1]] + [""]
        elif kind == "kv":
            out += ["| 项目 | 内容 |", "|---|---|"] + [f"| {k} | {md_cell(v)} |" for k, v in b[1]] + [""]
        elif kind == "table":
            out += ["| " + " | ".join(b[1]) + " |", "|" + "---|" * len(b[1])]
            out += ["| " + " | ".join(md_cell(c) for c in row) + " |" for row in b[2]] + [""]
    return out


def corrections_text(doc):
    cs = doc["meta"].get("corrections") or []
    return "；".join(f"{c['location']}：原件“{c['original']}”经{c['confirmed_by']}确认为识别错误，已更正为“{c['corrected']}”" for c in cs)


def references_md(doc):
    refs = doc["meta"].get("references", [])
    if not refs:
        return ["## 参考来源", "", "本文件未联网补充，无外部参考来源。", ""]
    out = ["## 参考来源", ""]
    for r in refs:
        extra = "，".join(x for x in (r.get("region"), r.get("url"), r.get("accessed") and f"访问于 {r['accessed']}") if x)
        out.append(f"- [{r['id']}] {r['title']}" + (f"（{extra}）" if extra else ""))
    return out + [""]


def render_md(doc, full=False):
    w = warning_text(doc)
    out = [f"# {drug_title(doc)} · 结构化说明书", "", f"> {subtitle(doc)}", ""]
    out += [f"> **⚠ {WARN_LABEL[full]}：** {warn_brief(doc, full)}", ""] if plain(w) not in ABSENT else ["> 警示语：说明书未载（未提及）", ""]
    out += [f"> **数据来源：** {doc['meta']['data_source_statement']}", ""]
    if not full:
        out += [f"> {CONCISE_NOTE}", ""]
    for _sid, title, blocks in all_sections(doc, full):
        out += [f"## {title}", ""] + md_blocks(blocks)
    if corrections_text(doc):
        out += ["## 原件更正记录", "", corrections_text(doc), ""]
    out += references_md(doc)
    out += ["---", "", "**免责与复核声明**", "", disclaimer(doc), ""]
    return "\n".join(out)


# ---------------------------------------------------------------- HTML

def h_val(v):
    if isinstance(v, list):
        return "；".join(h_val(i) for i in v)
    if isinstance(v, dict) and not is_field(v):
        return "；".join(f"{html.escape(label(k))}：{h_val(x)}" for k, x in v.items())
    t = tag(v)
    body = html.escape(plain(v))
    return body + (f'<span class="wb-tag">{html.escape(t)}</span>' if t else "")


def html_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "h3":
            out.append(f'<h3 class="wb-h3">{html.escape(b[1])}</h3>')
        elif kind == "p":
            out.append(f'<p class="wb-p">{h_val(b[1])}</p>')
        elif kind == "ul":
            out.append('<ul class="wb-ul">' + "".join(f"<li>{h_val(x)}</li>" for x in b[1]) + "</ul>")
        elif kind == "kv":
            rows = "".join(f"<tr><td>{html.escape(k)}</td><td>{h_val(v)}</td></tr>" for k, v in b[1])
            out.append(f'<table class="wb-tbl wb-kv"><thead><tr><th>项目</th><th>内容</th></tr></thead><tbody>{rows}</tbody></table>')
        elif kind == "table":
            head = "".join(f"<th>{html.escape(h)}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{h_val(c)}</td>" for c in row) + "</tr>" for row in b[2])
            out.append(f'<table class="wb-tbl"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>')
    return "\n".join(out)


def render_html(doc, large=False, full=False):
    secs = all_sections(doc, full)
    w = warning_text(doc)
    if plain(w) in ABSENT:
        warn = '<div class="wb-warn wb-none"><strong>警示语：</strong>说明书未载（未提及）</div>'
    else:
        warn = f'<div class="wb-warn"><strong>⚠ {WARN_LABEL[full]}：</strong>{html.escape(warn_brief(doc, full))}</div>'
    toc = ('<nav class="wb-toc" id="toc"><strong>目录</strong>'
           + "".join(f'<a href="#{sid}">{html.escape(t)}</a>' for sid, t, _ in secs)
           + '<a href="#refs">参考来源</a></nav>')
    body = "\n".join(
        f'<section id="{sid}"><h2 class="wb-h2">{html.escape(t)}</h2>\n{html_blocks(bl)}\n'
        '<p class="wb-back"><a href="#toc">↑ 返回目录</a></p></section>'
        for sid, t, bl in secs)
    refs = doc["meta"].get("references", [])
    if refs:
        items = "".join(
            f"<li>[{html.escape(r['id'])}] {html.escape(r['title'])}"
            + (f"（{html.escape(r.get('region', ''))}）" if r.get("region") else "")
            + (f' <a href="{html.escape(r["url"])}">{html.escape(r["url"])}</a>' if r.get("url") else "") + "</li>"
            for r in refs)
        ref_html = f'<section id="refs"><h2 class="wb-h2">参考来源</h2><ul class="wb-ul">{items}</ul></section>'
    else:
        ref_html = '<section id="refs"><h2 class="wb-h2">参考来源</h2><p class="wb-p">本文件未联网补充，无外部参考来源。</p></section>'
    tpl = TEMPLATE_PATH.read_text(encoding="utf-8")
    rep = {
        "__BODY_CLASS__": "wb-large" if large else "",
        "__TITLE__": html.escape(drug_title(doc)),
        "__SUBTITLE__": html.escape(subtitle(doc)),
        "__WARNING__": warn,
        "__DATASOURCE__": html.escape(doc["meta"]["data_source_statement"] + ("" if full else " " + CONCISE_NOTE)),
        "__TOC__": toc,
        "__SECTIONS__": body,
        "__REFERENCES__": ref_html + (f'<section id="fix"><h2 class="wb-h2">原件更正记录</h2><p class="wb-p">{html.escape(corrections_text(doc))}</p></section>' if corrections_text(doc) else ""),
        "__FOOTER__": "<strong>免责与复核声明：</strong>" + html.escape(disclaimer(doc)),
    }
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    return tpl


# ---------------------------------------------------------------- 速查卡

def render_card(doc):
    out = [f"# {drug_title(doc)} · 单药速查卡", "", f"> {subtitle(doc)}", "",
           "> 本卡只摘取说明书原文要点，不替代完整说明书；内容与原文不一致时以原文为准。", ""]
    out += ["## ⚠ 警示语", "", show(warning_text(doc)), ""]

    def section(title, obj, fields):
        out.extend([f"## {title}", ""])
        items = obj.get("items") if isinstance(obj, dict) else None
        if items:
            for it in items:
                parts = [f"{label(f)}：{cell_value(it[f])}" for f in fields if f in it and plain(it[f]) not in ABSENT]
                out.append("- " + ("；".join(parts) if parts else cell_value(it)))
            out.append("")
        else:
            out.extend([show(obj.get("text", "未提及")), ""])

    section(module_title(doc, "indications", "适应症"), doc["indications"], ["category", "detail", "population", "limitation"])
    section("用法用量要点", doc["dosage"],
            ["population", "route", "initial_dose", "maintenance", "frequency", "max_dose", "adjustment", "monitoring"])
    section("禁忌（全部列出）", doc["contraindications"], ["condition", "detail"])
    ar = doc["adverse_reactions"]
    out.extend(["## 严重不良反应", ""])
    if isinstance(ar.get("serious"), list):
        out.extend(f"- {show(x)}" for x in ar["serious"])
    else:
        out.append(show(ar.get("serious", "未提及")))
    out.append("")
    sp = doc["special_populations"]
    out.extend(["## 特殊人群", "", "| 人群 | 说明书原文 |", "|---|---|"])
    out.extend(f"| {label(k)} | {md_cell(v)} |" for k, v in sp.items() if k != "other")
    if corrections_text(doc):
        out.extend(["## 原件更正记录", "", corrections_text(doc), ""])
    out.extend(["", "---", "", disclaimer(doc), ""])
    return "\n".join(out)


def main():
    setup_io()
    ap = argparse.ArgumentParser(description="结构化药品说明书渲染")
    ap.add_argument("file")
    ap.add_argument("--format", choices=["md", "html", "card"], default="md")
    ap.add_argument("--large", action="store_true", help="HTML 大字版（适老化）")
    ap.add_argument("--full", action="store_true", help="完整版（含各章节原文全文）")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()
    doc = load_json(a.file)
    if a.format == "md":
        text, suffix = render_md(doc, a.full), ".md"
    elif a.format == "html":
        text, suffix = render_html(doc, a.large, a.full), (".large.html" if a.large else ".html")
    else:
        text, suffix = render_card(doc), ".card.md"
    out = Path(a.output) if a.output else Path(a.file).with_suffix(suffix)
    out.write_text(text, encoding="utf-8")
    print(f"已生成：{out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
