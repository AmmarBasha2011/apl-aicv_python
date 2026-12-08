# مكتبة aicv_python للغة APL

مكتبة aicv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aicv`.

## التثبيت

```
عمار مكتبة تحميل aicv_python
```

أو من داخل مشروعك:

```apl
استورد aicv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aicv`، فلازم تكون متسطبة:

```
pip install aicv-python
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 17، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت` | `aicv.async_client.AsyncAiCVClient` | دالة |
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_أغلق` | `aicv.async_client.AsyncAiCVClient.close` | دالة |
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_باتش_جلب_ريسوم_سوجيستيونس` | `aicv.async_client.AsyncAiCVClient.batch_get_resume_suggestions` | دالة |
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_جلب_اكاونت_معلومات` | `aicv.async_client.AsyncAiCVClient.get_account_info` | دالة |
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_جلب_ريسوم_سوجيستيونس` | `aicv.async_client.AsyncAiCVClient.get_resume_suggestions` | دالة |
| `يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_هيلث_تشيك` | `aicv.async_client.AsyncAiCVClient.health_check` | دالة |
| `يكف_اسينك_كلينت_جلب_ريسوم_سوجيستيونس_اسينك` | `aicv.async_client.get_resume_suggestions_async` | دالة |
| `يكف_كلي_مين` | `aicv.cli.main` | دالة |
| `يكف_كلينت_ي_CV_كلينت` | `aicv.client.AiCVClient` | دالة |
| `يكف_كلينت_ي_CV_كلينت_أغلق` | `aicv.client.AiCVClient.close` | دالة |
| `يكف_كلينت_ي_CV_كلينت_جلب_ريسوم_سوجيستيونس` | `aicv.client.AiCVClient.get_resume_suggestions` | دالة |
| `يكف_يكسيبتيونس_API_خطأ` | `aicv.exceptions.APIError` | دالة |
| `يكف_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `aicv.exceptions.AuthenticationError` | دالة |
| `يكف_يكسيبتيونس_فاليداتيون_خطأ` | `aicv.exceptions.ValidationError` | دالة |
| `يكف_يكسيبتيونس_معدل_حد_خطأ` | `aicv.exceptions.RateLimitError` | دالة |
| `يكف_يكسيبتيونس_نيتورك_خطأ` | `aicv.exceptions.NetworkError` | دالة |
| `يكف_يكسيبتيونس_ي_CV_خطأ` | `aicv.exceptions.AiCVError` | دالة |
