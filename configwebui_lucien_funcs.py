"""مولّد تلقائياً — مكتبة configwebui_lucien لـ APL.

مكتبة configwebui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configwebui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGWEBUI_LUCIEN_FUNCS = {
    "كونفيجويبوي_إعداد_اب_إعداد": "configwebui.config.AppConfig",
    "كونفيجويبوي_إعداد_يديتور": "configwebui.ConfigEditor",
    "كونفيجويبوي_إعداد_يديتور_أضف_وسير_إعداد": "configwebui.ConfigEditor.add_user_config",
    "كونفيجويبوي_إعداد_يديتور_إيقاف_سيرفير": "configwebui.ConfigEditor.stop_server",
    "كونفيجويبوي_إعداد_يديتور_احذف_وسير_إعداد": "configwebui.ConfigEditor.delete_user_config",
    "كونفيجويبوي_إعداد_يديتور_افتراضي_مين_ينتري": "configwebui.ConfigEditor.default_main_entry",
    "كونفيجويبوي_إعداد_يديتور_بدء_سيرفير": "configwebui.ConfigEditor.start_server",
    "كونفيجويبوي_إعداد_يديتور_جلب_وسير_إعداد": "configwebui.ConfigEditor.get_user_config",
    "كونفيجويبوي_إعداد_يديتور_جلب_وسير_إعداد_ناميس": "configwebui.ConfigEditor.get_user_config_names",
    "كونفيجويبوي_إعداد_يديتور_شغّل": "configwebui.ConfigEditor.run",
    "كونفيجويبوي_إعداد_يديتور_كلين_وب": "configwebui.ConfigEditor.clean_up",
    "كونفيجويبوي_إعداد_يديتور_لاونتش_مين_ينتري": "configwebui.ConfigEditor.launch_main_entry",
    "كونفيجويبوي_اب_امسح_تيرمينال_اوتبوت": "configwebui.app.clear_terminal_output",
    "كونفيجويبوي_اب_جلب_تيرمينال_اوتبوت": "configwebui.app.get_terminal_output",
    "كونفيجويبوي_اب_شوتدون": "configwebui.app.shutdown",
    "كونفيجويبوي_اب_فهرس": "configwebui.app.index",
    "كونفيجويبوي_اب_كاتش_كل": "configwebui.app.catch_all",
    "كونفيجويبوي_اب_لاونتش": "configwebui.app.launch",
    "كونفيجويبوي_اب_وسير_إعداد_ابي": "configwebui.app.user_config_api",
    "كونفيجويبوي_اب_وسير_إعداد_باج": "configwebui.app.user_config_page",
    "كونفيجويبوي_اب_وسير_إعداد_فهرس": "configwebui.app.user_config_index",
    "كونفيجويبوي_وتيلس_بروجرام_رونير": "configwebui.utils.ProgramRunner",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_امسح": "configwebui.utils.ProgramRunner.clear",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_انتظار_فور_اربط": "configwebui.utils.ProgramRunner.wait_for_join",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_اوتبوت": "configwebui.utils.ProgramRunner.get_output",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_خطأ": "configwebui.utils.ProgramRunner.get_error",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_ريس": "configwebui.utils.ProgramRunner.get_res",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_كومبينيد_اوتبوت": "configwebui.utils.ProgramRunner.get_combined_output",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_شغّل": "configwebui.utils.ProgramRunner.run",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_شغّل_ين_سيبارات_كونتيكست": "configwebui.utils.ProgramRunner.run_in_separate_context",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_كابتور_اوتبوت": "configwebui.utils.ProgramRunner.capture_output",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_هل_رونينج": "configwebui.utils.ProgramRunner.is_running",
    "كونفيجويبوي_وتيلس_بروجرام_رونير_يملك_وارنينج": "configwebui.utils.ProgramRunner.has_warning",
    "كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق": "configwebui.utils.ThreadOutputStream",
    "كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_أضف_تدفق": "configwebui.utils.ThreadOutputStream.add_stream",
    "كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_أضف_شاريد_تدفق": "configwebui.utils.ThreadOutputStream.add_shared_stream",
    "كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_اكتب": "configwebui.utils.ThreadOutputStream.write",
    "كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_فلوش": "configwebui.utils.ThreadOutputStream.flush",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس": "configwebui.utils.ResultStatus",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس_أضف_ميساج": "configwebui.utils.ResultStatus.add_message",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس_انسخ": "configwebui.utils.ResultStatus.copy",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس_جلب_ستاتوس": "configwebui.utils.ResultStatus.get_status",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس_جلب_ميساجيس": "configwebui.utils.ResultStatus.get_messages",
    "كونفيجويبوي_وتيلس_نتيجة_ستاتوس_ضبط_ستاتوس": "configwebui.utils.ResultStatus.set_status",
    "كونفيجويبوي_وسير_إعداد": "configwebui.UserConfig",
    "كونفيجويبوي_وسير_إعداد_أضف_بروفيل": "configwebui.UserConfig.add_profile",
    "كونفيجويبوي_وسير_إعداد_أضف_وردير": "configwebui.UserConfig.add_order",
    "كونفيجويبوي_وسير_إعداد_احذف_بروفيل": "configwebui.UserConfig.delete_profile",
    "كونفيجويبوي_وسير_إعداد_افتراضي_ساف_فونك": "configwebui.UserConfig.default_save_func",
    "كونفيجويبوي_وسير_إعداد_افتراضي_يكسترا_فاليداتيون_فونك": "configwebui.UserConfig.default_extra_validation_func",
    "كونفيجويبوي_وسير_إعداد_تشيك": "configwebui.UserConfig.check",
    "كونفيجويبوي_وسير_إعداد_جلب_إعداد": "configwebui.UserConfig.get_config",
    "كونفيجويبوي_وسير_إعداد_جلب_اسم": "configwebui.UserConfig.get_name",
    "كونفيجويبوي_وسير_إعداد_جلب_بروفيل_ناميس": "configwebui.UserConfig.get_profile_names",
    "كونفيجويبوي_وسير_إعداد_جلب_ستشيما": "configwebui.UserConfig.get_schema",
    "كونفيجويبوي_وسير_إعداد_جلب_فريندلي_اسم": "configwebui.UserConfig.get_friendly_name",
    "كونفيجويبوي_وسير_إعداد_جينيرات_افتراضي_جسون": "configwebui.UserConfig.generate_default_json",
    "كونفيجويبوي_وسير_إعداد_حدّث_بروفيل": "configwebui.UserConfig.update_profile",
    "كونفيجويبوي_وسير_إعداد_رينام_بروفيل": "configwebui.UserConfig.rename_profile",
    "كونفيجويبوي_وسير_إعداد_ساف": "configwebui.UserConfig.save",
    "كونفيجويبوي_وسير_إعداد_ضبط_ستشيما": "configwebui.UserConfig.set_schema",
    "كونفيجويبوي_وسير_إعداد_يملك_بروفيل": "configwebui.UserConfig.has_profile",
}

CONFIGWEBUI_LUCIEN_CONSTS = {
    "كونفيجويبوي_إعداد_اب_إعداد_DEBUG": "configwebui.config.AppConfig.DEBUG",
    "كونفيجويبوي_إعداد_اب_إعداد_JSON_AS_ASCII": "configwebui.config.AppConfig.JSON_AS_ASCII",
    "كونفيجويبوي_إعداد_اب_إعداد_سيكريت_KEY": "configwebui.config.AppConfig.SECRET_KEY",
    "كونفيجويبوي_دايمون_CHECK_ينتيرفال": "configwebui.DAEMON_CHECK_INTERVAL",
    "كونفيجويبوي_سيرفير_مهلة": "configwebui.SERVER_TIMEOUT",
    "كونفيجويبوي_وسير_إعداد_افتراضي_بروفيل_NAME": "configwebui.UserConfig.DEFAULT_PROFILE_NAME",
}

IMPORT_MODULES = ['configwebui', 'configwebui.app', 'configwebui.config', 'configwebui.utils']
IMPORT_CHECK = r"(?<![\w.])(?:configwebui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGWEBUI_LUCIEN_HELP = [
    "# configwebui_lucien - مكتبة configwebui للغة APL",
]

_CONFIGWEBUI_LUCIEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configwebui_lucien_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGWEBUI_LUCIEN_CONSTS:
        return CONFIGWEBUI_LUCIEN_CONSTS[word]
    if word in CONFIGWEBUI_LUCIEN_FUNCS:
        return CONFIGWEBUI_LUCIEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGWEBUI_LUCIEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGWEBUI_LUCIEN_TOKEN.sub(_configwebui_lucien_replace, text)
