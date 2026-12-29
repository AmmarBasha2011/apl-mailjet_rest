Last updated: 2026-12-04

# مكتبة mailjet_rest للغة APL

مكتبة mailjet_rest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mailjet_rest`.

## التثبيت

```
عمار مكتبة تحميل mailjet_rest
```

أو من داخل مشروعك:

```apl
استورد mailjet_rest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mailjet_rest`، فلازم تكون متسطبة:

```
pip install mailjet-rest
```

## الكلمات اللي بتضيفها

**182 عنصراً عربياً** (الدوال: 152، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميلجيت_ريست_أنواع_V_1_تيمبلات_بيلود` | `mailjet_rest.types.V1TemplatePayload` | دالة |
| `ميلجيت_ريست_أنواع_ابي_قائمة_ريسبونس` | `mailjet_rest.types.ApiListResponse` | دالة |
| `ميلجيت_ريست_أنواع_اتاتشمينت` | `mailjet_rest.types.Attachment` | دالة |
| `ميلجيت_ريست_أنواع_تيمبلات_كونتينت_بيلود` | `mailjet_rest.types.TemplateContentPayload` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_بيلود` | `mailjet_rest.types.SendV31Payload` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_خطأ_عنصر` | `mailjet_rest.types.SendV31ErrorItem` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_ريسبونس` | `mailjet_rest.types.SendV31Response` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_ريسيبينت_نتيجة` | `mailjet_rest.types.SendV31RecipientResult` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_ميساج` | `mailjet_rest.types.SendV31Message` | دالة |
| `ميلجيت_ريست_أنواع_سيند_V_31_ميساج_نتيجة` | `mailjet_rest.types.SendV31MessageResult` | دالة |
| `ميلجيت_ريست_أنواع_كونتاكت_بيلود` | `mailjet_rest.types.ContactPayload` | دالة |
| `ميلجيت_ريست_أنواع_كونتاكت_ريكورد` | `mailjet_rest.types.ContactRecord` | دالة |
| `ميلجيت_ريست_أنواع_كونتاكت_قائمة_سوبسكريبتيون` | `mailjet_rest.types.ContactListSubscription` | دالة |
| `ميلجيت_ريست_أنواع_ماناج_كثير_كونتاكتس_بيلود` | `mailjet_rest.types.ManageManyContactsPayload` | دالة |
| `ميلجيت_ريست_أنواع_ماناج_كثير_كونتاكتس_عنصر` | `mailjet_rest.types.ManageManyContactsItem` | دالة |
| `ميلجيت_ريست_أنواع_يفينت_رد_نداء_ورل_بيلود` | `mailjet_rest.types.EventCallbackUrlPayload` | دالة |
| `ميلجيت_ريست_أنواع_يميل_ادريس` | `mailjet_rest.types.EmailAddress` | دالة |
| `ميلجيت_ريست_إعداد_إعداد` | `mailjet_rest.config.Config` | دالة |
| `ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير` | `mailjet_rest.builders.TemplateContentBuilder` | دالة |
| `ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_بويلد` | `mailjet_rest.builders.TemplateContentBuilder.build` | دالة |
| `ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_ضبط_كونتينت` | `mailjet_rest.builders.TemplateContentBuilder.set_content` | دالة |
| `ميلجيت_ريست_بويلديرس_تيمبلات_كونتينت_بويلدير_ضبط_ميتا` | `mailjet_rest.builders.TemplateContentBuilder.set_meta` | دالة |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير` | `mailjet_rest.builders.SendPayloadBuilder` | دالة |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_أضف_ميساج` | `mailjet_rest.builders.SendPayloadBuilder.add_message` | دالة |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_بويلد` | `mailjet_rest.builders.SendPayloadBuilder.build` | دالة |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_ضبط_جلوبالس` | `mailjet_rest.builders.SendPayloadBuilder.set_globals` | دالة |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_ضبط_ساندبوكس_نمط` | `mailjet_rest.builders.SendPayloadBuilder.set_sandbox_mode` | دالة |
| `ميلجيت_ريست_بويلديرس_مقطّع_ستريمير` | `mailjet_rest.builders.ChunkedStreamer` | دالة |
| `ميلجيت_ريست_بويلديرس_مقطّع_ستريمير_ينكود_ملف` | `mailjet_rest.builders.ChunkedStreamer.encode_file` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير` | `mailjet_rest.builders.MessageBuilder` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_بك` | `mailjet_rest.builders.MessageBuilder.add_bcc` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_ريسيبينت` | `mailjet_rest.builders.MessageBuilder.add_recipient` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_أضف_ك` | `mailjet_rest.builders.MessageBuilder.add_cc` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_اتاتش_ملف` | `mailjet_rest.builders.MessageBuilder.attach_file` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_اتاتش_ينلين` | `mailjet_rest.builders.MessageBuilder.attach_inline` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_بويلد` | `mailjet_rest.builders.MessageBuilder.build` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_تراكينج` | `mailjet_rest.builders.MessageBuilder.set_tracking` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_تيمبلات` | `mailjet_rest.builders.MessageBuilder.set_template` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_ريبلي_إلى` | `mailjet_rest.builders.MessageBuilder.set_reply_to` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_سوبجيكت` | `mailjet_rest.builders.MessageBuilder.set_subject` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_سيندير` | `mailjet_rest.builders.MessageBuilder.set_sender` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_فاريابليس` | `mailjet_rest.builders.MessageBuilder.set_variables` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_قائمة_ونسوبسكريب` | `mailjet_rest.builders.MessageBuilder.set_list_unsubscribe` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_كوستوم_يد` | `mailjet_rest.builders.MessageBuilder.set_custom_id` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_كونتينت` | `mailjet_rest.builders.MessageBuilder.set_content` | دالة |
| `ميلجيت_ريست_بويلديرس_ميساج_بويلدير_ضبط_يفينت_بيلود` | `mailjet_rest.builders.MessageBuilder.set_event_payload` | دالة |
| `ميلجيت_ريست_راوتيس_راوت` | `mailjet_rest.routes.Route` | دالة |
| `ميلجيت_ريست_كلينت_أساس_كلينت` | `mailjet_rest.client.BaseClient` | دالة |
| `ميلجيت_ريست_كلينت_اسينك_كلينت` | `mailjet_rest.client.AsyncClient` | دالة |
| `ميلجيت_ريست_كلينت_اسينك_كلينت_أغلق` | `mailjet_rest.client.AsyncClient.close` | دالة |
| `ميلجيت_ريست_كلينت_اسينك_كلينت_ابي_استدعاء` | `mailjet_rest.client.AsyncClient.api_call` | دالة |
| `ميلجيت_ريست_كلينت_اسينك_كلينت_اكلوس` | `mailjet_rest.client.AsyncClient.aclose` | دالة |
| `ميلجيت_ريست_كلينت_اسينك_كلينت_بينج` | `mailjet_rest.client.AsyncClient.ping` | دالة |
| `ميلجيت_ريست_كلينت_بارس_ريسبونس` | `mailjet_rest.client.parse_response` | دالة |
| `ميلجيت_ريست_كلينت_تسجيل_هاندلير` | `mailjet_rest.client.logging_handler` | دالة |
| `ميلجيت_ريست_كلينت_كلينت` | `mailjet_rest.client.Client` | دالة |
| `ميلجيت_ريست_كلينت_كلينت_أغلق` | `mailjet_rest.client.Client.close` | دالة |
| `ميلجيت_ريست_كلينت_كلينت_ابي_استدعاء` | `mailjet_rest.client.Client.api_call` | دالة |
| `ميلجيت_ريست_كلينت_كلينت_بينج` | `mailjet_rest.client.Client.ping` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_بارس_إعادة_محاولة_بعد_هتب_تاريخ` | `mailjet_rest.utils.retry.parse_retry_after_http_date` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_تذبذب_إعادة_محاولة` | `mailjet_rest.utils.retry.JitterRetry` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_تذبذب_إعادة_محاولة_جلب_باكوف_وقت` | `mailjet_rest.utils.retry.JitterRetry.get_backoff_time` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_ريسيت_تدفق_بوينتيرس` | `mailjet_rest.utils.retry.reset_stream_pointers` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_سنابشوت_تدفق_وفسيتس` | `mailjet_rest.utils.retry.snapshot_stream_offsets` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_شغّل_اسينك_ويث_ريتريس` | `mailjet_rest.utils.retry.run_async_with_retries` | دالة |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_كومبوت_إعادة_محاولة_تأخير` | `mailjet_rest.utils.retry.compute_retry_delay` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_بويلد_سل_كونتيكست_ويث_سيرت` | `mailjet_rest.utils.transport_security.build_ssl_context_with_cert` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_بويلد_هتبكس_2_ترانسبورت` | `mailjet_rest.utils.transport_security.build_httpx2_transport` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_جلب_سيكور_سل_كونتيكست` | `mailjet_rest.utils.transport_security.get_secure_ssl_context` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_ريسولف_تلس_فيريفي` | `mailjet_rest.utils.transport_security.resolve_tls_verify` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكريت_اوث` | `mailjet_rest.utils.transport_security.SecretAuth` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير` | `mailjet_rest.utils.transport_security.SecureHTTPAdapter` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_بروكسي_ماناجير_فور` | `mailjet_rest.utils.transport_security.SecureHTTPAdapter.proxy_manager_for` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_سيرت_فيريفي` | `mailjet_rest.utils.transport_security.SecureHTTPAdapter.cert_verify` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_سيكور_HTTP_ادابتير_ينيت_بولماناجير` | `mailjet_rest.utils.transport_security.SecureHTTPAdapter.init_poolmanager` | دالة |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_كويرك_هتبكس_2_مهلة` | `mailjet_rest.utils.transport_security.coerce_httpx2_timeout` | دالة |
| `ميلجيت_ريست_وتيلس_تيليميتري_ريكورد_ديبوج_تيليميتري` | `mailjet_rest.utils.telemetry.record_debug_telemetry` | دالة |
| `ميلجيت_ريست_وتيلس_تيليميتري_سجل_ابي_ريسبونس` | `mailjet_rest.utils.telemetry.log_api_response` | دالة |
| `ميلجيت_ريست_وتيلس_تيليميتري_يكستراكت_تيليميتري` | `mailjet_rest.utils.telemetry.extract_telemetry` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي` | `mailjet_rest.utils.guardrails.RedactingFilter` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي_صفّي` | `mailjet_rest.utils.guardrails.RedactingFilter.filter` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد` | `mailjet_rest.utils.guardrails.SecurityGuard` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_اناليز_هتمل_سافيتي` | `mailjet_rest.utils.guardrails.SecurityGuard.analyze_html_safety` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_ريكويست_سيكوريتي` | `mailjet_rest.utils.guardrails.SecurityGuard.check_request_security` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_كونترول_تشاراكتيرس` | `mailjet_rest.utils.guardrails.SecurityGuard.check_control_characters` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_تشيك_ملف_حجم` | `mailjet_rest.utils.guardrails.SecurityGuard.check_file_size` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_جينيرات_بيلود_فينجيربرينت` | `mailjet_rest.utils.guardrails.SecurityGuard.generate_payload_fingerprint` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_ريسولف_تلس_فيريفي` | `mailjet_rest.utils.guardrails.SecurityGuard.resolve_tls_verify` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_سجل_تراك` | `mailjet_rest.utils.guardrails.SecurityGuard.sanitize_log_trace` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_سيجمينت` | `mailjet_rest.utils.guardrails.SecurityGuard.sanitize_segment` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_سانيتيز_هيديرس` | `mailjet_rest.utils.guardrails.SecurityGuard.sanitize_headers` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_صفّي_ساف_كوارجس` | `mailjet_rest.utils.guardrails.SecurityGuard.filter_safe_kwargs` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_إعداد_ورل` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_config_url` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_اتاتشمينت_مسار` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_attachment_path` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_اند_كويرك_اوث` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_and_coerce_auth` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_تارجيت_ورل` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_target_url` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_مهلة` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_timeout` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_فاليدات_مولتيبارت_فيليس` | `mailjet_rest.utils.guardrails.SecurityGuard.validate_multipart_files` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_نورماليز_دومين` | `mailjet_rest.utils.guardrails.SecurityGuard.normalize_domain` | دالة |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_ينابل_اوديت_تسجيل` | `mailjet_rest.utils.guardrails.SecurityGuard.enable_audit_logging` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_بارس_تدفق_باج` | `mailjet_rest.utils.routing.parse_stream_page` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_بريبار_استدعاء_بيلود_اند_هيديرس` | `mailjet_rest.utils.routing.prepare_call_payload_and_headers` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_بويلد_يندبوينت_هيديرس` | `mailjet_rest.utils.routing.build_endpoint_headers` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_بويلد_يندبوينت_ورل` | `mailjet_rest.utils.routing.build_endpoint_url` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_ريسولف_ديناميك_راوت` | `mailjet_rest.utils.routing.resolve_dynamic_route` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_ريسولف_ريجيستري_راوت` | `mailjet_rest.utils.routing.resolve_registry_route` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_فاليدات_تدفق_ارجس` | `mailjet_rest.utils.routing.validate_stream_args` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_قسّم_يندبوينت_أجزاء` | `mailjet_rest.utils.routing.split_endpoint_parts` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_كاست_كويري_بارام` | `mailjet_rest.utils.routing.cast_query_param` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_نورماليز_تدفق_فيلتيرس` | `mailjet_rest.utils.routing.normalize_stream_filters` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_يكستيرنال_ستاكليفيل` | `mailjet_rest.utils.routing.external_stacklevel` | دالة |
| `ميلجيت_ريست_وتيلس_راوتينج_يميت_ديبريكاتيون_يف_نيديد` | `mailjet_rest.utils.routing.emit_deprecation_if_needed` | دالة |
| `ميلجيت_ريست_وتيلس_فيرسيون_بارس_سيمفير_تريبليت` | `mailjet_rest.utils.version.parse_semver_triplet` | دالة |
| `ميلجيت_ريست_وتيلس_فيرسيون_جلب_فيرسيون` | `mailjet_rest.utils.version.get_version` | دالة |
| `ميلجيت_ريست_وتيلس_فيرسيون_كلين_فيرسيون` | `mailjet_rest.utils.version.clean_version` | دالة |
| `ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_تشيك_ملف_حجم` | `mailjet_rest.utils.filesystem_security.check_file_size` | دالة |
| `ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_فاليدات_اتاتشمينت_مسار` | `mailjet_rest.utils.filesystem_security.validate_attachment_path` | دالة |
| `ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_فاليدات_مولتيبارت_فيليس` | `mailjet_rest.utils.filesystem_security.validate_multipart_files` | دالة |
| `ميلجيت_ريست_وتيلس_هتمل_جوارد_اناليز_هتمل_سافيتي` | `mailjet_rest.utils.html_guard.analyze_html_safety` | دالة |
| `ميلجيت_ريست_وتيلس_هتمل_جوارد_بويلد_سبام_جوارد_بارسير` | `mailjet_rest.utils.html_guard.build_spam_guard_parser` | دالة |
| `ميلجيت_ريست_وتيلس_هتمل_جوارد_كسول_هتمل_جوارد_ميتا` | `mailjet_rest.utils.html_guard.LazyHtmlGuardMeta` | دالة |
| `ميلجيت_ريست_ويبهوكس_فيريفي_ويبهوك_سيجناتور` | `mailjet_rest.webhooks.verify_webhook_signature` | دالة |
| `ميلجيت_ريست_يرورس_ابي_خطأ` | `mailjet_rest.errors.ApiError` | دالة |
| `ميلجيت_ريست_يرورس_ابي_معدل_حد_خطأ` | `mailjet_rest.errors.ApiRateLimitError` | دالة |
| `ميلجيت_ريست_يرورس_اكتيون_دينيد_خطأ` | `mailjet_rest.errors.ActionDeniedError` | دالة |
| `ميلجيت_ريست_يرورس_اوثوريزاتيون_خطأ` | `mailjet_rest.errors.AuthorizationError` | دالة |
| `ميلجيت_ريست_يرورس_دويس_نوت_يكسيست_خطأ` | `mailjet_rest.errors.DoesNotExistError` | دالة |
| `ميلجيت_ريست_يرورس_ريس_كونيكتيون_خطأ` | `mailjet_rest.errors.raise_connection_error` | دالة |
| `ميلجيت_ريست_يرورس_ريس_مابيد_هتب_خطأ` | `mailjet_rest.errors.raise_mapped_http_error` | دالة |
| `ميلجيت_ريست_يرورس_ريس_مهلة_خطأ` | `mailjet_rest.errors.raise_timeout_error` | دالة |
| `ميلجيت_ريست_يرورس_سانيتيز_خطأ_نص` | `mailjet_rest.errors.sanitize_error_text` | دالة |
| `ميلجيت_ريست_يرورس_فاليداتيون_خطأ` | `mailjet_rest.errors.ValidationError` | دالة |
| `ميلجيت_ريست_يرورس_كريتيكال_ابي_خطأ` | `mailjet_rest.errors.CriticalApiError` | دالة |
| `ميلجيت_ريست_يرورس_مهلة_خطأ` | `mailjet_rest.errors.TimeoutError` | دالة |
| `ميلجيت_ريست_يرورس_ميلجيت_ابي_خطأ` | `mailjet_rest.errors.MailjetApiError` | دالة |
| `ميلجيت_ريست_يرورس_ميلجيت_اوث_خطأ` | `mailjet_rest.errors.MailjetAuthError` | دالة |
| `ميلجيت_ريست_يرورس_ميلجيت_نيتورك_خطأ` | `mailjet_rest.errors.MailjetNetworkError` | دالة |
| `ميلجيت_ريست_يرورس_هاندل_ابي_خطأ` | `mailjet_rest.errors.handle_api_error` | دالة |
| `ميلجيت_ريست_يرورس_يكستراكت_خطأ_ديتيل` | `mailjet_rest.errors.extract_error_detail` | دالة |
| `ميلجيت_ريست_يندبوينت_أساس_يندبوينت` | `mailjet_rest.endpoint.BaseEndpoint` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت` | `mailjet_rest.endpoint.AsyncEndpoint` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_إنشاء` | `mailjet_rest.endpoint.AsyncEndpoint.create` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_احذف` | `mailjet_rest.endpoint.AsyncEndpoint.delete` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_تدفق` | `mailjet_rest.endpoint.AsyncEndpoint.stream` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_جلب` | `mailjet_rest.endpoint.AsyncEndpoint.get` | دالة |
| `ميلجيت_ريست_يندبوينت_اسينك_يندبوينت_حدّث` | `mailjet_rest.endpoint.AsyncEndpoint.update` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت` | `mailjet_rest.endpoint.Endpoint` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت_إنشاء` | `mailjet_rest.endpoint.Endpoint.create` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت_احذف` | `mailjet_rest.endpoint.Endpoint.delete` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت_تدفق` | `mailjet_rest.endpoint.Endpoint.stream` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت_جلب` | `mailjet_rest.endpoint.Endpoint.get` | دالة |
| `ميلجيت_ريست_يندبوينت_يندبوينت_حدّث` | `mailjet_rest.endpoint.Endpoint.update` | دالة |
| `ميلجيت_ريست_TYPE_تشيكينج` | `mailjet_rest.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_إعداد_إعداد_MAX_ريتريس_LIMIT` | `mailjet_rest.config.Config.MAX_RETRIES_LIMIT` | ثابت |
| `ميلجيت_ريست_إعداد_إعداد_الويد_ROOT_دومين` | `mailjet_rest.config.Config.ALLOWED_ROOT_DOMAIN` | ثابت |
| `ميلجيت_ريست_بويلديرس_TYPE_تشيكينج` | `mailjet_rest.builders.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_MAX_TOTAL_BYTES` | `mailjet_rest.builders.SendPayloadBuilder.MAX_TOTAL_BYTES` | ثابت |
| `ميلجيت_ريست_بويلديرس_سيند_بيلود_بويلدير_MAX_ميساجيس` | `mailjet_rest.builders.SendPayloadBuilder.MAX_MESSAGES` | ثابت |
| `ميلجيت_ريست_كلينت_MAX_ERROR_LOG_CHARS` | `mailjet_rest.client.MAX_ERROR_LOG_CHARS` | ثابت |
| `ميلجيت_ريست_كلينت_MAX_ERROR_ديتيل_CHARS` | `mailjet_rest.client.MAX_ERROR_DETAIL_CHARS` | ثابت |
| `ميلجيت_ريست_كلينت_MAX_RETRY_DELAY` | `mailjet_rest.client.MAX_RETRY_DELAY` | ثابت |
| `ميلجيت_ريست_كلينت_TYPE_تشيكينج` | `mailjet_rest.client.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_TYPE_تشيكينج` | `mailjet_rest.utils.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_MAX_RETRY_DELAY` | `mailjet_rest.utils.retry.MAX_RETRY_DELAY` | ثابت |
| `ميلجيت_ريست_وتيلس_إعادة_محاولة_TYPE_تشيكينج` | `mailjet_rest.utils.retry.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_TYPE_تشيكينج` | `mailjet_rest.utils.transport_security.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_ترانسبورت_سيكوريتي_افتراضي_CA_بوندل_PATH` | `mailjet_rest.utils.transport_security.DEFAULT_CA_BUNDLE_PATH` | ثابت |
| `ميلجيت_ريست_وتيلس_تيليميتري_MAX_ERROR_LOG_CHARS` | `mailjet_rest.utils.telemetry.MAX_ERROR_LOG_CHARS` | ثابت |
| `ميلجيت_ريست_وتيلس_تيليميتري_TYPE_تشيكينج` | `mailjet_rest.utils.telemetry.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_جواردريلس_TYPE_تشيكينج` | `mailjet_rest.utils.guardrails.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_جواردريلس_ريداكتينج_صفّي_MAX_ريداكتيون_DEPTH` | `mailjet_rest.utils.guardrails.RedactingFilter.MAX_REDACTION_DEPTH` | ثابت |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_MAX_HTML_SIZE` | `mailjet_rest.utils.guardrails.SecurityGuard.MAX_HTML_SIZE` | ثابت |
| `ميلجيت_ريست_وتيلس_جواردريلس_سيكوريتي_جوارد_MAX_TAG_COUNT` | `mailjet_rest.utils.guardrails.SecurityGuard.MAX_TAG_COUNT` | ثابت |
| `ميلجيت_ريست_وتيلس_راوتينج_TYPE_تشيكينج` | `mailjet_rest.utils.routing.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_فيليسيستيم_سيكوريتي_TYPE_تشيكينج` | `mailjet_rest.utils.filesystem_security.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_وتيلس_هتمل_جوارد_TYPE_تشيكينج` | `mailjet_rest.utils.html_guard.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_يرورس_MAX_ERROR_BODY_CHARS` | `mailjet_rest.errors.MAX_ERROR_BODY_CHARS` | ثابت |
| `ميلجيت_ريست_يرورس_MAX_ERROR_LOG_CHARS` | `mailjet_rest.errors.MAX_ERROR_LOG_CHARS` | ثابت |
| `ميلجيت_ريست_يرورس_MAX_ERROR_ديتيل_CHARS` | `mailjet_rest.errors.MAX_ERROR_DETAIL_CHARS` | ثابت |
| `ميلجيت_ريست_يرورس_TYPE_تشيكينج` | `mailjet_rest.errors.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_يندبوينت_TYPE_تشيكينج` | `mailjet_rest.endpoint.TYPE_CHECKING` | ثابت |
| `ميلجيت_ريست_يندبوينت_أساس_يندبوينت_MAX_LIMIT` | `mailjet_rest.endpoint.BaseEndpoint.MAX_LIMIT` | ثابت |
