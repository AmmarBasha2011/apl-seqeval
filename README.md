Last updated: 2026-12-06

# مكتبة seqeval للغة APL

مكتبة seqeval للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `seqeval`.

## التثبيت

```
عمار مكتبة تحميل seqeval
```

أو من داخل مشروعك:

```apl
استورد seqeval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `seqeval`، فلازم تكون متسطبة:

```
pip install seqeval
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 47، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيقيفال_ريبورتيرس_ريبورتير` | `seqeval.reporters.Reporter` | دالة |
| `سيقيفال_ريبورتيرس_ريبورتير_اكتب` | `seqeval.reporters.Reporter.write` | دالة |
| `سيقيفال_ريبورتيرس_ريبورتير_ريبورت` | `seqeval.reporters.Reporter.report` | دالة |
| `سيقيفال_ريبورتيرس_قاموس_ريبورتير` | `seqeval.reporters.DictReporter` | دالة |
| `سيقيفال_ريبورتيرس_قاموس_ريبورتير_اكتب` | `seqeval.reporters.DictReporter.write` | دالة |
| `سيقيفال_ريبورتيرس_قاموس_ريبورتير_اكتب_بلانك` | `seqeval.reporters.DictReporter.write_blank` | دالة |
| `سيقيفال_ريبورتيرس_قاموس_ريبورتير_ريبورت` | `seqeval.reporters.DictReporter.report` | دالة |
| `سيقيفال_ريبورتيرس_نص_ريبورتير` | `seqeval.reporters.StringReporter` | دالة |
| `سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب` | `seqeval.reporters.StringReporter.write` | دالة |
| `سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب_بلانك` | `seqeval.reporters.StringReporter.write_blank` | دالة |
| `سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب_هيدير` | `seqeval.reporters.StringReporter.write_header` | دالة |
| `سيقيفال_ريبورتيرس_نص_ريبورتير_ريبورت` | `seqeval.reporters.StringReporter.report` | دالة |
| `سيقيفال_ستشيم_BILOU` | `seqeval.scheme.BILOU` | دالة |
| `سيقيفال_ستشيم_IOB1` | `seqeval.scheme.IOB1` | دالة |
| `سيقيفال_ستشيم_IOB2` | `seqeval.scheme.IOB2` | دالة |
| `سيقيفال_ستشيم_IOBES` | `seqeval.scheme.IOBES` | دالة |
| `سيقيفال_ستشيم_IOE1` | `seqeval.scheme.IOE1` | دالة |
| `سيقيفال_ستشيم_IOE2` | `seqeval.scheme.IOE2` | دالة |
| `سيقيفال_ستشيم_اوتو_ديتيكت` | `seqeval.scheme.auto_detect` | دالة |
| `سيقيفال_ستشيم_بريفيكس` | `seqeval.scheme.Prefix` | دالة |
| `سيقيفال_ستشيم_تاج` | `seqeval.scheme.Tag` | دالة |
| `سيقيفال_ستشيم_توكين` | `seqeval.scheme.Token` | دالة |
| `سيقيفال_ستشيم_توكين_تشيك_باتيرنس` | `seqeval.scheme.Token.check_patterns` | دالة |
| `سيقيفال_ستشيم_توكين_تشيك_تاج` | `seqeval.scheme.Token.check_tag` | دالة |
| `سيقيفال_ستشيم_توكين_هل_بدء` | `seqeval.scheme.Token.is_start` | دالة |
| `سيقيفال_ستشيم_توكين_هل_فاليد` | `seqeval.scheme.Token.is_valid` | دالة |
| `سيقيفال_ستشيم_توكين_هل_نهاية` | `seqeval.scheme.Token.is_end` | دالة |
| `سيقيفال_ستشيم_توكين_هل_ينسيد` | `seqeval.scheme.Token.is_inside` | دالة |
| `سيقيفال_ستشيم_توكينس` | `seqeval.scheme.Tokens` | دالة |
| `سيقيفال_ستشيم_ينتيتي` | `seqeval.scheme.Entity` | دالة |
| `سيقيفال_ستشيم_ينتيتي_إلى_صف` | `seqeval.scheme.Entity.to_tuple` | دالة |
| `سيقيفال_ستشيم_ينتيتيس` | `seqeval.scheme.Entities` | دالة |
| `سيقيفال_ستشيم_ينتيتيس_صفّي` | `seqeval.scheme.Entities.filter` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_اكوراسي_سكور` | `seqeval.metrics.sequence_labeling.accuracy_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بدء_من_مقطع` | `seqeval.metrics.sequence_labeling.start_of_chunk` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_ريكال_فسكور_سوبورت` | `seqeval.metrics.sequence_labeling.precision_recall_fscore_support` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_سكور` | `seqeval.metrics.sequence_labeling.precision_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بيرفورمانك_ميسور` | `seqeval.metrics.sequence_labeling.performance_measure` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_جلب_ينتيتيس` | `seqeval.metrics.sequence_labeling.get_entities` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_ريكال_سكور` | `seqeval.metrics.sequence_labeling.recall_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_ف_1_سكور` | `seqeval.metrics.sequence_labeling.f1_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_كلاسيفيكاتيون_ريبورت` | `seqeval.metrics.sequence_labeling.classification_report` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_نهاية_من_مقطع` | `seqeval.metrics.sequence_labeling.end_of_chunk` | دالة |
| `سيقيفال_ميتريكس_ف_1_بريسيسيون_ريكال_فسكور_سوبورت` | `seqeval.metrics.v1.precision_recall_fscore_support` | دالة |
| `سيقيفال_ميتريكس_ف_1_تشيك_كونسيستينت_طول` | `seqeval.metrics.v1.check_consistent_length` | دالة |
| `سيقيفال_ميتريكس_ف_1_فريد_لابيلس` | `seqeval.metrics.v1.unique_labels` | دالة |
| `سيقيفال_ميتريكس_ف_1_كلاسيفيكاتيون_ريبورت` | `seqeval.metrics.v1.classification_report` | دالة |
