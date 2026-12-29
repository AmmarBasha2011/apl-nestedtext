Last updated: 2026-12-07

# مكتبة nestedtext للغة APL

مكتبة nestedtext للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nestedtext`.

## التثبيت

```
عمار مكتبة تحميل nestedtext
```

أو من داخل مشروعك:

```apl
استورد nestedtext
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nestedtext`، فلازم تكون متسطبة:

```
pip install nestedtext
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 61، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيستيدتيكست_نيستيدتيكست_أسطر` | `nestedtext.nestedtext.Lines` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_اقرأ_أسطر` | `nestedtext.nestedtext.Lines.read_lines` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_جلب_التالي` | `nestedtext.nestedtext.Lines.get_next` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_ديبث_من_التالي` | `nestedtext.nestedtext.Lines.depth_of_next` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_ليفيل` | `nestedtext.nestedtext.Lines.still_within_level` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_مفتاح` | `nestedtext.nestedtext.Lines.still_within_key` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_ستيل_ويثين_نص` | `nestedtext.nestedtext.Lines.still_within_string` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_نوع_من_التالي` | `nestedtext.nestedtext.Lines.type_of_next` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أسطر_يندينتاتيون_خطأ` | `nestedtext.nestedtext.Lines.indentation_error` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أضف_بريفيكس` | `nestedtext.nestedtext.add_prefix` | دالة |
| `نيستيدتيكست_نيستيدتيكست_أضف_ليدير` | `nestedtext.nestedtext.add_leader` | دالة |
| `نيستيدتيكست_نيستيدتيكست_اربط_مفاتيح` | `nestedtext.nestedtext.join_keys` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جرو` | `nestedtext.nestedtext.grow` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_أسطر_فروم_مفاتيح` | `nestedtext.nestedtext.get_lines_from_keys` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_سطر_أرقام` | `nestedtext.nestedtext.get_line_numbers` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_قيمة` | `nestedtext.nestedtext.get_value` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_قيمة_فروم_مفاتيح` | `nestedtext.nestedtext.get_value_from_keys` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_لوكاتيون` | `nestedtext.nestedtext.get_location` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_مفاتيح` | `nestedtext.nestedtext.get_keys` | دالة |
| `نيستيدتيكست_نيستيدتيكست_جلب_وريجينال_مفاتيح` | `nestedtext.nestedtext.get_original_keys` | دالة |
| `نيستيدتيكست_نيستيدتيكست_حمّل` | `nestedtext.nestedtext.load` | دالة |
| `نيستيدتيكست_نيستيدتيكست_دومبس` | `nestedtext.nestedtext.dumps` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ريبورت` | `nestedtext.nestedtext.report` | دالة |
| `نيستيدتيكست_نيستيدتيكست_فرّغ` | `nestedtext.nestedtext.dump` | دالة |
| `نيستيدتيكست_نيستيدتيكست_كونفيرت_سطر_تيرميناتورس` | `nestedtext.nestedtext.convert_line_terminators` | دالة |
| `نيستيدتيكست_نيستيدتيكست_لودس` | `nestedtext.nestedtext.loads` | دالة |
| `نيستيدتيكست_نيستيدتيكست_لوكاتيون` | `nestedtext.nestedtext.Location` | دالة |
| `نيستيدتيكست_نيستيدتيكست_لوكاتيون_اس_سطر` | `nestedtext.nestedtext.Location.as_line` | دالة |
| `نيستيدتيكست_نيستيدتيكست_لوكاتيون_اس_صف` | `nestedtext.nestedtext.Location.as_tuple` | دالة |
| `نيستيدتيكست_نيستيدتيكست_لوكاتيون_جلب_سطر_أرقام` | `nestedtext.nestedtext.Location.get_line_numbers` | دالة |
| `نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي` | `nestedtext.nestedtext.KeyPolicy` | دالة |
| `نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي_بروسيس_دوبليكات` | `nestedtext.nestedtext.KeyPolicy.process_duplicate` | دالة |
| `نيستيدتيكست_نيستيدتيكست_مفتاح_بوليسي_ضبط_بوليسي` | `nestedtext.nestedtext.KeyPolicy.set_policy` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نوت_سويتابل_فور_ينلين` | `nestedtext.nestedtext.NotSuitableForInline` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_خطأ` | `nestedtext.nestedtext.NestedTextError` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير` | `nestedtext.nestedtext.NestedTextDumper` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_تشيك_فور_سيكليك_ريفيرينك` | `nestedtext.nestedtext.NestedTextDumper.check_for_cyclic_reference` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_قاموس_عنصر` | `nestedtext.nestedtext.NestedTextDumper.render_dict_item` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_قيمة` | `nestedtext.nestedtext.NestedTextDumper.render_value` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_مفتاح` | `nestedtext.nestedtext.NestedTextDumper.render_key` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_سكالار` | `nestedtext.nestedtext.NestedTextDumper.render_inline_scalar` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قائمة` | `nestedtext.nestedtext.NestedTextDumper.render_inline_list` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قاموس` | `nestedtext.nestedtext.NestedTextDumper.render_inline_dict` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_ريندير_ينلين_قيمة` | `nestedtext.nestedtext.NestedTextDumper.render_inline_value` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_طبّق_مفتاح` | `nestedtext.nestedtext.NestedTextDumper.map_key` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_دومبير_كونفيرت` | `nestedtext.nestedtext.NestedTextDumper.convert` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_لودير` | `nestedtext.nestedtext.NestedTextLoader` | دالة |
| `نيستيدتيكست_نيستيدتيكست_نيستيد_نص_لودير_جلب_ديكوديد` | `nestedtext.nestedtext.NestedTextLoader.get_decoded` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ونريكوجنيزيد_سطر` | `nestedtext.nestedtext.unrecognized_line` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين` | `nestedtext.nestedtext.Inline` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_أضف_مفتاح_لوكاتيون` | `nestedtext.nestedtext.Inline.add_key_location` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_ادجوست_فهرس` | `nestedtext.nestedtext.Inline.adjust_index` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قائمة` | `nestedtext.nestedtext.Inline.parse_inline_list` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قاموس` | `nestedtext.nestedtext.Inline.parse_inline_dict` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قاموس_عنصر` | `nestedtext.nestedtext.Inline.parse_inline_dict_item` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_قيمة` | `nestedtext.nestedtext.Inline.parse_inline_value` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_بارس_ينلين_نص` | `nestedtext.nestedtext.Inline.parse_inline_str` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_جلب_قيم` | `nestedtext.nestedtext.Inline.get_values` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_ريندير` | `nestedtext.nestedtext.Inline.render` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_لوكاتيون` | `nestedtext.nestedtext.Inline.location` | دالة |
| `نيستيدتيكست_نيستيدتيكست_ينلين_ينلين_خطأ` | `nestedtext.nestedtext.Inline.inline_error` | دالة |
