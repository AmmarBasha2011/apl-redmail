Last updated: 2026-12-14

# مكتبة redmail للغة APL

مكتبة redmail للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redmail`.

## التثبيت

```
عمار مكتبة تحميل redmail
```

أو من داخل مشروعك:

```apl
استورد redmail
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redmail`، فلازم تكون متسطبة:

```
pip install redmail
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 52، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريدميل_سجل_مولتي_يميل_هاندلير` | `redmail.log.MultiEmailHandler` | دالة |
| `ريدميل_سجل_مولتي_يميل_هاندلير_جلب_سوبجيكت` | `redmail.log.MultiEmailHandler.get_subject` | دالة |
| `ريدميل_سجل_مولتي_يميل_هاندلير_شاولد_فلوش` | `redmail.log.MultiEmailHandler.shouldFlush` | دالة |
| `ريدميل_سجل_مولتي_يميل_هاندلير_فلوش` | `redmail.log.MultiEmailHandler.flush` | دالة |
| `ريدميل_سجل_يميل_هاندلير` | `redmail.log.EmailHandler` | دالة |
| `ريدميل_سجل_يميل_هاندلير_يميت` | `redmail.log.EmailHandler.emit` | دالة |
| `ريدميل_موديلس_ادريس_يميل_ادريس` | `redmail.models.address.EmailAddress` | دالة |
| `ريدميل_موديلس_سيستيم_خطأ` | `redmail.models.system.Error` | دالة |
| `ريدميل_موديلس_سيستيم_خطأ_اس_نص` | `redmail.models.system.Error.as_text` | دالة |
| `ريدميل_موديلس_سيستيم_خطأ_اس_هتمل` | `redmail.models.system.Error.as_html` | دالة |
| `ريدميل_موديلس_سيستيم_خطأ_اس_هتمل_ينلين` | `redmail.models.system.Error.as_html_inline` | دالة |
| `ريدميل_موديلس_سيستيم_خطأ_يكسك_فورمات` | `redmail.models.system.Error.exc_format` | دالة |
| `ريدميل_وتيلس_هل_بايتات` | `redmail.utils.is_bytes` | دالة |
| `ريدميل_وتيلس_يمبورت_فروم_نص` | `redmail.utils.import_from_string` | دالة |
| `ريدميل_يميل_اتاتشمينت_اتاتشمينتس` | `redmail.email.attachment.Attachments` | دالة |
| `ريدميل_يميل_اتاتشمينت_اتاتشمينتس_اتاتش` | `redmail.email.attachment.Attachments.attach` | دالة |
| `ريدميل_يميل_بودي_HTML_بودي` | `redmail.email.body.HTMLBody` | دالة |
| `ريدميل_يميل_بودي_HTML_بودي_اتاتش` | `redmail.email.body.HTMLBody.attach` | دالة |
| `ريدميل_يميل_بودي_HTML_بودي_اتاتش_يمجس` | `redmail.email.body.HTMLBody.attach_imgs` | دالة |
| `ريدميل_يميل_بودي_HTML_بودي_ريندير` | `redmail.email.body.HTMLBody.render` | دالة |
| `ريدميل_يميل_بودي_بودي` | `redmail.email.body.Body` | دالة |
| `ريدميل_يميل_بودي_بودي_ريندير` | `redmail.email.body.Body.render` | دالة |
| `ريدميل_يميل_بودي_بودي_ريندير_بودي` | `redmail.email.body.Body.render_body` | دالة |
| `ريدميل_يميل_بودي_بودي_ريندير_تابل` | `redmail.email.body.Body.render_table` | دالة |
| `ريدميل_يميل_بودي_بودي_يماج` | `redmail.email.body.BodyImage` | دالة |
| `ريدميل_يميل_بودي_نص_بودي` | `redmail.email.body.TextBody` | دالة |
| `ريدميل_يميل_بودي_نص_بودي_اتاتش` | `redmail.email.body.TextBody.attach` | دالة |
| `ريدميل_يميل_سيند_يميل` | `redmail.email.send_email` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير` | `redmail.email.sender.EmailSender` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_أغلق` | `redmail.email.sender.EmailSender.close` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_إنشاء_ميساج_يد` | `redmail.email.sender.EmailSender.create_message_id` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_انسخ` | `redmail.email.sender.EmailSender.copy` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_بارامس` | `redmail.email.sender.EmailSender.get_params` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_بك` | `redmail.email.sender.EmailSender.get_bcc` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_ريسيفيرس` | `redmail.email.sender.EmailSender.get_receivers` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_سيرفير` | `redmail.email.sender.EmailSender.get_server` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_سيندير` | `redmail.email.sender.EmailSender.get_sender` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_ك` | `redmail.email.sender.EmailSender.get_cc` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_ميساج` | `redmail.email.sender.EmailSender.get_message` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_بارامس` | `redmail.email.sender.EmailSender.get_text_params` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_تابل_تيمبلات` | `redmail.email.sender.EmailSender.get_text_table_template` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_تيمبلات` | `redmail.email.sender.EmailSender.get_text_template` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_بارامس` | `redmail.email.sender.EmailSender.get_html_params` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_تابل_تيمبلات` | `redmail.email.sender.EmailSender.get_html_table_template` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_تيمبلات` | `redmail.email.sender.EmailSender.get_html_template` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_جلب_هيديرس` | `redmail.email.sender.EmailSender.get_headers` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_سيند` | `redmail.email.sender.EmailSender.send` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_سيند_ميساج` | `redmail.email.sender.EmailSender.send_message` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_ضبط_تيمبلات_باثس` | `redmail.email.sender.EmailSender.set_template_paths` | دالة |
| `ريدميل_يميل_سيندير_يميل_سيندير_كونيكت` | `redmail.email.sender.EmailSender.connect` | دالة |
| `ريدميل_يميل_ينفس_جلب_سبان` | `redmail.email.envs.get_span` | دالة |
| `ريدميل_يميل_ينفس_هل_آخر_جمّع_رو` | `redmail.email.envs.is_last_group_row` | دالة |
| `ريدميل_يميل_بودي_TYPE_تشيكينج` | `redmail.email.body.TYPE_CHECKING` | ثابت |
| `ريدميل_يميل_سيندير_TYPE_تشيكينج` | `redmail.email.sender.TYPE_CHECKING` | ثابت |
| `ريدميل_يميل_وتيلس_TYPE_تشيكينج` | `redmail.email.utils.TYPE_CHECKING` | ثابت |
