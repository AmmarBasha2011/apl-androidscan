"""مولّد تلقائياً — مكتبة androidscan لـ APL.

مكتبة androidscan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية androidscan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANDROIDSCAN_FUNCS = {
    "اندرويدسكان_كلي_اندرويد_سيكوريتي_سكانير": "androidscan.cli.AndroidSecurityScanner",
    "اندرويدسكان_كلي_اندرويد_سيكوريتي_سكانير_جينيرات_ريبورت": "androidscan.cli.AndroidSecurityScanner.generate_report",
    "اندرويدسكان_كلي_اندرويد_سيكوريتي_سكانير_ساف_ريبورت": "androidscan.cli.AndroidSecurityScanner.save_report",
    "اندرويدسكان_كلي_اندرويد_سيكوريتي_سكانير_سكان_ديريكتوري": "androidscan.cli.AndroidSecurityScanner.scan_directory",
    "اندرويدسكان_كلي_اندرويد_سيكوريتي_سكانير_سكان_ملف": "androidscan.cli.AndroidSecurityScanner.scan_file",
    "اندرويدسكان_كلي_ريسك_ليفيل": "androidscan.cli.RiskLevel",
    "اندرويدسكان_كلي_سيكوريتي_فيندينج": "androidscan.cli.SecurityFinding",
    "اندرويدسكان_كلي_مين": "androidscan.cli.main",
}

ANDROIDSCAN_CONSTS = {
}

IMPORT_MODULES = ['androidscan', 'androidscan.cli']
IMPORT_CHECK = r"(?<![\w.])(?:androidscan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANDROIDSCAN_HELP = [
    "# androidscan - مكتبة androidscan للغة APL",
]

_ANDROIDSCAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _androidscan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANDROIDSCAN_CONSTS:
        return ANDROIDSCAN_CONSTS[word]
    if word in ANDROIDSCAN_FUNCS:
        return ANDROIDSCAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANDROIDSCAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANDROIDSCAN_TOKEN.sub(_androidscan_replace, text)
