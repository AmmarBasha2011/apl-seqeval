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

**18 عنصراً عربياً** (الدوال: 18، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيقيفال_كالباكس_F_1_ميتريكس` | `seqeval.callbacks.F1Metrics` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_بريديكت` | `seqeval.callbacks.F1Metrics.predict` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_جد_حشو_فهرس` | `seqeval.callbacks.F1Metrics.find_pad_index` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_جلب_طول` | `seqeval.callbacks.F1Metrics.get_length` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_سكور` | `seqeval.callbacks.F1Metrics.score` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية` | `seqeval.callbacks.F1Metrics.on_epoch_end` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية_فيت` | `seqeval.callbacks.F1Metrics.on_epoch_end_fit` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية_فيت_جينيراتور` | `seqeval.callbacks.F1Metrics.on_epoch_end_fit_generator` | دالة |
| `سيقيفال_كالباكس_F_1_ميتريكس_كونفيرت_يدكس_إلى_اسم` | `seqeval.callbacks.F1Metrics.convert_idx_to_name` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_اكوراسي_سكور` | `seqeval.metrics.sequence_labeling.accuracy_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بدء_من_مقطع` | `seqeval.metrics.sequence_labeling.start_of_chunk` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_سكور` | `seqeval.metrics.sequence_labeling.precision_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_بيرفورمانك_ميسور` | `seqeval.metrics.sequence_labeling.performance_measure` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_جلب_ينتيتيس` | `seqeval.metrics.sequence_labeling.get_entities` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_ريكال_سكور` | `seqeval.metrics.sequence_labeling.recall_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_ف_1_سكور` | `seqeval.metrics.sequence_labeling.f1_score` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_كلاسيفيكاتيون_ريبورت` | `seqeval.metrics.sequence_labeling.classification_report` | دالة |
| `سيقيفال_ميتريكس_تسلسل_لابيلينج_نهاية_من_مقطع` | `seqeval.metrics.sequence_labeling.end_of_chunk` | دالة |
