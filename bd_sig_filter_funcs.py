"""مولّد تلقائياً — مكتبة bd_sig_filter لـ APL.

مكتبة bd_sig_filter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bd_sig_filter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BD_SIG_FILTER_FUNCS = {
    "بد_سيج_صفّي_BOM_كلاس_BOM": "bd_sig_filter.BOMClass.BOM",
    "بد_سيج_صفّي_BOM_كلاس_BOM_بروسيس": "bd_sig_filter.BOMClass.BOM.process",
    "بد_سيج_صفّي_BOM_كلاس_BOM_بروسيس_ارتشيفيس": "bd_sig_filter.BOMClass.BOM.process_archives",
    "بد_سيج_صفّي_BOM_كلاس_BOM_جلب_بوم_فيليس": "bd_sig_filter.BOMClass.BOM.get_bom_files",
    "بد_سيج_صفّي_BOM_كلاس_BOM_حدّث_كومبونينتس": "bd_sig_filter.BOMClass.BOM.update_components",
    "بد_سيج_صفّي_BOM_كلاس_BOM_ريبورت_سوماري": "bd_sig_filter.BOMClass.BOM.report_summary",
    "بد_سيج_صفّي_BOM_كلاس_BOM_ريبورت_فول": "bd_sig_filter.BOMClass.BOM.report_full",
    "بد_سيج_صفّي_BOM_كلاس_BOM_ريبورت_ونماتشيد": "bd_sig_filter.BOMClass.BOM.report_unmatched",
    "بد_سيج_صفّي_بد_بروجيكت_تشيك_بروجفير": "bd_sig_filter.bd_project.check_projver",
    "بد_سيج_صفّي_بد_بروجيكت_جلب_بدبروجيكت": "bd_sig_filter.bd_project.get_bdproject",
    "بد_سيج_صفّي_بد_بروجيكت_جلب_كل_بروجيكتس": "bd_sig_filter.bd_project.get_all_projects",
    "بد_سيج_صفّي_بد_بيانات_جلب_باجيناتيد_بيانات": "bd_sig_filter.bd_data.get_paginated_data",
    "بد_سيج_صفّي_سيج_ينتري_كلاس_سيج_ينتري": "bd_sig_filter.SigEntryClass.SigEntry",
    "بد_سيج_صفّي_سيج_ينتري_كلاس_سيج_ينتري_جلب_سيجباث": "bd_sig_filter.SigEntryClass.SigEntry.get_sigpath",
    "بد_سيج_صفّي_سيج_ينتري_كلاس_سيج_ينتري_سيرتش_كومبونينت": "bd_sig_filter.SigEntryClass.SigEntry.search_component",
    "بد_سيج_صفّي_سيج_ينتري_كلاس_سيج_ينتري_صفّي_فولديرس": "bd_sig_filter.SigEntryClass.SigEntry.filter_folders",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة": "bd_sig_filter.ComponentListClass.ComponentList",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_أضف": "bd_sig_filter.ComponentListClass.ComponentList.add",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_أضف_بومفيل_بيانات": "bd_sig_filter.ComponentListClass.ComponentList.add_bomfile_data",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_أضف_كومب_سرك_حسب_كومبفيريد": "bd_sig_filter.ComponentListClass.ComponentList.add_comp_src_by_compverid",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_بروسيس": "bd_sig_filter.ComponentListClass.ComponentList.process",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_بروسيس_ارتشيفيس": "bd_sig_filter.ComponentListClass.ComponentList.process_archives",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_جلب_كومبونينت_ريبورت_بيانات": "bd_sig_filter.ComponentListClass.ComponentList.get_component_report_data",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_جلب_ونماتشيد_قائمة": "bd_sig_filter.ComponentListClass.ComponentList.get_unmatched_list",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_حدّث_كومبونينتس": "bd_sig_filter.ComponentListClass.ComponentList.update_components",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_ريفيو_كومبونينتس": "bd_sig_filter.ComponentListClass.ComponentList.review_components",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد": "bd_sig_filter.ComponentListClass.ComponentList.count",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_إلى_بي_ريفيويد": "bd_sig_filter.ComponentListClass.ComponentList.count_to_be_reviewed",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_إلى_بي_يجنوريد": "bd_sig_filter.ComponentListClass.ComponentList.count_to_be_ignored",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_ريفيويد": "bd_sig_filter.ComponentListClass.ComponentList.count_reviewed",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_نوت_إلى_بي_ريفيويد_يجنوريد": "bd_sig_filter.ComponentListClass.ComponentList.count_not_to_be_reviewed_ignored",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_نوت_ريفيويد_يجنوريد": "bd_sig_filter.ComponentListClass.ComponentList.count_not_reviewed_ignored",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_عدد_يجنوريد": "bd_sig_filter.ComponentListClass.ComponentList.count_ignored",
    "بد_سيج_صفّي_كومبونينت_قائمة_كلاس_كومبونينت_قائمة_يجنور_كومبونينتس": "bd_sig_filter.ComponentListClass.ComponentList.ignore_components",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت": "bd_sig_filter.ComponentClass.Component",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_أضف_سرك": "bd_sig_filter.ComponentClass.Component.add_src",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_بروسيس_سيجناتوريس": "bd_sig_filter.ComponentClass.Component.process_signatures",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_برينت_وريجينس": "bd_sig_filter.ComponentClass.Component.print_origins",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_ارتشيف_طابق": "bd_sig_filter.ComponentClass.Component.get_archive_match",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_توب_طابق": "bd_sig_filter.ComponentClass.Component.get_top_match",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_ريفيويد_ستاتوس": "bd_sig_filter.ComponentClass.Component.get_reviewed_status",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_سيجباثس": "bd_sig_filter.ComponentClass.Component.get_sigpaths",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_كومبفيريد": "bd_sig_filter.ComponentClass.Component.get_compverid",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_كومبيد": "bd_sig_filter.ComponentClass.Component.get_compid",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_ماتشتيبيس": "bd_sig_filter.ComponentClass.Component.get_matchtypes",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_جلب_وريجين_كومبناميس": "bd_sig_filter.ComponentClass.Component.get_origin_compnames",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_صفّي_اسم_نص": "bd_sig_filter.ComponentClass.Component.filter_name_string",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_صفّي_فيرسيون_نص": "bd_sig_filter.ComponentClass.Component.filter_version_string",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_ضبط_ريفيويد": "bd_sig_filter.ComponentClass.Component.set_reviewed",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_ضبط_نوتريفيويد": "bd_sig_filter.ComponentClass.Component.set_notreviewed",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_ضبط_ونيجنور": "bd_sig_filter.ComponentClass.Component.set_unignore",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_ضبط_يجنور": "bd_sig_filter.ComponentClass.Component.set_ignore",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_هل_ديبيندينسي": "bd_sig_filter.ComponentClass.Component.is_dependency",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_هل_سيجناتور": "bd_sig_filter.ComponentClass.Component.is_signature",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_هل_فقط_سيجناتور": "bd_sig_filter.ComponentClass.Component.is_only_signature",
    "بد_سيج_صفّي_كومبونينت_كلاس_كومبونينت_هل_يجنوريد": "bd_sig_filter.ComponentClass.Component.is_ignored",
}

BD_SIG_FILTER_CONSTS = {
}

IMPORT_MODULES = ['bd_sig_filter', 'bd_sig_filter.BOMClass', 'bd_sig_filter.ComponentClass', 'bd_sig_filter.ComponentListClass', 'bd_sig_filter.SigEntryClass', 'bd_sig_filter.bd_data', 'bd_sig_filter.bd_project']
IMPORT_CHECK = r"(?<![\w.])(?:bd_sig_filter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BD_SIG_FILTER_HELP = [
    "# bd_sig_filter - مكتبة bd_sig_filter للغة APL",
]

_BD_SIG_FILTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bd_sig_filter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BD_SIG_FILTER_CONSTS:
        return BD_SIG_FILTER_CONSTS[word]
    if word in BD_SIG_FILTER_FUNCS:
        return BD_SIG_FILTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BD_SIG_FILTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BD_SIG_FILTER_TOKEN.sub(_bd_sig_filter_replace, text)
