"""drug-label-structurizer 公共工具：读取 JSON、取值、标注、模块定义。"""
import json
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = SKILL_DIR / "references" / "structured_drug_label.schema.json"
TERMS_PATH = SKILL_DIR / "references" / "multilingual_terms.json"
TEMPLATE_PATH = SKILL_DIR / "assets" / "label_html_template.html"

ABSENT = ("未提及", "不适用", "尚不明确")

# 多语言术语别名 -> 内部中文字面值（加载失败时退化为空表，不影响主流程）
try:
    _TERMS = json.loads(TERMS_PATH.read_text(encoding="utf-8"))
    _ALIAS = {}
    for _canon, _langs in _TERMS["terms"].items():
        for _lang, _aliases in _langs.items():
            for _a in _aliases:
                _ALIAS[_a.strip().lower()] = _canon
    DISPLAY = _TERMS.get("display_labels", {})
except Exception:  # noqa: BLE001
    _ALIAS, DISPLAY = {}, {}


def to_canonical(value):
    """把任一语言的术语说法归一化为内部中文字面值；非术语原样返回。"""
    if not isinstance(value, str):
        return value
    key = value.strip().strip("【】").lower()
    return _ALIAS.get(key, value)


def alias_count():
    return len(_ALIAS)

# (序号, JSON 键, 中文标题, 英文标题)
MODULES = [
    ("一", "product", "药品基本信息", "Basic Information"),
    ("二", "indications", "适应症", "Indications"),
    ("三", "dosage", "用法用量", "Dosage & Administration"),
    ("四", "pharmacology_toxicology", "药理毒理", "Pharmacology & Toxicology"),
    ("五", "pharmacokinetics", "药代动力学", "Pharmacokinetics"),
    ("六", "clinical_trials", "临床试验", "Clinical Trials"),
    ("七", "drug_interactions", "药物相互作用", "Drug Interactions"),
    ("八", "adverse_reactions", "不良反应", "Adverse Reactions"),
    ("九", "contraindications", "禁忌", "Contraindications"),
    ("十", "precautions", "注意事项", "Precautions"),
    ("十一", "special_populations", "特殊人群用药", "Special Populations"),
    ("十二", "overdosage", "药物过量", "Overdosage"),
]

FIELD_LABELS = {
    "generic_name": "通用名称", "trade_name": "商品名称", "english_name": "英文名称", "pinyin": "汉语拼音",
    "composition": "成份", "active_ingredients": "活性成分", "excipients": "辅料", "tcm_formula": "处方组成",
    "name": "名称", "chem_name": "化学名称", "formula": "分子式", "molecular_weight": "分子量", "amount": "含量",
    "dosage_form": "剂型", "appearance": "性状", "strengths": "规格", "storage": "贮藏", "packaging": "包装",
    "shelf_life": "有效期", "standard": "执行标准", "approval_number": "批准文号", "mah": "上市许可持有人",
    "manufacturer": "生产企业", "atc": "ATC 编码", "nhsa_code": "医保编码", "drug_standard_code": "药品本位码",
    "spl_boxed_warning": "境外 Boxed Warning",
    "id": "编号", "category": "类别", "detail": "详述", "population": "人群", "limitation": "限制",
    "indication_ref": "对应适应症", "route": "给药途径", "strength_ref": "规格", "initial_dose": "起始剂量",
    "maintenance": "维持剂量", "frequency": "频次", "max_dose": "最大剂量", "duration": "疗程",
    "adjustment": "剂量调整", "renal": "肾功能", "hepatic": "肝功能", "other": "其他",
    "monitoring": "监测", "administration_notes": "给药说明",
    "pharmacology": "药理作用", "toxicology": "毒理研究",
    "absorption": "吸收", "distribution": "分布", "metabolism": "代谢", "excretion": "排泄",
    "special_populations": "特殊人群", "design": "设计", "endpoints": "终点", "results": "结果",
    "agent": "合用药物/食物", "effect": "影响类型", "mechanism": "机制", "advice": "说明书建议", "severity": "强度分级",
    "clinical": "临床试验中的不良反应", "by_frequency": "按频次", "soc": "系统器官分类", "reaction": "不良反应",
    "incidence": "发生率", "serious": "严重不良反应", "post_marketing": "上市后经验",
    "condition": "禁忌情形", "drug_abuse_dependence": "药物滥用和药物依赖",
    "pregnancy_lactation": "孕妇及哺乳期妇女用药", "pediatric": "儿童用药", "geriatric": "老年用药",
    "renal_impairment": "肾功能损害", "hepatic_impairment": "肝功能损害",
    "symptoms": "症状", "management": "处理", "items": "条目",
}


def setup_io():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def label(key):
    return FIELD_LABELS.get(key, key)


def is_field(x):
    return isinstance(x, dict) and "value" in x and "source_type" in x


def plain(x):
    """不带标注的取值。"""
    if x is None:
        return "未提及"
    if is_field(x):
        return str(x["value"])
    if isinstance(x, list):
        return "；".join(plain(i) for i in x)
    return str(x)


def tag(x):
    """字段对象的出处标注文字；原文字符串返回空串。"""
    if not is_field(x):
        return ""
    parts = []
    st = x.get("source_type")
    if st == "联网补充":
        parts.append(f"【联网补充】[{x.get('ref_id', '?')}]")
    elif st == "监管差异":
        parts.append(f"【监管差异·{x.get('region', '?')}】[{x.get('ref_id', '?')}]")
    if x.get("ocr_uncertain"):
        parts.append("（OCR 识别待核）")
    return " ".join(parts)


def show(x):
    """带标注的展示文字。"""
    if isinstance(x, list):
        return "；".join(show(i) for i in x)
    t = tag(x)
    p = plain(x)
    return f"{p} {t}" if t else p


def walk(obj, path="$"):
    """遍历所有文本叶子（字符串与字段对象），产出 (路径, 值)。"""
    if is_field(obj) or isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


def drug_title(doc):
    p = doc.get("product", {})
    g = plain(p.get("generic_name"))
    t = plain(p.get("trade_name"))
    if t and t not in ABSENT:
        return f"{g}（{t}）"
    return g


def module_title(doc, key, default_zh):
    if key == "indications":
        h = doc.get("indications", {}).get("heading")
        if h in ("适应症", "功能主治"):
            return h
    return default_zh


def date_text(x):
    if isinstance(x, list):
        return "、".join(x)
    return x or "未提及"


def disclaimer(doc):
    p = doc.get("product", {})
    m = doc.get("meta", {})
    basis = "《{}说明书》（商品名：{}；上市许可持有人：{}；批准文号：{}）".format(
        plain(p.get("generic_name")), plain(p.get("trade_name")), plain(p.get("mah")), plain(p.get("approval_number")))
    if m.get("web_supplemented"):
        src = "除标注【联网补充】/【监管差异】并列明参考来源的内容外，其余均取自该说明书原文"
    else:
        src = "本文件内容严格取自该说明书原文，未联网补充，未引入任何外部来源"
    return (f"整理依据：{basis}。{src}。本文件仅供信息整理与学习参考，不构成任何诊疗建议，"
            "具体用药请遵说明书及医师/药师的专业判断。AI 整理结果须经具备资质的医药专业人员复核后方可使用。"
            f"当前复核状态：{m.get('review', {}).get('status', '待复核')}。")
