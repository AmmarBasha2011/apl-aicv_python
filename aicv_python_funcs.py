"""مولّد تلقائياً — مكتبة aicv_python لـ APL.

مكتبة aicv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aicv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AICV_PYTHON_FUNCS = {
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت": "aicv.async_client.AsyncAiCVClient",
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_أغلق": "aicv.async_client.AsyncAiCVClient.close",
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_باتش_جلب_ريسوم_سوجيستيونس": "aicv.async_client.AsyncAiCVClient.batch_get_resume_suggestions",
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_جلب_اكاونت_معلومات": "aicv.async_client.AsyncAiCVClient.get_account_info",
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_جلب_ريسوم_سوجيستيونس": "aicv.async_client.AsyncAiCVClient.get_resume_suggestions",
    "يكف_اسينك_كلينت_اسينك_ي_CV_كلينت_هيلث_تشيك": "aicv.async_client.AsyncAiCVClient.health_check",
    "يكف_اسينك_كلينت_جلب_ريسوم_سوجيستيونس_اسينك": "aicv.async_client.get_resume_suggestions_async",
    "يكف_كلي_مين": "aicv.cli.main",
    "يكف_كلينت_ي_CV_كلينت": "aicv.client.AiCVClient",
    "يكف_كلينت_ي_CV_كلينت_أغلق": "aicv.client.AiCVClient.close",
    "يكف_كلينت_ي_CV_كلينت_جلب_ريسوم_سوجيستيونس": "aicv.client.AiCVClient.get_resume_suggestions",
    "يكف_يكسيبتيونس_API_خطأ": "aicv.exceptions.APIError",
    "يكف_يكسيبتيونس_اوثينتيكاتيون_خطأ": "aicv.exceptions.AuthenticationError",
    "يكف_يكسيبتيونس_فاليداتيون_خطأ": "aicv.exceptions.ValidationError",
    "يكف_يكسيبتيونس_معدل_حد_خطأ": "aicv.exceptions.RateLimitError",
    "يكف_يكسيبتيونس_نيتورك_خطأ": "aicv.exceptions.NetworkError",
    "يكف_يكسيبتيونس_ي_CV_خطأ": "aicv.exceptions.AiCVError",
}

AICV_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['aicv', 'aicv.async_client', 'aicv.cli', 'aicv.client', 'aicv.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:aicv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AICV_PYTHON_HELP = [
    "# aicv_python - مكتبة aicv للغة APL",
]

_AICV_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aicv_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AICV_PYTHON_CONSTS:
        return AICV_PYTHON_CONSTS[word]
    if word in AICV_PYTHON_FUNCS:
        return AICV_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AICV_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AICV_PYTHON_TOKEN.sub(_aicv_python_replace, text)
