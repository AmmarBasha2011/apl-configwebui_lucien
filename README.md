# مكتبة configwebui_lucien للغة APL

مكتبة configwebui للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `configwebui`.

## التثبيت

```
عمار مكتبة تحميل configwebui_lucien
```

أو من داخل مشروعك:

```apl
استورد configwebui
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `configwebui`، فلازم تكون متسطبة:

```
pip install configwebui-lucien
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 62، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونفيجويبوي_إعداد_اب_إعداد` | `configwebui.config.AppConfig` | دالة |
| `كونفيجويبوي_إعداد_يديتور` | `configwebui.ConfigEditor` | دالة |
| `كونفيجويبوي_إعداد_يديتور_أضف_وسير_إعداد` | `configwebui.ConfigEditor.add_user_config` | دالة |
| `كونفيجويبوي_إعداد_يديتور_إيقاف_سيرفير` | `configwebui.ConfigEditor.stop_server` | دالة |
| `كونفيجويبوي_إعداد_يديتور_احذف_وسير_إعداد` | `configwebui.ConfigEditor.delete_user_config` | دالة |
| `كونفيجويبوي_إعداد_يديتور_افتراضي_مين_ينتري` | `configwebui.ConfigEditor.default_main_entry` | دالة |
| `كونفيجويبوي_إعداد_يديتور_بدء_سيرفير` | `configwebui.ConfigEditor.start_server` | دالة |
| `كونفيجويبوي_إعداد_يديتور_جلب_وسير_إعداد` | `configwebui.ConfigEditor.get_user_config` | دالة |
| `كونفيجويبوي_إعداد_يديتور_جلب_وسير_إعداد_ناميس` | `configwebui.ConfigEditor.get_user_config_names` | دالة |
| `كونفيجويبوي_إعداد_يديتور_شغّل` | `configwebui.ConfigEditor.run` | دالة |
| `كونفيجويبوي_إعداد_يديتور_كلين_وب` | `configwebui.ConfigEditor.clean_up` | دالة |
| `كونفيجويبوي_إعداد_يديتور_لاونتش_مين_ينتري` | `configwebui.ConfigEditor.launch_main_entry` | دالة |
| `كونفيجويبوي_اب_امسح_تيرمينال_اوتبوت` | `configwebui.app.clear_terminal_output` | دالة |
| `كونفيجويبوي_اب_جلب_تيرمينال_اوتبوت` | `configwebui.app.get_terminal_output` | دالة |
| `كونفيجويبوي_اب_شوتدون` | `configwebui.app.shutdown` | دالة |
| `كونفيجويبوي_اب_فهرس` | `configwebui.app.index` | دالة |
| `كونفيجويبوي_اب_كاتش_كل` | `configwebui.app.catch_all` | دالة |
| `كونفيجويبوي_اب_لاونتش` | `configwebui.app.launch` | دالة |
| `كونفيجويبوي_اب_وسير_إعداد_ابي` | `configwebui.app.user_config_api` | دالة |
| `كونفيجويبوي_اب_وسير_إعداد_باج` | `configwebui.app.user_config_page` | دالة |
| `كونفيجويبوي_اب_وسير_إعداد_فهرس` | `configwebui.app.user_config_index` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير` | `configwebui.utils.ProgramRunner` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_امسح` | `configwebui.utils.ProgramRunner.clear` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_انتظار_فور_اربط` | `configwebui.utils.ProgramRunner.wait_for_join` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_اوتبوت` | `configwebui.utils.ProgramRunner.get_output` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_خطأ` | `configwebui.utils.ProgramRunner.get_error` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_ريس` | `configwebui.utils.ProgramRunner.get_res` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_جلب_كومبينيد_اوتبوت` | `configwebui.utils.ProgramRunner.get_combined_output` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_شغّل` | `configwebui.utils.ProgramRunner.run` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_شغّل_ين_سيبارات_كونتيكست` | `configwebui.utils.ProgramRunner.run_in_separate_context` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_كابتور_اوتبوت` | `configwebui.utils.ProgramRunner.capture_output` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_هل_رونينج` | `configwebui.utils.ProgramRunner.is_running` | دالة |
| `كونفيجويبوي_وتيلس_بروجرام_رونير_يملك_وارنينج` | `configwebui.utils.ProgramRunner.has_warning` | دالة |
| `كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق` | `configwebui.utils.ThreadOutputStream` | دالة |
| `كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_أضف_تدفق` | `configwebui.utils.ThreadOutputStream.add_stream` | دالة |
| `كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_أضف_شاريد_تدفق` | `configwebui.utils.ThreadOutputStream.add_shared_stream` | دالة |
| `كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_اكتب` | `configwebui.utils.ThreadOutputStream.write` | دالة |
| `كونفيجويبوي_وتيلس_ثريد_اوتبوت_تدفق_فلوش` | `configwebui.utils.ThreadOutputStream.flush` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس` | `configwebui.utils.ResultStatus` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس_أضف_ميساج` | `configwebui.utils.ResultStatus.add_message` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس_انسخ` | `configwebui.utils.ResultStatus.copy` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس_جلب_ستاتوس` | `configwebui.utils.ResultStatus.get_status` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس_جلب_ميساجيس` | `configwebui.utils.ResultStatus.get_messages` | دالة |
| `كونفيجويبوي_وتيلس_نتيجة_ستاتوس_ضبط_ستاتوس` | `configwebui.utils.ResultStatus.set_status` | دالة |
| `كونفيجويبوي_وسير_إعداد` | `configwebui.UserConfig` | دالة |
| `كونفيجويبوي_وسير_إعداد_أضف_بروفيل` | `configwebui.UserConfig.add_profile` | دالة |
| `كونفيجويبوي_وسير_إعداد_أضف_وردير` | `configwebui.UserConfig.add_order` | دالة |
| `كونفيجويبوي_وسير_إعداد_احذف_بروفيل` | `configwebui.UserConfig.delete_profile` | دالة |
| `كونفيجويبوي_وسير_إعداد_افتراضي_ساف_فونك` | `configwebui.UserConfig.default_save_func` | دالة |
| `كونفيجويبوي_وسير_إعداد_افتراضي_يكسترا_فاليداتيون_فونك` | `configwebui.UserConfig.default_extra_validation_func` | دالة |
| `كونفيجويبوي_وسير_إعداد_تشيك` | `configwebui.UserConfig.check` | دالة |
| `كونفيجويبوي_وسير_إعداد_جلب_إعداد` | `configwebui.UserConfig.get_config` | دالة |
| `كونفيجويبوي_وسير_إعداد_جلب_اسم` | `configwebui.UserConfig.get_name` | دالة |
| `كونفيجويبوي_وسير_إعداد_جلب_بروفيل_ناميس` | `configwebui.UserConfig.get_profile_names` | دالة |
| `كونفيجويبوي_وسير_إعداد_جلب_ستشيما` | `configwebui.UserConfig.get_schema` | دالة |
| `كونفيجويبوي_وسير_إعداد_جلب_فريندلي_اسم` | `configwebui.UserConfig.get_friendly_name` | دالة |
| `كونفيجويبوي_وسير_إعداد_جينيرات_افتراضي_جسون` | `configwebui.UserConfig.generate_default_json` | دالة |
| `كونفيجويبوي_وسير_إعداد_حدّث_بروفيل` | `configwebui.UserConfig.update_profile` | دالة |
| `كونفيجويبوي_وسير_إعداد_رينام_بروفيل` | `configwebui.UserConfig.rename_profile` | دالة |
| `كونفيجويبوي_وسير_إعداد_ساف` | `configwebui.UserConfig.save` | دالة |
| `كونفيجويبوي_وسير_إعداد_ضبط_ستشيما` | `configwebui.UserConfig.set_schema` | دالة |
| `كونفيجويبوي_وسير_إعداد_يملك_بروفيل` | `configwebui.UserConfig.has_profile` | دالة |
| `كونفيجويبوي_إعداد_اب_إعداد_DEBUG` | `configwebui.config.AppConfig.DEBUG` | ثابت |
| `كونفيجويبوي_إعداد_اب_إعداد_JSON_AS_ASCII` | `configwebui.config.AppConfig.JSON_AS_ASCII` | ثابت |
| `كونفيجويبوي_إعداد_اب_إعداد_سيكريت_KEY` | `configwebui.config.AppConfig.SECRET_KEY` | ثابت |
| `كونفيجويبوي_دايمون_CHECK_ينتيرفال` | `configwebui.DAEMON_CHECK_INTERVAL` | ثابت |
| `كونفيجويبوي_سيرفير_مهلة` | `configwebui.SERVER_TIMEOUT` | ثابت |
| `كونفيجويبوي_وسير_إعداد_افتراضي_بروفيل_NAME` | `configwebui.UserConfig.DEFAULT_PROFILE_NAME` | ثابت |
