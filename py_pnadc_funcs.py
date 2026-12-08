"""مولّد تلقائياً — مكتبة py_pnadc لـ APL.

مكتبة pnadc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pnadc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_PNADC_FUNCS = {
    "بنادك_بروسيسينج_إنشاء_فريد_مفاتيح": "pnadc.processing.create_unique_keys",
    "بنادك_بروسيسينج_تكست_إلى_باركويت": "pnadc.processing.txt_to_parquet",
    "بنادك_بيبيلين_حمّل_ميكروداتا": "pnadc.pipeline.load_microdata",
    "بنادك_دونلودس_دونلود_ميكروداتا": "pnadc.downloads.download_microdata",
    "بنادك_وتيلس_بارس_لياوت_ميتاداتا": "pnadc.utils.parse_layout_metadata",
    "بنادك_وتيلس_دونلود_ثابت_ويدث_لياوت": "pnadc.utils.download_fixed_width_layout",
    "بنادك_وتيلس_ديتيكت_ينكودينج": "pnadc.utils.detect_encoding",
    "بنادك_وتيلس_ضبط_باركويت_مسار": "pnadc.utils.set_parquet_path",
}

PY_PNADC_CONSTS = {
    "بنادك_دونلودس_FTP_BASE_URL": "pnadc.downloads.FTP_BASE_URL",
    "بنادك_كونستانتس_DOC_BASE_URL": "pnadc.constants.DOC_BASE_URL",
    "بنادك_كونستانتس_FTP_BASE_URL": "pnadc.constants.FTP_BASE_URL",
    "بنادك_كونستانتس_لياوت_ZIP_URL": "pnadc.constants.LAYOUT_ZIP_URL",
    "بنادك_كونستانتس_لياوت_فيرسيون_DATE": "pnadc.constants.LAYOUT_VERSION_DATE",
}

IMPORT_MODULES = ['pnadc', 'pnadc.constants', 'pnadc.downloads', 'pnadc.pipeline', 'pnadc.processing', 'pnadc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pnadc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_PNADC_HELP = [
    "# py_pnadc - مكتبة pnadc للغة APL",
]

_PY_PNADC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_pnadc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_PNADC_CONSTS:
        return PY_PNADC_CONSTS[word]
    if word in PY_PNADC_FUNCS:
        return PY_PNADC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_PNADC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_PNADC_TOKEN.sub(_py_pnadc_replace, text)
