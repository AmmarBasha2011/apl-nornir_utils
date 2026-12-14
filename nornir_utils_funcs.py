"""مولّد تلقائياً — مكتبة nornir_utils لـ APL.

مكتبة nornir_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nornir_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NORNIR_UTILS_FUNCS = {
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة": "nornir_utils.plugins.processors.print_result.PrintResult",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_تاسك_ستارتيد": "nornir_utils.plugins.processors.print_result.PrintResult.task_started",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_تاسك_كومبليتيد": "nornir_utils.plugins.processors.print_result.PrintResult.task_completed",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_تاسك_ينستانك_ستارتيد": "nornir_utils.plugins.processors.print_result.PrintResult.task_instance_started",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_تاسك_ينستانك_كومبليتيد": "nornir_utils.plugins.processors.print_result.PrintResult.task_instance_completed",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_سوبتاسك_ينستانك_ستارتيد": "nornir_utils.plugins.processors.print_result.PrintResult.subtask_instance_started",
    "نورنير_وتيلس_بلوجينس_بروسيسورس_برينت_نتيجة_برينت_نتيجة_سوبتاسك_ينستانك_كومبليتيد": "nornir_utils.plugins.processors.print_result.PrintResult.subtask_instance_completed",
    "نورنير_وتيلس_بلوجينس_ينفينتوري_ترانسفورم_فونكتيونس_حمّل_كريدينتيالس": "nornir_utils.plugins.inventory.transform_functions.load_credentials",
    "نورنير_وتيلس_بلوجينس_ينفينتوري_يامل_ينفينتوري_YAML_ينفينتوري": "nornir_utils.plugins.inventory.yaml_inventory.YAMLInventory",
    "نورنير_وتيلس_بلوجينس_ينفينتوري_يامل_ينفينتوري_YAML_ينفينتوري_حمّل": "nornir_utils.plugins.inventory.yaml_inventory.YAMLInventory.load",
}

NORNIR_UTILS_CONSTS = {
}

IMPORT_MODULES = ['nornir_utils', 'nornir_utils.plugins.functions.print_result', 'nornir_utils.plugins.inventory.transform_functions', 'nornir_utils.plugins.inventory.yaml_inventory', 'nornir_utils.plugins.processors.print_result', 'nornir_utils.plugins.tasks.data.echo_data', 'nornir_utils.plugins.tasks.data.load_json', 'nornir_utils.plugins.tasks.data.load_yaml', 'nornir_utils.plugins.tasks.files.write_file', 'nornir_utils.plugins.tasks.networking.tcp_ping']
IMPORT_CHECK = r"(?<![\w.])(?:nornir_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NORNIR_UTILS_HELP = [
    "# nornir_utils - مكتبة nornir_utils للغة APL",
]

_NORNIR_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nornir_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NORNIR_UTILS_CONSTS:
        return NORNIR_UTILS_CONSTS[word]
    if word in NORNIR_UTILS_FUNCS:
        return NORNIR_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NORNIR_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NORNIR_UTILS_TOKEN.sub(_nornir_utils_replace, text)
