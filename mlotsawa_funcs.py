"""مولّد تلقائياً — مكتبة mlotsawa لـ APL.

مكتبة mlotsawa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mlotsawa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MLOTSAWA_FUNCS = {
    "ملوتساوا_ترانسلاتور_ترانسلاتور": "mlotsawa.translator.Translator",
    "ملوتساوا_ترانسلاتور_ترانسلاتور_ترانسلات": "mlotsawa.translator.Translator.translate",
    "ملوتساوا_ترانسليتيراتور_ترانسليتيراتور": "mlotsawa.transliterator.Transliterator",
    "ملوتساوا_ترانسليتيراتور_ترانسليتيراتور_ترانسليتيرات": "mlotsawa.transliterator.Transliterator.transliterate",
    "ملوتساوا_ترانسليتيراتور_ترانسليتيراتور_كونفيرت": "mlotsawa.transliterator.Transliterator.convert",
    "ملوتساوا_ترانسليتيراتور_ترانسليتيراتور_هل_تيبيتان_ونيكود": "mlotsawa.transliterator.Transliterator.is_tibetan_unicode",
}

MLOTSAWA_CONSTS = {
}

IMPORT_MODULES = ['mlotsawa', 'mlotsawa.translator', 'mlotsawa.transliterator']
IMPORT_CHECK = r"(?<![\w.])(?:mlotsawa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MLOTSAWA_HELP = [
    "# mlotsawa - مكتبة mlotsawa للغة APL",
]

_MLOTSAWA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mlotsawa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MLOTSAWA_CONSTS:
        return MLOTSAWA_CONSTS[word]
    if word in MLOTSAWA_FUNCS:
        return MLOTSAWA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MLOTSAWA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MLOTSAWA_TOKEN.sub(_mlotsawa_replace, text)
