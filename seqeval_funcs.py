"""مولّد تلقائياً — مكتبة seqeval لـ APL.

مكتبة seqeval — مكتبة seqeval للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seqeval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEQEVAL_FUNCS = {
    "سيقيفال_ريبورتيرس_ريبورتير": "seqeval.reporters.Reporter",
    "سيقيفال_ريبورتيرس_ريبورتير_اكتب": "seqeval.reporters.Reporter.write",
    "سيقيفال_ريبورتيرس_ريبورتير_ريبورت": "seqeval.reporters.Reporter.report",
    "سيقيفال_ريبورتيرس_قاموس_ريبورتير": "seqeval.reporters.DictReporter",
    "سيقيفال_ريبورتيرس_قاموس_ريبورتير_اكتب": "seqeval.reporters.DictReporter.write",
    "سيقيفال_ريبورتيرس_قاموس_ريبورتير_اكتب_بلانك": "seqeval.reporters.DictReporter.write_blank",
    "سيقيفال_ريبورتيرس_قاموس_ريبورتير_ريبورت": "seqeval.reporters.DictReporter.report",
    "سيقيفال_ريبورتيرس_نص_ريبورتير": "seqeval.reporters.StringReporter",
    "سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب": "seqeval.reporters.StringReporter.write",
    "سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب_بلانك": "seqeval.reporters.StringReporter.write_blank",
    "سيقيفال_ريبورتيرس_نص_ريبورتير_اكتب_هيدير": "seqeval.reporters.StringReporter.write_header",
    "سيقيفال_ريبورتيرس_نص_ريبورتير_ريبورت": "seqeval.reporters.StringReporter.report",
    "سيقيفال_ستشيم_BILOU": "seqeval.scheme.BILOU",
    "سيقيفال_ستشيم_IOB1": "seqeval.scheme.IOB1",
    "سيقيفال_ستشيم_IOB2": "seqeval.scheme.IOB2",
    "سيقيفال_ستشيم_IOBES": "seqeval.scheme.IOBES",
    "سيقيفال_ستشيم_IOE1": "seqeval.scheme.IOE1",
    "سيقيفال_ستشيم_IOE2": "seqeval.scheme.IOE2",
    "سيقيفال_ستشيم_اوتو_ديتيكت": "seqeval.scheme.auto_detect",
    "سيقيفال_ستشيم_بريفيكس": "seqeval.scheme.Prefix",
    "سيقيفال_ستشيم_تاج": "seqeval.scheme.Tag",
    "سيقيفال_ستشيم_توكين": "seqeval.scheme.Token",
    "سيقيفال_ستشيم_توكين_تشيك_باتيرنس": "seqeval.scheme.Token.check_patterns",
    "سيقيفال_ستشيم_توكين_تشيك_تاج": "seqeval.scheme.Token.check_tag",
    "سيقيفال_ستشيم_توكين_هل_بدء": "seqeval.scheme.Token.is_start",
    "سيقيفال_ستشيم_توكين_هل_فاليد": "seqeval.scheme.Token.is_valid",
    "سيقيفال_ستشيم_توكين_هل_نهاية": "seqeval.scheme.Token.is_end",
    "سيقيفال_ستشيم_توكين_هل_ينسيد": "seqeval.scheme.Token.is_inside",
    "سيقيفال_ستشيم_توكينس": "seqeval.scheme.Tokens",
    "سيقيفال_ستشيم_ينتيتي": "seqeval.scheme.Entity",
    "سيقيفال_ستشيم_ينتيتي_إلى_صف": "seqeval.scheme.Entity.to_tuple",
    "سيقيفال_ستشيم_ينتيتيس": "seqeval.scheme.Entities",
    "سيقيفال_ستشيم_ينتيتيس_صفّي": "seqeval.scheme.Entities.filter",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_اكوراسي_سكور": "seqeval.metrics.sequence_labeling.accuracy_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بدء_من_مقطع": "seqeval.metrics.sequence_labeling.start_of_chunk",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_ريكال_فسكور_سوبورت": "seqeval.metrics.sequence_labeling.precision_recall_fscore_support",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بريسيسيون_سكور": "seqeval.metrics.sequence_labeling.precision_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_بيرفورمانك_ميسور": "seqeval.metrics.sequence_labeling.performance_measure",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_جلب_ينتيتيس": "seqeval.metrics.sequence_labeling.get_entities",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_ريكال_سكور": "seqeval.metrics.sequence_labeling.recall_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_ف_1_سكور": "seqeval.metrics.sequence_labeling.f1_score",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_كلاسيفيكاتيون_ريبورت": "seqeval.metrics.sequence_labeling.classification_report",
    "سيقيفال_ميتريكس_تسلسل_لابيلينج_نهاية_من_مقطع": "seqeval.metrics.sequence_labeling.end_of_chunk",
    "سيقيفال_ميتريكس_ف_1_بريسيسيون_ريكال_فسكور_سوبورت": "seqeval.metrics.v1.precision_recall_fscore_support",
    "سيقيفال_ميتريكس_ف_1_تشيك_كونسيستينت_طول": "seqeval.metrics.v1.check_consistent_length",
    "سيقيفال_ميتريكس_ف_1_فريد_لابيلس": "seqeval.metrics.v1.unique_labels",
    "سيقيفال_ميتريكس_ف_1_كلاسيفيكاتيون_ريبورت": "seqeval.metrics.v1.classification_report",
}

SEQEVAL_CONSTS = {
}

IMPORT_MODULES = ['seqeval', 'seqeval.metrics.sequence_labeling', 'seqeval.metrics.v1', 'seqeval.reporters', 'seqeval.scheme']
IMPORT_CHECK = r"(?<![\w.])(?:seqeval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEQEVAL_HELP = [
    "# seqeval - مكتبة seqeval — مكتبة seqeval للغة APL للغة APL",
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
