"""مولّد تلقائياً — مكتبة py3langid لـ APL.

مكتبة py3langid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py3langid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3LANGID_FUNCS = {
    "بي_3_لانجيد_سيرفير_ابليكاتيون": "py3langid.server.application",
    "بي_3_لانجيد_لانجيد_ديكود_تريميد": "py3langid.langid.decode_trimmed",
    "بي_3_لانجيد_لانجيد_رانك": "py3langid.langid.rank",
    "بي_3_لانجيد_لانجيد_ضبط_لانجواجيس": "py3langid.langid.set_languages",
    "بي_3_لانجيد_لانجيد_فيسيت_كاونتس": "py3langid.langid.visit_counts",
    "بي_3_لانجيد_لانجيد_كلاسيفي": "py3langid.langid.classify",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير": "py3langid.langid.LanguageIdentifier",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير_رانك": "py3langid.langid.LanguageIdentifier.rank",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير_ضبط_لانجواجيس": "py3langid.langid.LanguageIdentifier.set_languages",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديل_ملف": "py3langid.langid.LanguageIdentifier.from_model_file",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير_فروم_موديلباث": "py3langid.langid.LanguageIdentifier.from_modelpath",
    "بي_3_لانجيد_لانجيد_لانجواج_يدينتيفير_كلاسيفي": "py3langid.langid.LanguageIdentifier.classify",
    "بي_3_لانجيد_لانجيد_مين": "py3langid.langid.main",
    "بي_3_لانجيد_موديليو_حمّل_موديل": "py3langid.modelio.load_model",
    "بي_3_لانجيد_موديليو_ساف_موديل": "py3langid.modelio.save_model",
    "بي_3_لانجيد_موديليو_يكسباند_نيكستموف": "py3langid.modelio.expand_nextmove",
}

PY3LANGID_CONSTS = {
    "بي_3_لانجيد_لانجيد_MODEL_FILE": "py3langid.langid.MODEL_FILE",
    "بي_3_لانجيد_لانجيد_RAW_FLOOR": "py3langid.langid.RAW_FLOOR",
}

IMPORT_MODULES = ['py3langid', 'py3langid.langid', 'py3langid.modelio', 'py3langid.server']
IMPORT_CHECK = r"(?<![\w.])(?:py3langid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3LANGID_HELP = [
    "# py3langid - مكتبة py3langid للغة APL",
]

_PY3LANGID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3langid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3LANGID_CONSTS:
        return PY3LANGID_CONSTS[word]
    if word in PY3LANGID_FUNCS:
        return PY3LANGID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3LANGID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3LANGID_TOKEN.sub(_py3langid_replace, text)
