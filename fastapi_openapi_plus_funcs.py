"""مولّد تلقائياً — مكتبة fastapi_openapi_plus لـ APL.

مكتبة fastapi_openapi_plus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_openapi_plus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_OPENAPI_PLUS_FUNCS = {
    "فاستابي_وبينابي_زائد_بارامس_بودي_بارام": "fastapi_openapi_plus.params.body_param",
    "فاستابي_وبينابي_زائد_بارامس_كويري_بارام": "fastapi_openapi_plus.params.query_param",
    "فاستابي_وبينابي_زائد_بارامس_مسار_بارام": "fastapi_openapi_plus.params.path_param",
    "فاستابي_وبينابي_زائد_تيبيد_هيلبيرس_كويري_صحيح": "fastapi_openapi_plus.typed_helpers.query_int",
    "فاستابي_وبينابي_زائد_تيبيد_هيلبيرس_كويري_منطقي": "fastapi_openapi_plus.typed_helpers.query_bool",
    "فاستابي_وبينابي_زائد_تيبيد_هيلبيرس_كويري_ويد": "fastapi_openapi_plus.typed_helpers.query_uuid",
    "فاستابي_وبينابي_زائد_تيبيد_هيلبيرس_مسار_ويد": "fastapi_openapi_plus.typed_helpers.path_uuid",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس": "fastapi_openapi_plus.generators.ExampleGenerators",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس_جينيرات_فور_افتراضي": "fastapi_openapi_plus.generators.ExampleGenerators.generate_for_default",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس_جينيرات_فور_نوع": "fastapi_openapi_plus.generators.ExampleGenerators.generate_for_type",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس_ريجيستير": "fastapi_openapi_plus.generators.ExampleGenerators.register",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس_ريسيت": "fastapi_openapi_plus.generators.ExampleGenerators.reset",
    "فاستابي_وبينابي_زائد_جينيراتورس_يكسامبل_جينيراتورس_ونريجيستير": "fastapi_openapi_plus.generators.ExampleGenerators.unregister",
    "فاستابي_وبينابي_زائد_فاليداتورس_فاليدات_عند_ستارتوب": "fastapi_openapi_plus.validators.validate_on_startup",
    "فاستابي_وبينابي_زائد_فيلدس_فيلد": "fastapi_openapi_plus.fields.field",
    "فاستابي_وبينابي_زائد_يكسامبليس_أضف_يكسامبل_إلى_موديل": "fastapi_openapi_plus.examples.add_example_to_model",
}

FASTAPI_OPENAPI_PLUS_CONSTS = {
}

IMPORT_MODULES = ['fastapi_openapi_plus', 'fastapi_openapi_plus.examples', 'fastapi_openapi_plus.fields', 'fastapi_openapi_plus.generators', 'fastapi_openapi_plus.params', 'fastapi_openapi_plus.typed_helpers', 'fastapi_openapi_plus.validators']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_openapi_plus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_OPENAPI_PLUS_HELP = [
    "# fastapi_openapi_plus - مكتبة fastapi_openapi_plus للغة APL",
]

_FASTAPI_OPENAPI_PLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_openapi_plus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_OPENAPI_PLUS_CONSTS:
        return FASTAPI_OPENAPI_PLUS_CONSTS[word]
    if word in FASTAPI_OPENAPI_PLUS_FUNCS:
        return FASTAPI_OPENAPI_PLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_OPENAPI_PLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_OPENAPI_PLUS_TOKEN.sub(_fastapi_openapi_plus_replace, text)
