"""مولّد تلقائياً — مكتبة kadet لـ APL.

مكتبة kadet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kadet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KADET_FUNCS = {
    "كاديت_أساس_موديل": "kadet.BaseModel",
    "كاديت_أساس_موديل_فرّغ": "kadet.BaseModel.dump",
    "كاديت_أساس_وبج": "kadet.BaseObj",
    "كاديت_أساس_وبج_بودي": "kadet.BaseObj.body",
    "كاديت_أساس_وبج_جديد": "kadet.BaseObj.new",
    "كاديت_أساس_وبج_جديد_ويث": "kadet.BaseObj.new_with",
    "كاديت_أساس_وبج_روت_ملف": "kadet.BaseObj.root_file",
    "كاديت_أساس_وبج_شا_256": "kadet.BaseObj.sha256",
    "كاديت_أساس_وبج_فروم_جسون": "kadet.BaseObj.from_json",
    "كاديت_أساس_وبج_فروم_قاموس": "kadet.BaseObj.from_dict",
    "كاديت_أساس_وبج_فروم_يامل": "kadet.BaseObj.from_yaml",
    "كاديت_أساس_وبج_فروم_يامل_مولتيدوك": "kadet.BaseObj.from_yaml_multidoc",
    "كاديت_أساس_وبج_فرّغ": "kadet.BaseObj.dump",
    "كاديت_أساس_وبج_نيد": "kadet.BaseObj.need",
    "كاديت_أساس_وبج_وبتيونال": "kadet.BaseObj.optional",
    "كاديت_قاموس": "kadet.Dict",
    "كاديت_قاموس_فرّغ": "kadet.Dict.dump",
}

KADET_CONSTS = {
}

IMPORT_MODULES = ['kadet']
IMPORT_CHECK = r"(?<![\w.])(?:kadet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KADET_HELP = [
    "# kadet - مكتبة kadet للغة APL",
]

_KADET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kadet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KADET_CONSTS:
        return KADET_CONSTS[word]
    if word in KADET_FUNCS:
        return KADET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KADET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KADET_TOKEN.sub(_kadet_replace, text)
