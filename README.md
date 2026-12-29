Last updated: 2026-12-08

# مكتبة pysyriatel للغة APL

مكتبة syriatel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `syriatel`.

## التثبيت

```
عمار مكتبة تحميل pysyriatel
```

أو من داخل مشروعك:

```apl
استورد syriatel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `syriatel`، فلازم تكون متسطبة:

```
pip install PySyriatel
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 43، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيرياتيل_كلينت_سيرياتيل_API` | `syriatel.client.SyriatelAPI` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_أغلق` | `syriatel.client.SyriatelAPI.close` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_تزامن` | `syriatel.client.SyriatelAPISync` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_تزامن_أغلق` | `syriatel.client.SyriatelAPISync.close` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_أرقام` | `syriatel.client.SyriatelAPISync.get_numbers` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_أرقام_كوديس` | `syriatel.client.SyriatelAPISync.get_numbers_codes` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_تزامن_جلب_كوديس` | `syriatel.client.SyriatelAPISync.get_codes` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_جلب_أرقام` | `syriatel.client.SyriatelAPI.get_numbers` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_جلب_أرقام_كوديس` | `syriatel.client.SyriatelAPI.get_numbers_codes` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_API_جلب_كوديس` | `syriatel.client.SyriatelAPI.get_codes` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش` | `syriatel.client.SyriatelCash` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_بالانك` | `syriatel.client.SyriatelCash.balance` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن` | `syriatel.client.SyriatelCashSync` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_بالانك` | `syriatel.client.SyriatelCashSync.balance` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جد_ترانساكتيون_حسب_رقم` | `syriatel.client.SyriatelCashSync.find_transaction_by_number` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جد_ينكومينج_ترانساكتيون` | `syriatel.client.SyriatelCashSync.find_incoming_transaction` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جلب_اوتجوينج_هيستوري` | `syriatel.client.SyriatelCashSync.get_outgoing_history` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_تزامن_جلب_ينكومينج_هيستوري` | `syriatel.client.SyriatelCashSync.get_incoming_history` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_جد_ترانساكتيون_حسب_رقم` | `syriatel.client.SyriatelCash.find_transaction_by_number` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_جد_ينكومينج_ترانساكتيون` | `syriatel.client.SyriatelCash.find_incoming_transaction` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_جلب_اوتجوينج_هيستوري` | `syriatel.client.SyriatelCash.get_outgoing_history` | دالة |
| `سيرياتيل_كلينت_سيرياتيل_كاش_جلب_ينكومينج_هيستوري` | `syriatel.client.SyriatelCash.get_incoming_history` | دالة |
| `سيرياتيل_موديلس_بالانك_ريسبونس` | `syriatel.models.BalanceResponse` | دالة |
| `سيرياتيل_موديلس_بالانك_ريسبونس_فروم_قاموس` | `syriatel.models.BalanceResponse.from_dict` | دالة |
| `سيرياتيل_موديلس_ترانساكتيون` | `syriatel.models.Transaction` | دالة |
| `سيرياتيل_موديلس_ترانساكتيون_فروم_قاموس` | `syriatel.models.Transaction.from_dict` | دالة |
| `سيرياتيل_موديلس_رقم_ويث_كود` | `syriatel.models.NumberWithCode` | دالة |
| `سيرياتيل_موديلس_رقم_ويث_كود_فروم_قاموس` | `syriatel.models.NumberWithCode.from_dict` | دالة |
| `سيرياتيل_موديلس_هيستوري_ريسبونس` | `syriatel.models.HistoryResponse` | دالة |
| `سيرياتيل_موديلس_هيستوري_ريسبونس_فروم_قاموس` | `syriatel.models.HistoryResponse.from_dict` | دالة |
| `سيرياتيل_يكسيبتيونس_GSM_نوت_فاوند_خطأ` | `syriatel.exceptions.GSMNotFoundError` | دالة |
| `سيرياتيل_يكسيبتيونس_PIN_ينفاليد_خطأ` | `syriatel.exceptions.PINInvalidError` | دالة |
| `سيرياتيل_يكسيبتيونس_ريس_خطأ` | `syriatel.exceptions.raise_error` | دالة |
| `سيرياتيل_يكسيبتيونس_سوبسكريبتيون_منتهي_خطأ` | `syriatel.exceptions.SubscriptionExpiredError` | دالة |
| `سيرياتيل_يكسيبتيونس_سيرفير_مينتينانك_خطأ` | `syriatel.exceptions.ServerMaintenanceError` | دالة |
| `سيرياتيل_يكسيبتيونس_سيرياتيل_API_خطأ` | `syriatel.exceptions.SyriatelAPIError` | دالة |
| `سيرياتيل_يكسيبتيونس_فيتش_فيليد_خطأ` | `syriatel.exceptions.FetchFailedError` | دالة |
| `سيرياتيل_يكسيبتيونس_فيريفيكاتيون_ريكويريد_خطأ` | `syriatel.exceptions.VerificationRequiredError` | دالة |
| `سيرياتيل_يكسيبتيونس_فيريفيكاتيون_فيليد_خطأ` | `syriatel.exceptions.VerificationFailedError` | دالة |
| `سيرياتيل_يكسيبتيونس_لوجين_فيليد_خطأ` | `syriatel.exceptions.LoginFailedError` | دالة |
| `سيرياتيل_يكسيبتيونس_نوت_اوثوريزيد_خطأ` | `syriatel.exceptions.NotAuthorizedError` | دالة |
| `سيرياتيل_يكسيبتيونس_نيتورك_خطأ` | `syriatel.exceptions.NetworkError` | دالة |
| `سيرياتيل_يكسيبتيونس_ينفاليد_توكين_خطأ` | `syriatel.exceptions.InvalidTokenError` | دالة |
