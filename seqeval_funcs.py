"""مولّد تلقائياً — مكتبة seqeval لـ APL.

مكتبة seqeval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seqeval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEQEVAL_FUNCS = {
    "سيقيفال_كالباكس_F_1_ميتريكس": "seqeval.callbacks.F1Metrics",
    "سيقيفال_كالباكس_F_1_ميتريكس_بريديكت": "seqeval.callbacks.F1Metrics.predict",
    "سيقيفال_كالباكس_F_1_ميتريكس_جد_حشو_فهرس": "seqeval.callbacks.F1Metrics.find_pad_index",
    "سيقيفال_كالباكس_F_1_ميتريكس_جلب_طول": "seqeval.callbacks.F1Metrics.get_length",
    "سيقيفال_كالباكس_F_1_ميتريكس_سكور": "seqeval.callbacks.F1Metrics.score",
    "سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية": "seqeval.callbacks.F1Metrics.on_epoch_end",
    "سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية_فيت": "seqeval.callbacks.F1Metrics.on_epoch_end_fit",
    "سيقيفال_كالباكس_F_1_ميتريكس_عند_يبوتش_نهاية_فيت_جينيراتور": "seqeval.callbacks.F1Metrics.on_epoch_end_fit_generator",
    "سيقيفال_كالباكس_F_1_ميتريكس_كونفيرت_يدكس_إلى_اسم": "seqeval.callbacks.F1Metrics.convert_idx_to_name",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_اكوراسي_سكور": "seqeval.metrics.sequence_labeling.accuracy_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بدء_من_مقطع": "seqeval.metrics.sequence_labeling.start_of_chunk",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_سكور": "seqeval.metrics.sequence_labeling.precision_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بيرفورمانك_ميسور": "seqeval.metrics.sequence_labeling.performance_measure",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_جلب_ينتيتيس": "seqeval.metrics.sequence_labeling.get_entities",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_ريكال_سكور": "seqeval.metrics.sequence_labeling.recall_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_ف_1_سكور": "seqeval.metrics.sequence_labeling.f1_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_كلاسيفيكاتيون_ريبورت": "seqeval.metrics.sequence_labeling.classification_report",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_نهاية_من_مقطع": "seqeval.metrics.sequence_labeling.end_of_chunk",
}

SEQEVAL_CONSTS = {
}

IMPORT_MODULES = ['seqeval', 'seqeval.callbacks', 'seqeval.metrics.sequence_labeling']
IMPORT_CHECK = r"(?<![\w.])(?:seqeval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEQEVAL_HELP = [
    "# seqeval - مكتبة seqeval للغة APL",
]

_SEQEVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seqeval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEQEVAL_CONSTS:
        return SEQEVAL_CONSTS[word]
    if word in SEQEVAL_FUNCS:
        return SEQEVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEQEVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEQEVAL_TOKEN.sub(_seqeval_replace, text)
