"""مولّد تلقائياً — مكتبة abi3info لـ APL.

مكتبة abi3info للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abi3info، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABI3INFO_FUNCS = {
    "ابي_3_معلومات_موديلس_بارتيال_ستروكت": "abi3info.models.PartialStruct",
    "ابي_3_معلومات_موديلس_بي_فيرسيون": "abi3info.models.PyVersion",
    "ابي_3_معلومات_موديلس_بي_فيرسيون_بارس_بيثون_تاج": "abi3info.models.PyVersion.parse_python_tag",
    "ابي_3_معلومات_موديلس_بي_فيرسيون_بارس_دوتيد": "abi3info.models.PyVersion.parse_dotted",
    "ابي_3_معلومات_موديلس_بي_فيرسيون_ديكود_فيرسيون": "abi3info.models.PyVersion.decode_version",
    "ابي_3_معلومات_موديلس_بيانات": "abi3info.models.Data",
    "ابي_3_معلومات_موديلس_تيبيديف": "abi3info.models.Typedef",
    "ابي_3_معلومات_موديلس_سيمبول": "abi3info.models.Symbol",
    "ابي_3_معلومات_موديلس_فول_ستروكت": "abi3info.models.FullStruct",
    "ابي_3_معلومات_موديلس_فونكتيون": "abi3info.models.Function",
    "ابي_3_معلومات_موديلس_فيتور_ماكرو": "abi3info.models.FeatureMacro",
    "ابي_3_معلومات_موديلس_ماكرو": "abi3info.models.Macro",
    "ابي_3_معلومات_موديلس_وباكوي_ستروكت": "abi3info.models.OpaqueStruct",
}

ABI3INFO_CONSTS = {
}

IMPORT_MODULES = ['abi3info', 'abi3info.models']
IMPORT_CHECK = r"(?<![\w.])(?:abi3info)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABI3INFO_HELP = [
    "# abi3info - مكتبة abi3info للغة APL",
]

_ABI3INFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abi3info_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABI3INFO_CONSTS:
        return ABI3INFO_CONSTS[word]
    if word in ABI3INFO_FUNCS:
        return ABI3INFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABI3INFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABI3INFO_TOKEN.sub(_abi3info_replace, text)
