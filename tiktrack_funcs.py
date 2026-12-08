"""مولّد تلقائياً — مكتبة tiktrack لـ APL.

مكتبة tiktrack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiktrack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIKTRACK_FUNCS = {
    "تيكتراك_كور_إنشاء_وقت_بي_تشارت": "tiktrack.core.create_time_pie_chart",
    "تيكتراك_كور_اوتو_جينيرات_ريبورت": "tiktrack.core.auto_generate_report",
    "تيكتراك_كور_تيميد_ستاج": "tiktrack.core.timed_stage",
    "تيكتراك_كور_جينيرات_بيرفورمانك_ريبورت": "tiktrack.core.generate_performance_report",
    "تيكتراك_كور_ضبط_افتراضي_اوتبوت_دير": "tiktrack.core.set_default_output_dir",
    "تيكتراك_كور_ضبط_تشينيس_فونت": "tiktrack.core.set_chinese_font",
}

TIKTRACK_CONSTS = {
}

IMPORT_MODULES = ['tiktrack', 'tiktrack.core']
IMPORT_CHECK = r"(?<![\w.])(?:tiktrack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIKTRACK_HELP = [
    "# tiktrack - مكتبة tiktrack للغة APL",
]

_TIKTRACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiktrack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIKTRACK_CONSTS:
        return TIKTRACK_CONSTS[word]
    if word in TIKTRACK_FUNCS:
        return TIKTRACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIKTRACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIKTRACK_TOKEN.sub(_tiktrack_replace, text)
