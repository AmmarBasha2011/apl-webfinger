"""مولّد تلقائياً — مكتبة webfinger لـ APL.

مكتبة webfinger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webfinger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBFINGER_FUNCS = {
    "ويبفينجير_فينجير": "webfinger.finger",
    "ويبفينجير_ويب_فينجير_استثناء": "webfinger.WebFingerException",
    "ويبفينجير_ويب_فينجير_ريسبونس": "webfinger.WebFingerResponse",
    "ويبفينجير_ويب_فينجير_ريسبونس_ريل": "webfinger.WebFingerResponse.rel",
    "ويبفينجير_ويب_فينجير_كلينت": "webfinger.WebFingerClient",
    "ويبفينجير_ويب_فينجير_كلينت_فينجير": "webfinger.WebFingerClient.finger",
}

WEBFINGER_CONSTS = {
    "ويبفينجير_ويبفينجير_TYPE": "webfinger.WEBFINGER_TYPE",
}

IMPORT_MODULES = ['webfinger']
IMPORT_CHECK = r"(?<![\w.])(?:webfinger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBFINGER_HELP = [
    "# webfinger - مكتبة webfinger للغة APL",
]

_WEBFINGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webfinger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBFINGER_CONSTS:
        return WEBFINGER_CONSTS[word]
    if word in WEBFINGER_FUNCS:
        return WEBFINGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBFINGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBFINGER_TOKEN.sub(_webfinger_replace, text)
