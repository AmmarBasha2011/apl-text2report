"""مولّد تلقائياً — مكتبة text2report لـ APL.

مكتبة text2report للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية text2report، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXT2REPORT_FUNCS = {
    "نص_2_ريبورت_بدف_رينديرير_هتمل_إلى_بدف_ويث_بليوريغت": "text2report.pdf_renderer.html_to_pdf_with_playwright",
    "نص_2_ريبورت_برومبتس_بويلد_برومبت": "text2report.prompts.build_prompt",
    "نص_2_ريبورت_برومبتس_بويلد_برومبت_ويث_إعداد": "text2report.prompts.build_prompt_with_config",
    "نص_2_ريبورت_برومبتس_حمّل_برومبت_تيمبلات": "text2report.prompts.load_prompt_template",
    "نص_2_ريبورت_برومبتس_حمّل_بريسيت": "text2report.prompts.load_preset",
    "نص_2_ريبورت_جينيراتور_جينيرات_ريبورت": "text2report.generator.generate_report",
    "نص_2_ريبورت_ريبورت_إعداد_اودينك": "text2report.report_config.Audience",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت": "text2report.report_config.Preset",
    "نص_2_ريبورت_ريبورت_إعداد_تون": "text2report.report_config.Tone",
    "نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد": "text2report.report_config.ReportConfig",
    "نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد_إلى_قاموس": "text2report.report_config.ReportConfig.to_dict",
    "نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد_فروم_بريسيت": "text2report.report_config.ReportConfig.from_preset",
    "نص_2_ريبورت_ريبورت_إعداد_ستيل": "text2report.report_config.Style",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري": "text2report.report_config.FocusArea",
    "نص_2_ريبورت_ستيليس_حمّل_ستيليس": "text2report.styles.load_styles",
    "نص_2_ريبورت_سيرياليزيرس_سيرياليز_بيانات": "text2report.serializers.serialize_data",
    "نص_2_ريبورت_ماركدون_لم_استدعاء_لم": "text2report.markdown_llm.call_llm",
    "نص_2_ريبورت_ماركدون_لم_استدعاء_ولاما": "text2report.markdown_llm.call_ollama",
    "نص_2_ريبورت_ماركدون_لم_جينيرات_كويك_ينسيغتس": "text2report.markdown_llm.generate_quick_insights",
    "نص_2_ريبورت_ماركدون_لم_جينيرات_ماركدون": "text2report.markdown_llm.generate_markdown",
    "نص_2_ريبورت_هتمل_رينديرير_ماركدون_إلى_هتمل_ويث_تشارتس": "text2report.html_renderer.markdown_to_html_with_charts",
    "نص_2_ريبورت_وتيلس_اسينك_وتيلس_شغّل_اسينك_ساف": "text2report.utils.async_utils.run_async_safe",
    "نص_2_ريبورت_وتيلس_باثس_ينسور_اوتبوت_دير": "text2report.utils.paths.ensure_output_dir",
}

TEXT2REPORT_CONSTS = {
    "نص_2_ريبورت_ريبورت_إعداد_اودينك_اناليستس": "text2report.report_config.Audience.ANALYSTS",
    "نص_2_ريبورت_ريبورت_إعداد_اودينك_تيتشنيكال": "text2report.report_config.Audience.TECHNICAL",
    "نص_2_ريبورت_ريبورت_إعداد_اودينك_جينيرال": "text2report.report_config.Audience.GENERAL",
    "نص_2_ريبورت_ريبورت_إعداد_اودينك_يكسيكوتيفيس": "text2report.report_config.Audience.EXECUTIVES",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت_DATA_اناليسيس": "text2report.report_config.Preset.DATA_ANALYSIS",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت_QUICK_وفيرفيو": "text2report.report_config.Preset.QUICK_OVERVIEW",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت_SALES_بريسينتاتيون": "text2report.report_config.Preset.SALES_PRESENTATION",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت_تيتشنيكال_DEEP_DIVE": "text2report.report_config.Preset.TECHNICAL_DEEP_DIVE",
    "نص_2_ريبورت_ريبورت_إعداد_بريسيت_يكسيكوتيف_سوماري": "text2report.report_config.Preset.EXECUTIVE_SUMMARY",
    "نص_2_ريبورت_ريبورت_إعداد_تون_بيرسواسيف": "text2report.report_config.Tone.PERSUASIVE",
    "نص_2_ريبورت_ريبورت_إعداد_تون_فورمال": "text2report.report_config.Tone.FORMAL",
    "نص_2_ريبورت_ريبورت_إعداد_تون_كاسوال": "text2report.report_config.Tone.CASUAL",
    "نص_2_ريبورت_ريبورت_إعداد_ستيل_ديتيليد": "text2report.report_config.Style.DETAILED",
    "نص_2_ريبورت_ريبورت_إعداد_ستيل_فيسوال_HEAVY": "text2report.report_config.Style.VISUAL_HEAVY",
    "نص_2_ريبورت_ريبورت_إعداد_ستيل_كونسيس": "text2report.report_config.Style.CONCISE",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_تريندس": "text2report.report_config.FocusArea.TRENDS",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ريكومينداتيونس": "text2report.report_config.FocusArea.RECOMMENDATIONS",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_كومباريسونس": "text2report.report_config.FocusArea.COMPARISONS",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ميتريكس": "text2report.report_config.FocusArea.METRICS",
    "نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ينسيغتس": "text2report.report_config.FocusArea.INSIGHTS",
}

IMPORT_MODULES = ['text2report', 'text2report.config.settings', 'text2report.generator', 'text2report.html_renderer', 'text2report.markdown_llm', 'text2report.pdf_renderer', 'text2report.prompts', 'text2report.report_config', 'text2report.serializers', 'text2report.styles', 'text2report.utils.async_utils', 'text2report.utils.paths']
IMPORT_CHECK = r"(?<![\w.])(?:text2report)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXT2REPORT_HELP = [
    "# text2report - مكتبة text2report للغة APL",
]

_TEXT2REPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _text2report_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXT2REPORT_CONSTS:
        return TEXT2REPORT_CONSTS[word]
    if word in TEXT2REPORT_FUNCS:
        return TEXT2REPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXT2REPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXT2REPORT_TOKEN.sub(_text2report_replace, text)
