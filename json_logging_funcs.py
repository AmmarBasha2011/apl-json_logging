"""مولّد تلقائياً — مكتبة json_logging لـ APL.

مكتبة json_logging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_logging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_LOGGING_FUNCS = {
    "جسون_تسجيل_إعداد_روت_لوجير": "json_logging.config_root_logger",
    "جسون_تسجيل_جلب_ريكويست_لوجير": "json_logging.get_request_logger",
    "جسون_تسجيل_جلب_كوريلاتيون_يد": "json_logging.get_correlation_id",
    "جسون_تسجيل_دتو_افتراضي_ريكويست_ريسبونس_DTO": "json_logging.dto.DefaultRequestResponseDTO",
    "جسون_تسجيل_دتو_افتراضي_ريكويست_ريسبونس_DTO_عند_ريكويست_كومبليت": "json_logging.dto.DefaultRequestResponseDTO.on_request_complete",
    "جسون_تسجيل_دتو_ريكويست_ريسبونس_DTO_أساس": "json_logging.dto.RequestResponseDTOBase",
    "جسون_تسجيل_دتو_ريكويست_ريسبونس_DTO_أساس_عند_ريكويست_كومبليت": "json_logging.dto.RequestResponseDTOBase.on_request_complete",
    "جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework_base.BaseAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework_base.BaseAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_أساس_أساس_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_جلب_ريكويست_لوجير": "json_logging.framework_base.BaseAppRequestInstrumentationConfigurator.get_request_logger",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور": "json_logging.framework_base.BaseResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework_base.BaseResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework_base.BaseResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework_base.BaseResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور": "json_logging.framework_base.BaseRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework_base.BaseRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework_base.BaseRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework_base.BaseRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework_base.BaseRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework_base.BaseRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework_base.BaseRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework_base.BaseRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework_base.BaseRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework_base.BaseRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework_base.BaseRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework_base.BaseRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework_base.BaseRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_أساس_أساس_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework_base.BaseRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_أساس_أساس_فراميورك_كونفيجوراتور": "json_logging.framework_base.BaseFrameworkConfigurator",
    "جسون_تسجيل_فراميورك_أساس_أساس_فراميورك_كونفيجوراتور_إعداد": "json_logging.framework_base.BaseFrameworkConfigurator.config",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework.sanic.SanicAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework.sanic.SanicAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_اب_كونفيجوراتور": "json_logging.framework.sanic.SanicAppConfigurator",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_اب_كونفيجوراتور_إعداد": "json_logging.framework.sanic.SanicAppConfigurator.config",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور": "json_logging.framework.sanic.SanicResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework.sanic.SanicResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework.sanic.SanicResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework.sanic.SanicResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور": "json_logging.framework.sanic.SanicRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework.sanic.SanicRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework.sanic.SanicRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_سانيك_سانيك_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework.sanic.SanicRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_سانيك_هل_سانيك_بريسينت": "json_logging.framework.sanic.is_sanic_present",
    "جسون_تسجيل_فراميورك_فاستابي_هل_فاستابي_بريسينت": "json_logging.framework.fastapi.is_fastapi_present",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_JSON_تسجيل_ASGI_ميدليوار": "json_logging.framework.fastapi.implementation.JSONLoggingASGIMiddleware",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_JSON_تسجيل_ASGI_ميدليوار_ديسباتش": "json_logging.framework.fastapi.implementation.JSONLoggingASGIMiddleware.dispatch",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework.fastapi.implementation.FastAPIAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework.fastapi.implementation.FastAPIAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور": "json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework.fastapi.implementation.FastAPIResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_فاستابي_يمبليمينتاتيون_فاست_API_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework.fastapi.implementation.FastAPIRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework.flask.FlaskAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework.flask.FlaskAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور": "json_logging.framework.flask.FlaskResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework.flask.FlaskResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework.flask.FlaskResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework.flask.FlaskResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور": "json_logging.framework.flask.FlaskRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework.flask.FlaskRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework.flask.FlaskRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_فلاسك_فلاسك_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework.flask.FlaskRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_فلاسك_هل_فلاسك_بريسينت": "json_logging.framework.flask.is_flask_present",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework.quart.QuartAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework.quart.QuartAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور": "json_logging.framework.quart.QuartResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework.quart.QuartResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework.quart.QuartResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework.quart.QuartResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور": "json_logging.framework.quart.QuartRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework.quart.QuartRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework.quart.QuartRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework.quart.QuartRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework.quart.QuartRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework.quart.QuartRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework.quart.QuartRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework.quart.QuartRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework.quart.QuartRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework.quart.QuartRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework.quart.QuartRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_كوارت_كوارت_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework.quart.QuartRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_كوارت_هل_كوارت_بريسينت": "json_logging.framework.quart.is_quart_present",
    "جسون_تسجيل_فراميورك_كونيكسيون_اسجي_ASGI_ريسبونس": "json_logging.framework.connexion.asgi.ASGIResponse",
    "جسون_تسجيل_فراميورك_كونيكسيون_اسجي_JSON_تسجيل_كونيكسيون_ASGI_ميدليوار": "json_logging.framework.connexion.asgi.JSONLoggingConnexionASGIMiddleware",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور": "json_logging.framework.connexion.ConnexionAppRequestInstrumentationConfigurator",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_اب_ريكويست_ينسترومينتاتيون_كونفيجوراتور_إعداد": "json_logging.framework.connexion.ConnexionAppRequestInstrumentationConfigurator.config",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور": "json_logging.framework.connexion.ConnexionResponseInfoExtractor",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_ريسبونس_حجم": "json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_response_size",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_ستاتوس_كود": "json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_status_code",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريسبونس_معلومات_يكستراكتور_جلب_كونتينت_نوع": "json_logging.framework.connexion.ConnexionResponseInfoExtractor.get_content_type",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور": "json_logging.framework.connexion.ConnexionRequestInfoExtractor",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_بروتوكول": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_protocol",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريكويست_كلاس_نوع": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_request_class_type",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_بورت": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_port",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_وسير": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_user",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ريموت_يب": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_remote_ip",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كوريلاتيون_يد_ين_ريكويست_كونتيكست": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_correlation_id_in_request_context",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كورينت_ريكويست": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_current_request",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_كونتينت_طول": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_content_length",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_مسار": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_path",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_ميثود": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_method",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_جلب_هتب_هيدير": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.get_http_header",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_سوبورت_جلوبال_ريكويست_وبجيكت": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.support_global_request_object",
    "جسون_تسجيل_فراميورك_كونيكسيون_كونيكسيون_ريكويست_معلومات_يكستراكتور_ضبط_كوريلاتيون_يد": "json_logging.framework.connexion.ConnexionRequestInfoExtractor.set_correlation_id",
    "جسون_تسجيل_فراميورك_كونيكسيون_هل_كونيكسيون_بريسينت": "json_logging.framework.connexion.is_connexion_present",
    "جسون_تسجيل_فراميوركس_ريجيستير_فراميورك_سوبورت": "json_logging.frameworks.register_framework_support",
    "جسون_تسجيل_فورماتيرس_JSON_ريكويست_سجل_فورماتير": "json_logging.formatters.JSONRequestLogFormatter",
    "جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير": "json_logging.formatters.JSONLogFormatter",
    "جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير_جلب_يكسك_فيلدس": "json_logging.formatters.JSONLogFormatter.get_exc_fields",
    "جسون_تسجيل_فورماتيرس_JSON_سجل_فورماتير_فورمات_استثناء": "json_logging.formatters.JSONLogFormatter.format_exception",
    "جسون_تسجيل_فورماتيرس_JSON_سجل_ويب_فورماتير": "json_logging.formatters.JSONLogWebFormatter",
    "جسون_تسجيل_فورماتيرس_أساس_JSON_فورماتير": "json_logging.formatters.BaseJSONFormatter",
    "جسون_تسجيل_فورماتيرس_أساس_JSON_فورماتير_فورمات": "json_logging.formatters.BaseJSONFormatter.format",
    "جسون_تسجيل_وتيل_بارس_صحيح": "json_logging.util.parse_int",
    "جسون_تسجيل_وتيل_جلب_ليبراري_لوجير": "json_logging.util.get_library_logger",
    "جسون_تسجيل_وتيل_حدّث_فورماتير_فور_كل_لوجيرس": "json_logging.util.update_formatter_for_all_loggers",
    "جسون_تسجيل_وتيل_حدّث_فورماتير_فور_لوجيرس": "json_logging.util.update_formatter_for_loggers",
    "جسون_تسجيل_وتيل_ريكويست_وتيل": "json_logging.util.RequestUtil",
    "جسون_تسجيل_وتيل_ريكويست_وتيل_جلب_ريكويست_فروم_استدعاء_ستاك": "json_logging.util.RequestUtil.get_request_from_call_stack",
    "جسون_تسجيل_وتيل_ريكويست_وتيل_جلب_كوريلاتيون_يد": "json_logging.util.RequestUtil.get_correlation_id",
    "جسون_تسجيل_وتيل_فاليدات_سوبكلاس": "json_logging.util.validate_subclass",
    "جسون_تسجيل_وتيل_هل_نوت_طابق_أي_باتيرن": "json_logging.util.is_not_match_any_pattern",
    "جسون_تسجيل_وتيل_هل_ينف_فار_توجل": "json_logging.util.is_env_var_toggle",
    "جسون_تسجيل_وتيل_يبوتش_نانو_ثانية": "json_logging.util.epoch_nano_second",
    "جسون_تسجيل_وتيل_يسو_وقت_فورمات": "json_logging.util.iso_time_format",
    "جسون_تسجيل_ينيت_ريكويست_ينسترومينت": "json_logging.init_request_instrument",
    "جسون_تسجيل_ينيت_سانيك": "json_logging.init_sanic",
    "جسون_تسجيل_ينيت_فاستابي": "json_logging.init_fastapi",
    "جسون_تسجيل_ينيت_فلاسك": "json_logging.init_flask",
    "جسون_تسجيل_ينيت_كوارت": "json_logging.init_quart",
    "جسون_تسجيل_ينيت_كونيكسيون": "json_logging.init_connexion",
    "جسون_تسجيل_ينيت_نون_ويب": "json_logging.init_non_web",
}

JSON_LOGGING_CONSTS = {
    "جسون_تسجيل_EMPTY_VALUE": "json_logging.EMPTY_VALUE",
    "جسون_تسجيل_إنشاء_كوريلاتيون_ID_IF_NOT_يكسيستس": "json_logging.CREATE_CORRELATION_ID_IF_NOT_EXISTS",
    "جسون_تسجيل_فراميوركس_ينابل_JSON_تسجيل_DEBUG": "json_logging.frameworks.ENABLE_JSON_LOGGING_DEBUG",
    "جسون_تسجيل_كوريلاتيون_ID_FIELD": "json_logging.CORRELATION_ID_FIELD",
    "جسون_تسجيل_كومبونينت_ID": "json_logging.COMPONENT_ID",
    "جسون_تسجيل_كومبونينت_NAME": "json_logging.COMPONENT_NAME",
    "جسون_تسجيل_كومبونينت_ينستانك_INDEX": "json_logging.COMPONENT_INSTANCE_INDEX",
    "جسون_تسجيل_ينابل_JSON_تسجيل": "json_logging.ENABLE_JSON_LOGGING",
    "جسون_تسجيل_ينابل_JSON_تسجيل_DEBUG": "json_logging.ENABLE_JSON_LOGGING_DEBUG",
}

IMPORT_MODULES = ['json_logging', 'json_logging.dto', 'json_logging.formatters', 'json_logging.framework.connexion', 'json_logging.framework.connexion.asgi', 'json_logging.framework.fastapi', 'json_logging.framework.fastapi.implementation', 'json_logging.framework.flask', 'json_logging.framework.quart', 'json_logging.framework.sanic', 'json_logging.framework_base', 'json_logging.frameworks', 'json_logging.util']
IMPORT_CHECK = r"(?<![\w.])(?:json_logging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_LOGGING_HELP = [
    "# json_logging - مكتبة json_logging للغة APL",
]

_JSON_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_LOGGING_CONSTS:
        return JSON_LOGGING_CONSTS[word]
    if word in JSON_LOGGING_FUNCS:
        return JSON_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_LOGGING_TOKEN.sub(_json_logging_replace, text)
