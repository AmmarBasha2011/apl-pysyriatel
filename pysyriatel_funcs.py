"""مولّد تلقائياً — مكتبة pysyriatel لـ APL.

مكتبة syriatel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية syriatel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSYRIATEL_FUNCS = {
    "سيرياتيل_كلينت_سيرياتيل_API": "syriatel.client.SyriatelAPI",
    "سيرياتيل_كلينت_سيرياتيل_API_أغلق": "syriatel.client.SyriatelAPI.close",
    "سيرياتيل_كلينت_سيرياتيل_API_تزامن": "syriatel.client.SyriatelAPISync",
    "سيرياتيل_كلينت_سيرياتيل_API_تزامن_أغلق": "syriatel.client.SyriatelAPISync.close",
    "سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_أرقام": "syriatel.client.SyriatelAPISync.get_numbers",
    "سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_أرقام_كوديس": "syriatel.client.SyriatelAPISync.get_numbers_codes",
    "سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_كوديس": "syriatel.client.SyriatelAPISync.get_codes",
    "سيرياتيل_كلينت_سيرياتيل_API_جلب_أرقام": "syriatel.client.SyriatelAPI.get_numbers",
    "سيرياتيل_كلينت_سيرياتيل_API_جلب_أرقام_كوديس": "syriatel.client.SyriatelAPI.get_numbers_codes",
    "سيرياتيل_كلينت_سيرياتيل_API_جلب_كوديس": "syriatel.client.SyriatelAPI.get_codes",
    "سيرياتيل_كلينت_سيرياتيل_كاش": "syriatel.client.SyriatelCash",
    "سيرياتيل_كلينت_سيرياتيل_كاش_بالانك": "syriatel.client.SyriatelCash.balance",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن": "syriatel.client.SyriatelCashSync",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_بالانك": "syriatel.client.SyriatelCashSync.balance",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جد_ترانساكتيون_حسب_رقم": "syriatel.client.SyriatelCashSync.find_transaction_by_number",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جد_ينكومينج_ترانساكتيون": "syriatel.client.SyriatelCashSync.find_incoming_transaction",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جلب_اوتجوينج_هيستوري": "syriatel.client.SyriatelCashSync.get_outgoing_history",
    "سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جلب_ينكومينج_هيستوري": "syriatel.client.SyriatelCashSync.get_incoming_history",
    "سيرياتيل_كلينت_سيرياتيل_كاش_جد_ترانساكتيون_حسب_رقم": "syriatel.client.SyriatelCash.find_transaction_by_number",
    "سيرياتيل_كلينت_سيرياتيل_كاش_جد_ينكومينج_ترانساكتيون": "syriatel.client.SyriatelCash.find_incoming_transaction",
    "سيرياتيل_كلينت_سيرياتيل_كاش_جلب_اوتجوينج_هيستوري": "syriatel.client.SyriatelCash.get_outgoing_history",
    "سيرياتيل_كلينت_سيرياتيل_كاش_جلب_ينكومينج_هيستوري": "syriatel.client.SyriatelCash.get_incoming_history",
    "سيرياتيل_موديلس_بالانك_ريسبونس": "syriatel.models.BalanceResponse",
    "سيرياتيل_موديلس_بالانك_ريسبونس_فروم_قاموس": "syriatel.models.BalanceResponse.from_dict",
    "سيرياتيل_موديلس_ترانساكتيون": "syriatel.models.Transaction",
    "سيرياتيل_موديلس_ترانساكتيون_فروم_قاموس": "syriatel.models.Transaction.from_dict",
    "سيرياتيل_موديلس_رقم_ويث_كود": "syriatel.models.NumberWithCode",
    "سيرياتيل_موديلس_رقم_ويث_كود_فروم_قاموس": "syriatel.models.NumberWithCode.from_dict",
    "سيرياتيل_موديلس_هيستوري_ريسبونس": "syriatel.models.HistoryResponse",
    "سيرياتيل_موديلس_هيستوري_ريسبونس_فروم_قاموس": "syriatel.models.HistoryResponse.from_dict",
    "سيرياتيل_يكسيبتيونس_GSM_نوت_فاوند_خطأ": "syriatel.exceptions.GSMNotFoundError",
    "سيرياتيل_يكسيبتيونس_PIN_ينفاليد_خطأ": "syriatel.exceptions.PINInvalidError",
    "سيرياتيل_يكسيبتيونس_ريس_خطأ": "syriatel.exceptions.raise_error",
    "سيرياتيل_يكسيبتيونس_سوبسكريبتيون_منتهي_خطأ": "syriatel.exceptions.SubscriptionExpiredError",
    "سيرياتيل_يكسيبتيونس_سيرفير_مينتينانك_خطأ": "syriatel.exceptions.ServerMaintenanceError",
    "سيرياتيل_يكسيبتيونس_سيرياتيل_API_خطأ": "syriatel.exceptions.SyriatelAPIError",
    "سيرياتيل_يكسيبتيونس_فيتش_فيليد_خطأ": "syriatel.exceptions.FetchFailedError",
    "سيرياتيل_يكسيبتيونس_فيريفيكاتيون_ريكويريد_خطأ": "syriatel.exceptions.VerificationRequiredError",
    "سيرياتيل_يكسيبتيونس_فيريفيكاتيون_فيليد_خطأ": "syriatel.exceptions.VerificationFailedError",
    "سيرياتيل_يكسيبتيونس_لوجين_فيليد_خطأ": "syriatel.exceptions.LoginFailedError",
    "سيرياتيل_يكسيبتيونس_نوت_اوثوريزيد_خطأ": "syriatel.exceptions.NotAuthorizedError",
    "سيرياتيل_يكسيبتيونس_نيتورك_خطأ": "syriatel.exceptions.NetworkError",
    "سيرياتيل_يكسيبتيونس_ينفاليد_توكين_خطأ": "syriatel.exceptions.InvalidTokenError",
}

PYSYRIATEL_CONSTS = {
}

IMPORT_MODULES = ['syriatel', 'syriatel.client', 'syriatel.exceptions', 'syriatel.models']
IMPORT_CHECK = r"(?<![\w.])(?:syriatel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSYRIATEL_HELP = [
    "# pysyriatel - مكتبة syriatel للغة APL",
]

_PYSYRIATEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysyriatel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSYRIATEL_CONSTS:
        return PYSYRIATEL_CONSTS[word]
    if word in PYSYRIATEL_FUNCS:
        return PYSYRIATEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSYRIATEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSYRIATEL_TOKEN.sub(_pysyriatel_replace, text)
