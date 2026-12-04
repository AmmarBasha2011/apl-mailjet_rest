"""مولّد تلقائياً — مكتبة mailjet_rest لـ APL.

مكتبة mailjet_rest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailjet_rest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILJET_REST_FUNCS = {
    "ميلجيت_ريست_أنواع_V_1_تيمبلات_بيلود": "mailjet_rest.types.V1TemplatePayload",
    "ميلجيت_ريست_أنواع_ابي_قائمة_ريسبونس": "mailjet_rest.types.ApiListResponse",
    "ميلجيت_ريست_أنواع_اتاتشمينت": "mailjet_rest.types.Attachment",
    "ميلجيت_ريست_أنواع_تيمبلات_كونتينت_بيلود": "mailjet_rest.types.TemplateContentPayload",
    "ميلجيت_ريست_أنواع_سيند_V_31_بيلود": "mailjet_rest.types.SendV31Payload",
    "ميلجيت_ريست_أنواع_سيند_V_31_خطأ_عنصر": "mailjet_rest.types.SendV31ErrorItem",
    "ميلجيت_ريست_أنواع_سيند_V_31_ريسبونس": "mailjet_rest.types.SendV31Response",
    "ميلجيت_ريست_أنواع_سيند_V_31_ريسيبينت_نتيجة": "mailjet_rest.types.SendV31RecipientResult",
    "ميلجيت_ريست_أنواع_سيند_V_31_ميساج": "mailjet_rest.types.SendV31Message",
    "ميلجيت_ريست_أنواع_سيند_V_31_ميساج_نتيجة": "mailjet_rest.types.SendV31MessageResult",
    "ميلجيت_ريست_أنواع_كونتاكت_بيلود": "mailjet_rest.types.ContactPayload",
    "ميلجيت_ريست_أنواع_كونتاكت_ريكورد": "mailjet_rest.types.ContactRecord",
    "ميلجيت_ريست_أنواع_كونتاكت_قائمة_سوبسكريبتيون": "mailjet_rest.types.ContactListSubscription",
    "ميلجيت_ريست_أنواع_ماناج_كثير_كونتاكتس_بيلود": "mailjet_rest.types.ManageManyContactsPayload",
    "ميلجيت_ريست_أنواع_ماناج_كثير_كونتاكتس_عنصر": "mailjet_rest.types.ManageManyContactsItem",
    "ميلجيت_ريست_أنواع_يفينت_رد_نداء_ورل_بيلود": "mailjet_rest.types.EventCallbackUrlPayload",
    "ميلجيت_ريست_أنواع_يميل_ادريس": "mailjet_rest.types.EmailAddress",
    "ميلجيت_ريست_إعداد_إعداد": "mailjet_rest.config.Config",
    "ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير": "mailjet_rest.builders.TemplateContentBuilder",
    "ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_بويلد": "mailjet_rest.builders.TemplateContentBuilder.build",
    "ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_ضبط_كونتينت": "mailjet_rest.builders.TemplateContentBuilder.set_content",
    "ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_ضبط_ميتا": "mailjet_rest.builders.TemplateContentBuilder.set_meta",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير": "mailjet_rest.builders.SendPayloadBuilder",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_أضف_ميساج": "mailjet_rest.builders.SendPayloadBuilder.add_message",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_بويلد": "mailjet_rest.builders.SendPayloadBuilder.build",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_ضبط_جلوبالس": "mailjet_rest.builders.SendPayloadBuilder.set_globals",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_ضبط_ساندبوكس_نمط": "mailjet_rest.builders.SendPayloadBuilder.set_sandbox_mode",
    "ميلجيت_ريست_بويلديرس_مقطّع_ستريمير": "mailjet_rest.builders.ChunkedStreamer",
    "ميلجيت_ريست_بويلديرس_مقطّع_ستريمير_ينكود_ملف": "mailjet_rest.builders.ChunkedStreamer.encode_file",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير": "mailjet_rest.builders.MessageBuilder",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_بك": "mailjet_rest.builders.MessageBuilder.add_bcc",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_ريسيبينت": "mailjet_rest.builders.MessageBuilder.add_recipient",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_ك": "mailjet_rest.builders.MessageBuilder.add_cc",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_اتاتش_ملف": "mailjet_rest.builders.MessageBuilder.attach_file",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_اتاتش_ينلين": "mailjet_rest.builders.MessageBuilder.attach_inline",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_بويلد": "mailjet_rest.builders.MessageBuilder.build",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_تراكينج": "mailjet_rest.builders.MessageBuilder.set_tracking",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_تيمبلات": "mailjet_rest.builders.MessageBuilder.set_template",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_ريبلي_إلى": "mailjet_rest.builders.MessageBuilder.set_reply_to",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_سوبجيكت": "mailjet_rest.builders.MessageBuilder.set_subject",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_سيندير": "mailjet_rest.builders.MessageBuilder.set_sender",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_فاريابليس": "mailjet_rest.builders.MessageBuilder.set_variables",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_قائمة_ونسوبسكريب": "mailjet_rest.builders.MessageBuilder.set_list_unsubscribe",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_كوستوم_يد": "mailjet_rest.builders.MessageBuilder.set_custom_id",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_كونتينت": "mailjet_rest.builders.MessageBuilder.set_content",
    "ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_يفينت_بيلود": "mailjet_rest.builders.MessageBuilder.set_event_payload",
    "ميلجيت_ريست_راوتيس_راوت": "mailjet_rest.routes.Route",
    "ميلجيت_ريست_كلينت_أساس_كلينت": "mailjet_rest.client.BaseClient",
    "ميلجيت_ريست_كلينت_اسينك_كلينت": "mailjet_rest.client.AsyncClient",
    "ميلجيت_ريست_كلينت_اسينك_كلينت_أغلق": "mailjet_rest.client.AsyncClient.close",
    "ميلجيت_ريست_كلينت_اسينك_كلينت_ابي_استدعاء": "mailjet_rest.client.AsyncClient.api_call",
    "ميلجيت_ريست_كلينت_اسينك_كلينت_اكلوس": "mailjet_rest.client.AsyncClient.aclose",
    "ميلجيت_ريست_كلينت_اسينك_كلينت_بينج": "mailjet_rest.client.AsyncClient.ping",
    "ميلجيت_ريست_كلينت_بارس_ريسبونس": "mailjet_rest.client.parse_response",
    "ميلجيت_ريست_كلينت_تسجيل_هاندلير": "mailjet_rest.client.logging_handler",
    "ميلجيت_ريست_كلينت_كلينت": "mailjet_rest.client.Client",
    "ميلجيت_ريست_كلينت_كلينت_أغلق": "mailjet_rest.client.Client.close",
    "ميلجيت_ريست_كلينت_كلينت_ابي_استدعاء": "mailjet_rest.client.Client.api_call",
    "ميلجيت_ريست_كلينت_كلينت_بينج": "mailjet_rest.client.Client.ping",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_بارس_إعادة_محاولة_بعد_هتب_تاريخ": "mailjet_rest.utils.retry.parse_retry_after_http_date",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_تذبذب_إعادة_محاولة": "mailjet_rest.utils.retry.JitterRetry",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_تذبذب_إعادة_محاولة_جلب_باكوف_وقت": "mailjet_rest.utils.retry.JitterRetry.get_backoff_time",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_ريسيت_تدفق_بوينتيرس": "mailjet_rest.utils.retry.reset_stream_pointers",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_سنابشوت_تدفق_وفسيتس": "mailjet_rest.utils.retry.snapshot_stream_offsets",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_شغّل_اسينك_ويث_ريتريس": "mailjet_rest.utils.retry.run_async_with_retries",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_كومبوت_إعادة_محاولة_تأخير": "mailjet_rest.utils.retry.compute_retry_delay",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_بويلد_سل_كونتيكست_ويث_سيرت": "mailjet_rest.utils.transport_security.build_ssl_context_with_cert",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_بويلد_هتبكس_2_ترانسبورت": "mailjet_rest.utils.transport_security.build_httpx2_transport",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_جلب_سيكور_سل_كونتيكست": "mailjet_rest.utils.transport_security.get_secure_ssl_context",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_ريسولف_تلس_فيريفي": "mailjet_rest.utils.transport_security.resolve_tls_verify",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكريت_اوث": "mailjet_rest.utils.transport_security.SecretAuth",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير": "mailjet_rest.utils.transport_security.SecureHTTPAdapter",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_بروكسي_ماناجير_فور": "mailjet_rest.utils.transport_security.SecureHTTPAdapter.proxy_manager_for",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_سيرت_فيريفي": "mailjet_rest.utils.transport_security.SecureHTTPAdapter.cert_verify",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_ينيت_بولماناجير": "mailjet_rest.utils.transport_security.SecureHTTPAdapter.init_poolmanager",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_كويرك_هتبكس_2_مهلة": "mailjet_rest.utils.transport_security.coerce_httpx2_timeout",
    "ميلجيت_ريست_وتيلس_تيليميتري_ريكورد_ديبوج_تيليميتري": "mailjet_rest.utils.telemetry.record_debug_telemetry",
    "ميلجيت_ريست_وتيلس_تيليميتري_سجل_ابي_ريسبونس": "mailjet_rest.utils.telemetry.log_api_response",
    "ميلجيت_ريست_وتيلس_تيليميتري_يكستراكت_تيليميتري": "mailjet_rest.utils.telemetry.extract_telemetry",
    "ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي": "mailjet_rest.utils.guardrails.RedactingFilter",
    "ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي_صفّي": "mailjet_rest.utils.guardrails.RedactingFilter.filter",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد": "mailjet_rest.utils.guardrails.SecurityGuard",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_اناليز_هتمل_سافيتي": "mailjet_rest.utils.guardrails.SecurityGuard.analyze_html_safety",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_ريكويست_سيكوريتي": "mailjet_rest.utils.guardrails.SecurityGuard.check_request_security",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_كونترول_تشاراكتيرس": "mailjet_rest.utils.guardrails.SecurityGuard.check_control_characters",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_ملف_حجم": "mailjet_rest.utils.guardrails.SecurityGuard.check_file_size",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_جينيرات_بيلود_فينجيربرينت": "mailjet_rest.utils.guardrails.SecurityGuard.generate_payload_fingerprint",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_ريسولف_تلس_فيريفي": "mailjet_rest.utils.guardrails.SecurityGuard.resolve_tls_verify",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_سجل_تراك": "mailjet_rest.utils.guardrails.SecurityGuard.sanitize_log_trace",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_سيجمينت": "mailjet_rest.utils.guardrails.SecurityGuard.sanitize_segment",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_هيديرس": "mailjet_rest.utils.guardrails.SecurityGuard.sanitize_headers",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_صفّي_ساف_كوارجس": "mailjet_rest.utils.guardrails.SecurityGuard.filter_safe_kwargs",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_إعداد_ورل": "mailjet_rest.utils.guardrails.SecurityGuard.validate_config_url",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_اتاتشمينت_مسار": "mailjet_rest.utils.guardrails.SecurityGuard.validate_attachment_path",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_اند_كويرك_اوث": "mailjet_rest.utils.guardrails.SecurityGuard.validate_and_coerce_auth",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_تارجيت_ورل": "mailjet_rest.utils.guardrails.SecurityGuard.validate_target_url",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_مهلة": "mailjet_rest.utils.guardrails.SecurityGuard.validate_timeout",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_مولتيبارت_فيليس": "mailjet_rest.utils.guardrails.SecurityGuard.validate_multipart_files",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_نورماليز_دومين": "mailjet_rest.utils.guardrails.SecurityGuard.normalize_domain",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_ينابل_اوديت_تسجيل": "mailjet_rest.utils.guardrails.SecurityGuard.enable_audit_logging",
    "ميلجيت_ريست_وتيلس_راوتينج_بارس_تدفق_باج": "mailjet_rest.utils.routing.parse_stream_page",
    "ميلجيت_ريست_وتيلس_راوتينج_بريبار_استدعاء_بيلود_اند_هيديرس": "mailjet_rest.utils.routing.prepare_call_payload_and_headers",
    "ميلجيت_ريست_وتيلس_راوتينج_بويلد_يندبوينت_هيديرس": "mailjet_rest.utils.routing.build_endpoint_headers",
    "ميلجيت_ريست_وتيلس_راوتينج_بويلد_يندبوينت_ورل": "mailjet_rest.utils.routing.build_endpoint_url",
    "ميلجيت_ريست_وتيلس_راوتينج_ريسولف_ديناميك_راوت": "mailjet_rest.utils.routing.resolve_dynamic_route",
    "ميلجيت_ريست_وتيلس_راوتينج_ريسولف_ريجيستري_راوت": "mailjet_rest.utils.routing.resolve_registry_route",
    "ميلجيت_ريست_وتيلس_راوتينج_فاليدات_تدفق_ارجس": "mailjet_rest.utils.routing.validate_stream_args",
    "ميلجيت_ريست_وتيلس_راوتينج_قسّم_يندبوينت_أجزاء": "mailjet_rest.utils.routing.split_endpoint_parts",
    "ميلجيت_ريست_وتيلس_راوتينج_كاست_كويري_بارام": "mailjet_rest.utils.routing.cast_query_param",
    "ميلجيت_ريست_وتيلس_راوتينج_نورماليز_تدفق_فيلتيرس": "mailjet_rest.utils.routing.normalize_stream_filters",
    "ميلجيت_ريست_وتيلس_راوتينج_يكستيرنال_ستاكليفيل": "mailjet_rest.utils.routing.external_stacklevel",
    "ميلجيت_ريست_وتيلس_راوتينج_يميت_ديبريكاتيون_يف_نيديد": "mailjet_rest.utils.routing.emit_deprecation_if_needed",
    "ميلجيت_ريست_وتيلس_فيرسيون_بارس_سيمفير_تريبليت": "mailjet_rest.utils.version.parse_semver_triplet",
    "ميلجيت_ريست_وتيلس_فيرسيون_جلب_فيرسيون": "mailjet_rest.utils.version.get_version",
    "ميلجيت_ريست_وتيلس_فيرسيون_كلين_فيرسيون": "mailjet_rest.utils.version.clean_version",
    "ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_تشيك_ملف_حجم": "mailjet_rest.utils.filesystem_security.check_file_size",
    "ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_فاليدات_اتاتشمينت_مسار": "mailjet_rest.utils.filesystem_security.validate_attachment_path",
    "ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_فاليدات_مولتيبارت_فيليس": "mailjet_rest.utils.filesystem_security.validate_multipart_files",
    "ميلجيت_ريست_وتيلس_هتمل_جوارد_اناليز_هتمل_سافيتي": "mailjet_rest.utils.html_guard.analyze_html_safety",
    "ميلجيت_ريست_وتيلس_هتمل_جوارد_بويلد_سبام_جوارد_بارسير": "mailjet_rest.utils.html_guard.build_spam_guard_parser",
    "ميلجيت_ريست_وتيلس_هتمل_جوارد_كسول_هتمل_جوارد_ميتا": "mailjet_rest.utils.html_guard.LazyHtmlGuardMeta",
    "ميلجيت_ريست_ويبهوكس_فيريفي_ويبهوك_سيجناتور": "mailjet_rest.webhooks.verify_webhook_signature",
    "ميلجيت_ريست_يرورس_ابي_خطأ": "mailjet_rest.errors.ApiError",
    "ميلجيت_ريست_يرورس_ابي_معدل_حد_خطأ": "mailjet_rest.errors.ApiRateLimitError",
    "ميلجيت_ريست_يرورس_اكتيون_دينيد_خطأ": "mailjet_rest.errors.ActionDeniedError",
    "ميلجيت_ريست_يرورس_اوثوريزاتيون_خطأ": "mailjet_rest.errors.AuthorizationError",
    "ميلجيت_ريست_يرورس_دويس_نوت_يكسيست_خطأ": "mailjet_rest.errors.DoesNotExistError",
    "ميلجيت_ريست_يرورس_ريس_كونيكتيون_خطأ": "mailjet_rest.errors.raise_connection_error",
    "ميلجيت_ريست_يرورس_ريس_مابيد_هتب_خطأ": "mailjet_rest.errors.raise_mapped_http_error",
    "ميلجيت_ريست_يرورس_ريس_مهلة_خطأ": "mailjet_rest.errors.raise_timeout_error",
    "ميلجيت_ريست_يرورس_سانيتيز_خطأ_نص": "mailjet_rest.errors.sanitize_error_text",
    "ميلجيت_ريست_يرورس_فاليداتيون_خطأ": "mailjet_rest.errors.ValidationError",
    "ميلجيت_ريست_يرورس_كريتيكال_ابي_خطأ": "mailjet_rest.errors.CriticalApiError",
    "ميلجيت_ريست_يرورس_مهلة_خطأ": "mailjet_rest.errors.TimeoutError",
    "ميلجيت_ريست_يرورس_ميلجيت_ابي_خطأ": "mailjet_rest.errors.MailjetApiError",
    "ميلجيت_ريست_يرورس_ميلجيت_اوث_خطأ": "mailjet_rest.errors.MailjetAuthError",
    "ميلجيت_ريست_يرورس_ميلجيت_نيتورك_خطأ": "mailjet_rest.errors.MailjetNetworkError",
    "ميلجيت_ريست_يرورس_هاندل_ابي_خطأ": "mailjet_rest.errors.handle_api_error",
    "ميلجيت_ريست_يرورس_يكستراكت_خطأ_ديتيل": "mailjet_rest.errors.extract_error_detail",
    "ميلجيت_ريست_يندبوينت_أساس_يندبوينت": "mailjet_rest.endpoint.BaseEndpoint",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت": "mailjet_rest.endpoint.AsyncEndpoint",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_إنشاء": "mailjet_rest.endpoint.AsyncEndpoint.create",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_احذف": "mailjet_rest.endpoint.AsyncEndpoint.delete",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_تدفق": "mailjet_rest.endpoint.AsyncEndpoint.stream",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_جلب": "mailjet_rest.endpoint.AsyncEndpoint.get",
    "ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_حدّث": "mailjet_rest.endpoint.AsyncEndpoint.update",
    "ميلجيت_ريست_يندبوينت_يندبوينت": "mailjet_rest.endpoint.Endpoint",
    "ميلجيت_ريست_يندبوينت_يندبوينت_إنشاء": "mailjet_rest.endpoint.Endpoint.create",
    "ميلجيت_ريست_يندبوينت_يندبوينت_احذف": "mailjet_rest.endpoint.Endpoint.delete",
    "ميلجيت_ريست_يندبوينت_يندبوينت_تدفق": "mailjet_rest.endpoint.Endpoint.stream",
    "ميلجيت_ريست_يندبوينت_يندبوينت_جلب": "mailjet_rest.endpoint.Endpoint.get",
    "ميلجيت_ريست_يندبوينت_يندبوينت_حدّث": "mailjet_rest.endpoint.Endpoint.update",
}

MAILJET_REST_CONSTS = {
    "ميلجيت_ريست_TYPE_تشيكينج": "mailjet_rest.TYPE_CHECKING",
    "ميلجيت_ريست_إعداد_إعداد_MAX_ريتريس_LIMIT": "mailjet_rest.config.Config.MAX_RETRIES_LIMIT",
    "ميلجيت_ريست_إعداد_إعداد_الويد_ROOT_دومين": "mailjet_rest.config.Config.ALLOWED_ROOT_DOMAIN",
    "ميلجيت_ريست_بويلديرس_TYPE_تشيكينج": "mailjet_rest.builders.TYPE_CHECKING",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_MAX_TOTAL_BYTES": "mailjet_rest.builders.SendPayloadBuilder.MAX_TOTAL_BYTES",
    "ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_MAX_ميساجيس": "mailjet_rest.builders.SendPayloadBuilder.MAX_MESSAGES",
    "ميلجيت_ريست_كلينت_MAX_ERROR_LOG_CHARS": "mailjet_rest.client.MAX_ERROR_LOG_CHARS",
    "ميلجيت_ريست_كلينت_MAX_ERROR_ديتيل_CHARS": "mailjet_rest.client.MAX_ERROR_DETAIL_CHARS",
    "ميلجيت_ريست_كلينت_MAX_RETRY_DELAY": "mailjet_rest.client.MAX_RETRY_DELAY",
    "ميلجيت_ريست_كلينت_TYPE_تشيكينج": "mailjet_rest.client.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_TYPE_تشيكينج": "mailjet_rest.utils.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_MAX_RETRY_DELAY": "mailjet_rest.utils.retry.MAX_RETRY_DELAY",
    "ميلجيت_ريست_وتيلس_إعادة_محاولة_TYPE_تشيكينج": "mailjet_rest.utils.retry.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_TYPE_تشيكينج": "mailjet_rest.utils.transport_security.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_افتراضي_CA_بوندل_PATH": "mailjet_rest.utils.transport_security.DEFAULT_CA_BUNDLE_PATH",
    "ميلجيت_ريست_وتيلس_تيليميتري_MAX_ERROR_LOG_CHARS": "mailjet_rest.utils.telemetry.MAX_ERROR_LOG_CHARS",
    "ميلجيت_ريست_وتيلس_تيليميتري_TYPE_تشيكينج": "mailjet_rest.utils.telemetry.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_جواردريلس_TYPE_تشيكينج": "mailjet_rest.utils.guardrails.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي_MAX_ريداكتيون_DEPTH": "mailjet_rest.utils.guardrails.RedactingFilter.MAX_REDACTION_DEPTH",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_MAX_HTML_SIZE": "mailjet_rest.utils.guardrails.SecurityGuard.MAX_HTML_SIZE",
    "ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_MAX_TAG_COUNT": "mailjet_rest.utils.guardrails.SecurityGuard.MAX_TAG_COUNT",
    "ميلجيت_ريست_وتيلس_راوتينج_TYPE_تشيكينج": "mailjet_rest.utils.routing.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_TYPE_تشيكينج": "mailjet_rest.utils.filesystem_security.TYPE_CHECKING",
    "ميلجيت_ريست_وتيلس_هتمل_جوارد_TYPE_تشيكينج": "mailjet_rest.utils.html_guard.TYPE_CHECKING",
    "ميلجيت_ريست_يرورس_MAX_ERROR_BODY_CHARS": "mailjet_rest.errors.MAX_ERROR_BODY_CHARS",
    "ميلجيت_ريست_يرورس_MAX_ERROR_LOG_CHARS": "mailjet_rest.errors.MAX_ERROR_LOG_CHARS",
    "ميلجيت_ريست_يرورس_MAX_ERROR_ديتيل_CHARS": "mailjet_rest.errors.MAX_ERROR_DETAIL_CHARS",
    "ميلجيت_ريست_يرورس_TYPE_تشيكينج": "mailjet_rest.errors.TYPE_CHECKING",
    "ميلجيت_ريست_يندبوينت_TYPE_تشيكينج": "mailjet_rest.endpoint.TYPE_CHECKING",
    "ميلجيت_ريست_يندبوينت_أساس_يندبوينت_MAX_LIMIT": "mailjet_rest.endpoint.BaseEndpoint.MAX_LIMIT",
}

IMPORT_MODULES = ['mailjet_rest', 'mailjet_rest.builders', 'mailjet_rest.client', 'mailjet_rest.config', 'mailjet_rest.endpoint', 'mailjet_rest.errors', 'mailjet_rest.routes', 'mailjet_rest.types', 'mailjet_rest.utils', 'mailjet_rest.utils.filesystem_security', 'mailjet_rest.utils.guardrails', 'mailjet_rest.utils.html_guard', 'mailjet_rest.utils.retry', 'mailjet_rest.utils.routing', 'mailjet_rest.utils.telemetry', 'mailjet_rest.utils.transport_security', 'mailjet_rest.utils.version', 'mailjet_rest.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:mailjet_rest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILJET_REST_HELP = [
    "# mailjet_rest - مكتبة mailjet_rest للغة APL",
]

_MAILJET_REST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailjet_rest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILJET_REST_CONSTS:
        return MAILJET_REST_CONSTS[word]
    if word in MAILJET_REST_FUNCS:
        return MAILJET_REST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILJET_REST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILJET_REST_TOKEN.sub(_mailjet_rest_replace, text)
