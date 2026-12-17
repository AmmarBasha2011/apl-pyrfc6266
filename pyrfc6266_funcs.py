"""مولّد تلقائياً — مكتبة pyrfc6266 لـ APL.

مكتبة pyrfc6266 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyrfc6266، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRFC6266_FUNCS = {
    "بيرفك_6266_بارس": "pyrfc6266.parse",
    "بيرفك_6266_بارس_فيلينام": "pyrfc6266.parse_filename",
    "بيرفك_6266_ريكويستس_ريسبونس_إلى_فيلينام": "pyrfc6266.requests_response_to_filename",
    "بيرفك_6266_سيكور_فيلينام": "pyrfc6266.secure_filename",
    "بيرفك_6266_كونتينت_ديسبوسيتيون": "pyrfc6266.ContentDisposition",
}

PYRFC6266_CONSTS = {
}

IMPORT_MODULES = ['pyrfc6266']
IMPORT_CHECK = r"(?<![\w.])(?:pyrfc6266)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRFC6266_HELP = [
    "# pyrfc6266 - مكتبة pyrfc6266 للغة APL",
]

_PYRFC6266_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyrfc6266_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRFC6266_CONSTS:
        return PYRFC6266_CONSTS[word]
    if word in PYRFC6266_FUNCS:
        return PYRFC6266_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRFC6266_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRFC6266_TOKEN.sub(_pyrfc6266_replace, text)
