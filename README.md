Last updated: 2026-12-08

# مكتبة text2report للغة APL

مكتبة text2report للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `text2report`.

## التثبيت

```
عمار مكتبة تحميل text2report
```

أو من داخل مشروعك:

```apl
استورد text2report
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `text2report`، فلازم تكون متسطبة:

```
pip install text2report
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 23، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نص_2_ريبورت_بدف_رينديرير_هتمل_إلى_بدف_ويث_بليوريغت` | `text2report.pdf_renderer.html_to_pdf_with_playwright` | دالة |
| `نص_2_ريبورت_برومبتس_بويلد_برومبت` | `text2report.prompts.build_prompt` | دالة |
| `نص_2_ريبورت_برومبتس_بويلد_برومبت_ويث_إعداد` | `text2report.prompts.build_prompt_with_config` | دالة |
| `نص_2_ريبورت_برومبتس_حمّل_برومبت_تيمبلات` | `text2report.prompts.load_prompt_template` | دالة |
| `نص_2_ريبورت_برومبتس_حمّل_بريسيت` | `text2report.prompts.load_preset` | دالة |
| `نص_2_ريبورت_جينيراتور_جينيرات_ريبورت` | `text2report.generator.generate_report` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_اودينك` | `text2report.report_config.Audience` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت` | `text2report.report_config.Preset` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_تون` | `text2report.report_config.Tone` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد` | `text2report.report_config.ReportConfig` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد_إلى_قاموس` | `text2report.report_config.ReportConfig.to_dict` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_ريبورت_إعداد_فروم_بريسيت` | `text2report.report_config.ReportConfig.from_preset` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_ستيل` | `text2report.report_config.Style` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري` | `text2report.report_config.FocusArea` | دالة |
| `نص_2_ريبورت_ستيليس_حمّل_ستيليس` | `text2report.styles.load_styles` | دالة |
| `نص_2_ريبورت_سيرياليزيرس_سيرياليز_بيانات` | `text2report.serializers.serialize_data` | دالة |
| `نص_2_ريبورت_ماركدون_لم_استدعاء_لم` | `text2report.markdown_llm.call_llm` | دالة |
| `نص_2_ريبورت_ماركدون_لم_استدعاء_ولاما` | `text2report.markdown_llm.call_ollama` | دالة |
| `نص_2_ريبورت_ماركدون_لم_جينيرات_كويك_ينسيغتس` | `text2report.markdown_llm.generate_quick_insights` | دالة |
| `نص_2_ريبورت_ماركدون_لم_جينيرات_ماركدون` | `text2report.markdown_llm.generate_markdown` | دالة |
| `نص_2_ريبورت_هتمل_رينديرير_ماركدون_إلى_هتمل_ويث_تشارتس` | `text2report.html_renderer.markdown_to_html_with_charts` | دالة |
| `نص_2_ريبورت_وتيلس_اسينك_وتيلس_شغّل_اسينك_ساف` | `text2report.utils.async_utils.run_async_safe` | دالة |
| `نص_2_ريبورت_وتيلس_باثس_ينسور_اوتبوت_دير` | `text2report.utils.paths.ensure_output_dir` | دالة |
| `نص_2_ريبورت_ريبورت_إعداد_اودينك_اناليستس` | `text2report.report_config.Audience.ANALYSTS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_اودينك_تيتشنيكال` | `text2report.report_config.Audience.TECHNICAL` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_اودينك_جينيرال` | `text2report.report_config.Audience.GENERAL` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_اودينك_يكسيكوتيفيس` | `text2report.report_config.Audience.EXECUTIVES` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت_DATA_اناليسيس` | `text2report.report_config.Preset.DATA_ANALYSIS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت_QUICK_وفيرفيو` | `text2report.report_config.Preset.QUICK_OVERVIEW` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت_SALES_بريسينتاتيون` | `text2report.report_config.Preset.SALES_PRESENTATION` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت_تيتشنيكال_DEEP_DIVE` | `text2report.report_config.Preset.TECHNICAL_DEEP_DIVE` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_بريسيت_يكسيكوتيف_سوماري` | `text2report.report_config.Preset.EXECUTIVE_SUMMARY` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_تون_بيرسواسيف` | `text2report.report_config.Tone.PERSUASIVE` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_تون_فورمال` | `text2report.report_config.Tone.FORMAL` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_تون_كاسوال` | `text2report.report_config.Tone.CASUAL` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_ستيل_ديتيليد` | `text2report.report_config.Style.DETAILED` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_ستيل_فيسوال_HEAVY` | `text2report.report_config.Style.VISUAL_HEAVY` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_ستيل_كونسيس` | `text2report.report_config.Style.CONCISE` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_تريندس` | `text2report.report_config.FocusArea.TRENDS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ريكومينداتيونس` | `text2report.report_config.FocusArea.RECOMMENDATIONS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_كومباريسونس` | `text2report.report_config.FocusArea.COMPARISONS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ميتريكس` | `text2report.report_config.FocusArea.METRICS` | ثابت |
| `نص_2_ريبورت_ريبورت_إعداد_فوكوس_اري_ينسيغتس` | `text2report.report_config.FocusArea.INSIGHTS` | ثابت |
