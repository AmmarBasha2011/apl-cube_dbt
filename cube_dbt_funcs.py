"""مولّد تلقائياً — مكتبة cube_dbt لـ APL.

مكتبة cube_dbt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cube_dbt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUBE_DBT_FUNCS = {
    "كوب_دبت_دبت_دبت": "cube_dbt.dbt.Dbt",
    "كوب_دبت_دبت_دبت_صفّي": "cube_dbt.dbt.Dbt.filter",
    "كوب_دبت_دبت_دبت_فروم_ملف": "cube_dbt.dbt.Dbt.from_file",
    "كوب_دبت_دبت_دبت_فروم_ورل": "cube_dbt.dbt.Dbt.from_url",
    "كوب_دبت_دبت_دبت_موديل": "cube_dbt.dbt.Dbt.model",
    "كوب_دبت_فرّغ_دومبير": "cube_dbt.dump.Dumper",
    "كوب_دبت_فرّغ_دومبير_ينكريس_يندينت": "cube_dbt.dump.Dumper.increase_indent",
    "كوب_دبت_فرّغ_ساف_نص": "cube_dbt.dump.SafeString",
    "كوب_دبت_فرّغ_فرّغ": "cube_dbt.dump.dump",
    "كوب_دبت_فرّغ_يندينت_نص": "cube_dbt.dump.indent_string",
    "كوب_دبت_كولومن_كولومن": "cube_dbt.column.Column",
    "كوب_دبت_كولومن_كولومن_اس_ديمينسيون": "cube_dbt.column.Column.as_dimension",
    "كوب_دبت_موديل_موديل": "cube_dbt.model.Model",
    "كوب_دبت_موديل_موديل_اس_ديمينسيونس": "cube_dbt.model.Model.as_dimensions",
    "كوب_دبت_موديل_موديل_اس_كوب": "cube_dbt.model.Model.as_cube",
    "كوب_دبت_موديل_موديل_كولومن": "cube_dbt.model.Model.column",
}

CUBE_DBT_CONSTS = {
}

IMPORT_MODULES = ['cube_dbt', 'cube_dbt.column', 'cube_dbt.dbt', 'cube_dbt.dump', 'cube_dbt.model']
IMPORT_CHECK = r"(?<![\w.])(?:cube_dbt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUBE_DBT_HELP = [
    "# cube_dbt - مكتبة cube_dbt للغة APL",
]

_CUBE_DBT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cube_dbt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUBE_DBT_CONSTS:
        return CUBE_DBT_CONSTS[word]
    if word in CUBE_DBT_FUNCS:
        return CUBE_DBT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUBE_DBT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUBE_DBT_TOKEN.sub(_cube_dbt_replace, text)
