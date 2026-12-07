"""مولّد تلقائياً — مكتبة nestedtext لـ APL.

مكتبة nestedtext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nestedtext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NESTEDTEXT_FUNCS = {
    "نيستيدتيكست_نيستيدتيكست_أسطر": "nestedtext.nestedtext.Lines",
    "نيستيدتيكست_نيستيدتيكست_أسطر_اقرأ_أسطر": "nestedtext.nestedtext.Lines.read_lines",
    "نيستيدتيكست_نيستيدتيكست_أسطر_جلب_التالي": "nestedtext.nestedtext.Lines.get_next",
    "نيستيدتيكست_نيستيدتيكست_أسطر_ديبث_من_التالي": "nestedtext.nestedtext.Lines.depth_of_next",
    "نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_ليفيل": "nestedtext.nestedtext.Lines.still_within_level",
    "نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_مفتاح": "nestedtext.nestedtext.Lines.still_within_key",
    "نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_نص": "nestedtext.nestedtext.Lines.still_within_string",
    "نيستيدتيكست_نيستيدتيكست_أسطر_نوع_من_التالي": "nestedtext.nestedtext.Lines.type_of_next",
    "نيستيدتيكست_نيستيدتيكست_أسطر_يندينتاتيون_خطأ": "nestedtext.nestedtext.Lines.indentation_error",
    "نيستيدتيكست_نيستيدتيكست_أضف_بريفيكس": "nestedtext.nestedtext.add_prefix",
    "نيستيدتيكست_نيستيدتيكست_أضف_ليدير": "nestedtext.nestedtext.add_leader",
    "نيستيدتيكست_نيستيدتيكست_اربط_مفاتيح": "nestedtext.nestedtext.join_keys",
    "نيستيدتيكست_نيستيدتيكست_جرو": "nestedtext.nestedtext.grow",
    "نيستيدتيكست_نيستيدتيكست_جلب_أسطر_فروم_مفاتيح": "nestedtext.nestedtext.get_lines_from_keys",
    "نيستيدتيكست_نيستيدتيكست_جلب_سطر_أرقام": "nestedtext.nestedtext.get_line_numbers",
    "نيستيدتيكست_نيستيدتيكست_جلب_قيمة": "nestedtext.nestedtext.get_value",
    "نيستيدتيكست_نيستيدتيكست_جلب_قيمة_فروم_مفاتيح": "nestedtext.nestedtext.get_value_from_keys",
    "نيستيدتيكست_نيستيدتيكست_جلب_لوكاتيون": "nestedtext.nestedtext.get_location",
    "نيستيدتيكست_نيستيدتيكست_جلب_مفاتيح": "nestedtext.nestedtext.get_keys",
    "نيستيدتيكست_نيستيدتيكست_جلب_وريجينال_مفاتيح": "nestedtext.nestedtext.get_original_keys",
    "نيستيدتيكست_نيستيدتيكست_حمّل": "nestedtext.nestedtext.load",
    "نيستيدتيكست_نيستيدتيكست_دومبس": "nestedtext.nestedtext.dumps",
    "نيستيدتيكست_نيستيدتيكست_ريبورت": "nestedtext.nestedtext.report",
    "نيستيدتيكست_نيستيدتيكست_فرّغ": "nestedtext.nestedtext.dump",
    "نيستيدتيكست_نيستيدتيكست_كونفيرت_سطر_تيرميناتورس": "nestedtext.nestedtext.convert_line_terminators",
    "نيستيدتيكست_نيستيدتيكست_لودس": "nestedtext.nestedtext.loads",
    "نيستيدتيكست_نيستيدتيكست_لوكاتيون": "nestedtext.nestedtext.Location",
    "نيستيدتيكست_نيستيدتيكست_لوكاتيون_اس_سطر": "nestedtext.nestedtext.Location.as_line",
    "نيستيدتيكست_نيستيدتيكست_لوكاتيون_اس_صف": "nestedtext.nestedtext.Location.as_tuple",
    "نيستيدتيكست_نيستيدتيكست_لوكاتيون_جلب_سطر_أرقام": "nestedtext.nestedtext.Location.get_line_numbers",
    "نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي": "nestedtext.nestedtext.KeyPolicy",
    "نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي_بروسيس_دوبليكات": "nestedtext.nestedtext.KeyPolicy.process_duplicate",
    "نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي_ضبط_بوليسي": "nestedtext.nestedtext.KeyPolicy.set_policy",
    "نيستيدتيكست_نيستيدتيكست_نوت_سويتابل_فور_ينلين": "nestedtext.nestedtext.NotSuitableForInline",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_خطأ": "nestedtext.nestedtext.NestedTextError",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير": "nestedtext.nestedtext.NestedTextDumper",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_تشيك_فور_سيكليك_ريفيرينك": "nestedtext.nestedtext.NestedTextDumper.check_for_cyclic_reference",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_قاموس_عنصر": "nestedtext.nestedtext.NestedTextDumper.render_dict_item",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_قيمة": "nestedtext.nestedtext.NestedTextDumper.render_value",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_مفتاح": "nestedtext.nestedtext.NestedTextDumper.render_key",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_سكالار": "nestedtext.nestedtext.NestedTextDumper.render_inline_scalar",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قائمة": "nestedtext.nestedtext.NestedTextDumper.render_inline_list",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قاموس": "nestedtext.nestedtext.NestedTextDumper.render_inline_dict",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قيمة": "nestedtext.nestedtext.NestedTextDumper.render_inline_value",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_طبّق_مفتاح": "nestedtext.nestedtext.NestedTextDumper.map_key",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_كونفيرت": "nestedtext.nestedtext.NestedTextDumper.convert",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_لودير": "nestedtext.nestedtext.NestedTextLoader",
    "نيستيدتيكست_نيستيدتيكست_نيستيد_نص_لودير_جلب_ديكوديد": "nestedtext.nestedtext.NestedTextLoader.get_decoded",
    "نيستيدتيكست_نيستيدتيكست_ونريكوجنيزيد_سطر": "nestedtext.nestedtext.unrecognized_line",
    "نيستيدتيكست_نيستيدتيكست_ينلين": "nestedtext.nestedtext.Inline",
    "نيستيدتيكست_نيستيدتيكست_ينلين_أضف_مفتاح_لوكاتيون": "nestedtext.nestedtext.Inline.add_key_location",
    "نيستيدتيكست_نيستيدتيكست_ينلين_ادجوست_فهرس": "nestedtext.nestedtext.Inline.adjust_index",
    "نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قائمة": "nestedtext.nestedtext.Inline.parse_inline_list",
    "نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قاموس": "nestedtext.nestedtext.Inline.parse_inline_dict",
    "نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قاموس_عنصر": "nestedtext.nestedtext.Inline.parse_inline_dict_item",
    "نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قيمة": "nestedtext.nestedtext.Inline.parse_inline_value",
    "نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_نص": "nestedtext.nestedtext.Inline.parse_inline_str",
    "نيستيدتيكست_نيستيدتيكست_ينلين_جلب_قيم": "nestedtext.nestedtext.Inline.get_values",
    "نيستيدتيكست_نيستيدتيكست_ينلين_ريندير": "nestedtext.nestedtext.Inline.render",
    "نيستيدتيكست_نيستيدتيكست_ينلين_لوكاتيون": "nestedtext.nestedtext.Inline.location",
    "نيستيدتيكست_نيستيدتيكست_ينلين_ينلين_خطأ": "nestedtext.nestedtext.Inline.inline_error",
}

NESTEDTEXT_CONSTS = {
}

IMPORT_MODULES = ['nestedtext', 'nestedtext.nestedtext']
IMPORT_CHECK = r"(?<![\w.])(?:nestedtext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NESTEDTEXT_HELP = [
    "# nestedtext - مكتبة nestedtext للغة APL",
]

_NESTEDTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nestedtext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NESTEDTEXT_CONSTS:
        return NESTEDTEXT_CONSTS[word]
    if word in NESTEDTEXT_FUNCS:
        return NESTEDTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NESTEDTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NESTEDTEXT_TOKEN.sub(_nestedtext_replace, text)
