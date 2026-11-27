"""多药横向对比表：把 2 份及以上结构化 JSON 按核心参数并排列出。

用法：
    python compare.py a.json b.json [c.json ...] [-o compare.md]

对比表只并列各说明书原文，不做优劣判断、不给出推荐或结论。
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_common import date_text, drug_title, load_json, plain, setup_io, show  # noqa: E402


def _text(doc, *keys):
    cur = doc
    for k in keys:
        if not isinstance(cur, dict) or k not in cur:
            return "未提及"
        cur = cur[k]
    return show(cur)


ROWS = [
    ("通用名称", lambda d: _text(d, "product", "generic_name")),
    ("商品名称", lambda d: _text(d, "product", "trade_name")),
    ("剂型", lambda d: _text(d, "product", "dosage_form")),
    ("规格", lambda d: _text(d, "product", "strengths")),
    ("上市许可持有人", lambda d: _text(d, "product", "mah")),
    ("核准/修改日期", lambda d: f"{d['meta'].get('approval_date', '未提及')} / {date_text(d['meta'].get('revision_dates'))}"),
    ("警示语", lambda d: _text(d, "warnings", "text")),
    ("适应症/功能主治", lambda d: _text(d, "indications", "text")),
    ("用法用量", lambda d: _text(d, "dosage", "text")),
    ("禁忌", lambda d: _text(d, "contraindications", "text")),
    ("严重不良反应", lambda d: _text(d, "adverse_reactions", "serious")),
    ("不良反应（原文）", lambda d: _text(d, "adverse_reactions", "text")),
    ("药物相互作用", lambda d: _text(d, "drug_interactions", "text")),
    ("孕妇及哺乳期", lambda d: _text(d, "special_populations", "pregnancy_lactation")),
    ("儿童用药", lambda d: _text(d, "special_populations", "pediatric")),
    ("老年用药", lambda d: _text(d, "special_populations", "geriatric")),
    ("肾功能损害", lambda d: _text(d, "special_populations", "renal_impairment")),
    ("肝功能损害", lambda d: _text(d, "special_populations", "hepatic_impairment")),
    ("复核状态", lambda d: d["meta"].get("review", {}).get("status", "待复核")),
]


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", "<br>")


def render(docs, names):
    heads = [drug_title(d) for d in docs]
    out = ["# 多药说明书横向对比表", "",
           "> 本表仅逐项并列各药品说明书原文，**不构成疗效、安全性的优劣比较，也不构成用药推荐**。"
           "不同说明书的撰写口径、核准时间不同，不能直接据此得出比较结论。", "",
           "| 项目 | " + " | ".join(cell(h) for h in heads) + " |",
           "|---|" + "---|" * len(docs)]
    for title, fn in ROWS:
        out.append(f"| {title} | " + " | ".join(cell(fn(d)) for d in docs) + " |")
    out += ["", "## 数据来源", ""]
    for d, n in zip(docs, names):
        out.append(f"- {cell(drug_title(d))}：{d['meta'].get('source_file')}（JSON：{n}）。{d['meta'].get('data_source_statement')}")
    out += ["", "---", "",
            "本对比表仅供信息整理与学习参考，不构成任何诊疗建议，不得用于药品推广或比较宣传。"
            "具体用药请遵说明书及医师/药师的专业判断。AI 整理结果须经具备资质的医药专业人员复核后方可使用。", ""]
    return "\n".join(out)


def main():
    setup_io()
    ap = argparse.ArgumentParser(description="多药说明书横向对比表")
    ap.add_argument("files", nargs="+")
    ap.add_argument("-o", "--output", default="compare.md")
    a = ap.parse_args()
    if len(a.files) < 2:
        print("至少需要 2 份 JSON", file=sys.stderr)
        return 2
    docs = [load_json(f) for f in a.files]
    pending = [plain(drug_title(d)) for d in docs if d["meta"].get("review", {}).get("status") != "已复核"]
    Path(a.output).write_text(render(docs, [Path(f).name for f in a.files]), encoding="utf-8")
    print(f"已生成：{a.output}")
    if pending:
        print("提示：以下药品尚未经人工复核：" + "、".join(pending))
    return 0


if __name__ == "__main__":
    sys.exit(main())
