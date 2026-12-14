"""مولّد تلقائياً — مكتبة redmail لـ APL.

مكتبة redmail للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redmail، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDMAIL_FUNCS = {
    "ريدميل_سجل_مولتي_يميل_هاندلير": "redmail.log.MultiEmailHandler",
    "ريدميل_سجل_مولتي_يميل_هاندلير_جلب_سوبجيكت": "redmail.log.MultiEmailHandler.get_subject",
    "ريدميل_سجل_مولتي_يميل_هاندلير_شاولد_فلوش": "redmail.log.MultiEmailHandler.shouldFlush",
    "ريدميل_سجل_مولتي_يميل_هاندلير_فلوش": "redmail.log.MultiEmailHandler.flush",
    "ريدميل_سجل_يميل_هاندلير": "redmail.log.EmailHandler",
    "ريدميل_سجل_يميل_هاندلير_يميت": "redmail.log.EmailHandler.emit",
    "ريدميل_موديلس_ادريس_يميل_ادريس": "redmail.models.address.EmailAddress",
    "ريدميل_موديلس_سيستيم_خطأ": "redmail.models.system.Error",
    "ريدميل_موديلس_سيستيم_خطأ_اس_نص": "redmail.models.system.Error.as_text",
    "ريدميل_موديلس_سيستيم_خطأ_اس_هتمل": "redmail.models.system.Error.as_html",
    "ريدميل_موديلس_سيستيم_خطأ_اس_هتمل_ينلين": "redmail.models.system.Error.as_html_inline",
    "ريدميل_موديلس_سيستيم_خطأ_يكسك_فورمات": "redmail.models.system.Error.exc_format",
    "ريدميل_وتيلس_هل_بايتات": "redmail.utils.is_bytes",
    "ريدميل_وتيلس_يمبورت_فروم_نص": "redmail.utils.import_from_string",
    "ريدميل_يميل_اتاتشمينت_اتاتشمينتس": "redmail.email.attachment.Attachments",
    "ريدميل_يميل_اتاتشمينت_اتاتشمينتس_اتاتش": "redmail.email.attachment.Attachments.attach",
    "ريدميل_يميل_بودي_HTML_بودي": "redmail.email.body.HTMLBody",
    "ريدميل_يميل_بودي_HTML_بودي_اتاتش": "redmail.email.body.HTMLBody.attach",
    "ريدميل_يميل_بودي_HTML_بودي_اتاتش_يمجس": "redmail.email.body.HTMLBody.attach_imgs",
    "ريدميل_يميل_بودي_HTML_بودي_ريندير": "redmail.email.body.HTMLBody.render",
    "ريدميل_يميل_بودي_بودي": "redmail.email.body.Body",
    "ريدميل_يميل_بودي_بودي_ريندير": "redmail.email.body.Body.render",
    "ريدميل_يميل_بودي_بودي_ريندير_بودي": "redmail.email.body.Body.render_body",
    "ريدميل_يميل_بودي_بودي_ريندير_تابل": "redmail.email.body.Body.render_table",
    "ريدميل_يميل_بودي_بودي_يماج": "redmail.email.body.BodyImage",
    "ريدميل_يميل_بودي_نص_بودي": "redmail.email.body.TextBody",
    "ريدميل_يميل_بودي_نص_بودي_اتاتش": "redmail.email.body.TextBody.attach",
    "ريدميل_يميل_سيند_يميل": "redmail.email.send_email",
    "ريدميل_يميل_سيندير_يميل_سيندير": "redmail.email.sender.EmailSender",
    "ريدميل_يميل_سيندير_يميل_سيندير_أغلق": "redmail.email.sender.EmailSender.close",
    "ريدميل_يميل_سيندير_يميل_سيندير_إنشاء_ميساج_يد": "redmail.email.sender.EmailSender.create_message_id",
    "ريدميل_يميل_سيندير_يميل_سيندير_انسخ": "redmail.email.sender.EmailSender.copy",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_بارامس": "redmail.email.sender.EmailSender.get_params",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_بك": "redmail.email.sender.EmailSender.get_bcc",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_ريسيفيرس": "redmail.email.sender.EmailSender.get_receivers",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_سيرفير": "redmail.email.sender.EmailSender.get_server",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_سيندير": "redmail.email.sender.EmailSender.get_sender",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_ك": "redmail.email.sender.EmailSender.get_cc",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_ميساج": "redmail.email.sender.EmailSender.get_message",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_بارامس": "redmail.email.sender.EmailSender.get_text_params",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_تابل_تيمبلات": "redmail.email.sender.EmailSender.get_text_table_template",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_نص_تيمبلات": "redmail.email.sender.EmailSender.get_text_template",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_بارامس": "redmail.email.sender.EmailSender.get_html_params",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_تابل_تيمبلات": "redmail.email.sender.EmailSender.get_html_table_template",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_هتمل_تيمبلات": "redmail.email.sender.EmailSender.get_html_template",
    "ريدميل_يميل_سيندير_يميل_سيندير_جلب_هيديرس": "redmail.email.sender.EmailSender.get_headers",
    "ريدميل_يميل_سيندير_يميل_سيندير_سيند": "redmail.email.sender.EmailSender.send",
    "ريدميل_يميل_سيندير_يميل_سيندير_سيند_ميساج": "redmail.email.sender.EmailSender.send_message",
    "ريدميل_يميل_سيندير_يميل_سيندير_ضبط_تيمبلات_باثس": "redmail.email.sender.EmailSender.set_template_paths",
    "ريدميل_يميل_سيندير_يميل_سيندير_كونيكت": "redmail.email.sender.EmailSender.connect",
    "ريدميل_يميل_ينفس_جلب_سبان": "redmail.email.envs.get_span",
    "ريدميل_يميل_ينفس_هل_آخر_جمّع_رو": "redmail.email.envs.is_last_group_row",
}

REDMAIL_CONSTS = {
    "ريدميل_يميل_بودي_TYPE_تشيكينج": "redmail.email.body.TYPE_CHECKING",
    "ريدميل_يميل_سيندير_TYPE_تشيكينج": "redmail.email.sender.TYPE_CHECKING",
    "ريدميل_يميل_وتيلس_TYPE_تشيكينج": "redmail.email.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['redmail', 'redmail.email', 'redmail.email.attachment', 'redmail.email.body', 'redmail.email.envs', 'redmail.email.sender', 'redmail.email.utils', 'redmail.log', 'redmail.models.address', 'redmail.models.system', 'redmail.utils']
IMPORT_CHECK = r"(?<![\w.])(?:redmail)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDMAIL_HELP = [
    "# redmail - مكتبة redmail للغة APL",
]

_REDMAIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redmail_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDMAIL_CONSTS:
        return REDMAIL_CONSTS[word]
    if word in REDMAIL_FUNCS:
        return REDMAIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDMAIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDMAIL_TOKEN.sub(_redmail_replace, text)
