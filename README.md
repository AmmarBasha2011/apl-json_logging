Last updated: 2026-12-04

# مكتبة json_logging للغة APL

مكتبة json_logging للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_logging`.

## التثبيت

```
عمار مكتبة تحميل json_logging
```

أو من داخل مشروعك:

```apl
استورد json_logging
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_logging`، فلازم تكون متسطبة:

```
pip install json-logging
```

## الكلمات اللي بتضيفها

**177 عنصراً عربياً** (الدوال: 168، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_تسجيل_إعداد_روت_لوجير` | `json_logging.config_root_logger` | دالة |
| `جسون_تسجيل_جلب_ريكويست_لوجير` | `json_logging.get_request_logger` | دالة |
| `جسون_تسجيل_جلب_كوريلاتيون_يد` | `json_logging.get_correlation_id` | دالة |
| `جسون_تسجيل_دتو_افتراضي_ريكويست_ريسبونس_DTO` | `json_logging.dto.DefaultRequestResponseDTO` | دالة |
| `جسون_تسجيل_دتو_افتراضي_ريكويست_ريسبونس_DTO_عند_ريكويست_كومبليت` | `json_logging.dto.DefaultRequestResponseDTO.on_request_complete` | دالة |
| `جسون_تسجيل_دتو_ريكويست_ريسبونس_DTO_أساس` | `json_logging.dto.RequestResponseDTOBase` | دالة |
| `جسون_تسجيل_دتو_ريكويست_ريسبونس_DTO_أساس_عند_ريكويست_كومبليت` | `json_logging.dto.RequestResponseDTOBase.on_request_complete` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework_base.BaseAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework_base.BaseAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_جلب_ريكويست_لوجير` | `json_logging.framework_base.BaseAppRequestInstrumentationConfigurator.get_request_logger` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework_base.BaseResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework_base.BaseResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework_base.BaseResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework_base.BaseResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور` | `json_logging.framework_base.BaseRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework_base.BaseRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework_base.BaseRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework_base.BaseRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework_base.BaseRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework_base.BaseRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework_base.BaseRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework_base.BaseRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework_base.BaseRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework_base.BaseRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework_base.BaseRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework_base.BaseRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework_base.BaseRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework_base.BaseRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_فراميورك_كونفيجوراتور` | `json_logging.framework_base.BaseFrameworkConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_أساس_أساس_فراميورك_كونفيجوراتور_إعداد` | `json_logging.framework_base.BaseFrameworkConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework.sanic.SanicAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework.sanic.SanicAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_اب_كونفيجوراتور` | `json_logging.framework.sanic.SanicAppConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_اب_كونفيجوراتور_إعداد` | `json_logging.framework.sanic.SanicAppConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework.sanic.SanicResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework.sanic.SanicResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework.sanic.SanicResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework.sanic.SanicResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور` | `json_logging.framework.sanic.SanicRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework.sanic.SanicRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework.sanic.SanicRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework.sanic.SanicRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_سانيك_هل_سانيك_بريسينت` | `json_logging.framework.sanic.is_sanic_present` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_هل_فاستابي_بريسينت` | `json_logging.framework.fastapi.is_fastapi_present` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_JSON_تسجيل_ASGI_ميدليوار` | `json_logging.framework.fastapi.implementation.JSONLoggingASGIMiddleware` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_JSON_تسجيل_ASGI_ميدليوار_ديسباتش` | `json_logging.framework.fastapi.implementation.JSONLoggingASGIMiddleware.dispatch` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework.fastapi.implementation.FastAPIAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework.fastapi.implementation.FastAPIAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework.flask.FlaskAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework.flask.FlaskAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework.flask.FlaskResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework.flask.FlaskResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework.flask.FlaskResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework.flask.FlaskResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور` | `json_logging.framework.flask.FlaskRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework.flask.FlaskRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework.flask.FlaskRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework.flask.FlaskRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_فلاسك_هل_فلاسك_بريسينت` | `json_logging.framework.flask.is_flask_present` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework.quart.QuartAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework.quart.QuartAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework.quart.QuartResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework.quart.QuartResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework.quart.QuartResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework.quart.QuartResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور` | `json_logging.framework.quart.QuartRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework.quart.QuartRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework.quart.QuartRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework.quart.QuartRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_كوارت_هل_كوارت_بريسينت` | `json_logging.framework.quart.is_quart_present` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_اسجي_ASGI_ريسبونس` | `json_logging.framework.connexion.asgi.ASGIResponse` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_اسجي_JSON_تسجيل_كونيكسيون_ASGI_ميدليوار` | `json_logging.framework.connexion.asgi.JSONLoggingConnexionASGIMiddleware` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور` | `json_logging.framework.connexion.ConnexionAppRequestInstrumentationConfigurator` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد` | `json_logging.framework.connexion.ConnexionAppRequestInstrumentationConfigurator.config` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور` | `json_logging.framework.connexion.ConnexionResponseInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم` | `json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_response_size` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود` | `json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_status_code` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع` | `json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_content_type` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_protocol` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_request_class_type` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_port` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_user` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_ip` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_correlation_id_in_request_context` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_current_request` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_content_length` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_مسار` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_path` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ميثود` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_method` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_http_header` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.support_global_request_object` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد` | `json_logging.framework.connexion.ConnexionRequestInfoExtractor.set_correlation_id` | دالة |
| `جسون_تسجيل_فراميورك_كونيكسيون_هل_كونيكسيون_بريسينت` | `json_logging.framework.connexion.is_connexion_present` | دالة |
| `جسون_تسجيل_فراميوركس_ريجيستير_فراميورك_سوبورت` | `json_logging.frameworks.register_framework_support` | دالة |
| `جسون_تسجيل_فورماتيرس_JSON_ريكويست_سجل_فورماتير` | `json_logging.formatters.JSONRequestLogFormatter` | دالة |
| `جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير` | `json_logging.formatters.JSONLogFormatter` | دالة |
| `جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير_جلب_يكسك_فيلدس` | `json_logging.formatters.JSONLogFormatter.get_exc_fields` | دالة |
| `جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير_فورمات_استثناء` | `json_logging.formatters.JSONLogFormatter.format_exception` | دالة |
| `جسون_تسجيل_فورماتيرس_JSON_سجل_ويب_فورماتير` | `json_logging.formatters.JSONLogWebFormatter` | دالة |
| `جسون_تسجيل_فورماتيرس_أساس_JSON_فورماتير` | `json_logging.formatters.BaseJSONFormatter` | دالة |
| `جسون_تسجيل_فورماتيرس_أساس_JSON_فورماتير_فورمات` | `json_logging.formatters.BaseJSONFormatter.format` | دالة |
| `جسون_تسجيل_وتيل_بارس_صحيح` | `json_logging.util.parse_int` | دالة |
| `جسون_تسجيل_وتيل_جلب_ليبراري_لوجير` | `json_logging.util.get_library_logger` | دالة |
| `جسون_تسجيل_وتيل_حدّث_فورماتير_فور_كل_لوجيرس` | `json_logging.util.update_formatter_for_all_loggers` | دالة |
| `جسون_تسجيل_وتيل_حدّث_فورماتير_فور_لوجيرس` | `json_logging.util.update_formatter_for_loggers` | دالة |
| `جسون_تسجيل_وتيل_ريكويست_وتيل` | `json_logging.util.RequestUtil` | دالة |
| `جسون_تسجيل_وتيل_ريكويست_وتيل_جلب_ريكويست_فروم_استدعاء_ستاك` | `json_logging.util.RequestUtil.get_request_from_call_stack` | دالة |
| `جسون_تسجيل_وتيل_ريكويست_وتيل_جلب_كوريلاتيون_يد` | `json_logging.util.RequestUtil.get_correlation_id` | دالة |
| `جسون_تسجيل_وتيل_فاليدات_سوبكلاس` | `json_logging.util.validate_subclass` | دالة |
| `جسون_تسجيل_وتيل_هل_نوت_طابق_أي_باتيرن` | `json_logging.util.is_not_match_any_pattern` | دالة |
| `جسون_تسجيل_وتيل_هل_ينف_فار_توجل` | `json_logging.util.is_env_var_toggle` | دالة |
| `جسون_تسجيل_وتيل_يبوتش_نانو_ثانية` | `json_logging.util.epoch_nano_second` | دالة |
| `جسون_تسجيل_وتيل_يسو_وقت_فورمات` | `json_logging.util.iso_time_format` | دالة |
| `جسون_تسجيل_ينيت_ريكويست_ينسترومينت` | `json_logging.init_request_instrument` | دالة |
| `جسون_تسجيل_ينيت_سانيك` | `json_logging.init_sanic` | دالة |
| `جسون_تسجيل_ينيت_فاستابي` | `json_logging.init_fastapi` | دالة |
| `جسون_تسجيل_ينيت_فلاسك` | `json_logging.init_flask` | دالة |
| `جسون_تسجيل_ينيت_كوارت` | `json_logging.init_quart` | دالة |
| `جسون_تسجيل_ينيت_كونيكسيون` | `json_logging.init_connexion` | دالة |
| `جسون_تسجيل_ينيت_نون_ويب` | `json_logging.init_non_web` | دالة |
| `جسون_تسجيل_EMPTY_VALUE` | `json_logging.EMPTY_VALUE` | ثابت |
| `جسون_تسجيل_إنشاء_كوريلاتيون_ID_IF_NOT_يكسيستس` | `json_logging.CREATE_CORRELATION_ID_IF_NOT_EXISTS` | ثابت |
| `جسون_تسجيل_فراميوركس_ينابل_JSON_تسجيل_DEBUG` | `json_logging.frameworks.ENABLE_JSON_LOGGING_DEBUG` | ثابت |
| `جسون_تسجيل_كوريلاتيون_ID_FIELD` | `json_logging.CORRELATION_ID_FIELD` | ثابت |
| `جسون_تسجيل_كومبونينت_ID` | `json_logging.COMPONENT_ID` | ثابت |
| `جسون_تسجيل_كومبونينت_NAME` | `json_logging.COMPONENT_NAME` | ثابت |
| `جسون_تسجيل_كومبونينت_ينستانك_INDEX` | `json_logging.COMPONENT_INSTANCE_INDEX` | ثابت |
| `جسون_تسجيل_ينابل_JSON_تسجيل` | `json_logging.ENABLE_JSON_LOGGING` | ثابت |
| `جسون_تسجيل_ينابل_JSON_تسجيل_DEBUG` | `json_logging.ENABLE_JSON_LOGGING_DEBUG` | ثابت |
