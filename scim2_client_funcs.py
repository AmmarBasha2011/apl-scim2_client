"""مولّد تلقائياً — مكتبة scim2_client لـ APL.

مكتبة scim2_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scim2_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIM2_CLIENT_FUNCS = {
    "سيم_2_كلينت_كلينت_SCIM_كلينت": "scim2_client.client.SCIMClient",
    "سيم_2_كلينت_كلينت_SCIM_كلينت_بويلد_ريساورك_موديلس": "scim2_client.client.SCIMClient.build_resource_models",
    "سيم_2_كلينت_كلينت_SCIM_كلينت_تشيك_ريسبونس": "scim2_client.client.SCIMClient.check_response",
    "سيم_2_كلينت_كلينت_SCIM_كلينت_جلب_ريساورك_موديل": "scim2_client.client.SCIMClient.get_resource_model",
    "سيم_2_كلينت_كلينت_SCIM_كلينت_ريجيستير_نيف_ريساورك_أنواع": "scim2_client.client.SCIMClient.register_naive_resource_types",
    "سيم_2_كلينت_كلينت_SCIM_كلينت_ريساورك_يندبوينت": "scim2_client.client.SCIMClient.resource_endpoint",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت": "scim2_client.client.BaseAsyncSCIMClient",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_إنشاء": "scim2_client.client.BaseAsyncSCIMClient.create",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_احذف": "scim2_client.client.BaseAsyncSCIMClient.delete",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_بولك": "scim2_client.client.BaseAsyncSCIMClient.bulk",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_ديسكوفير": "scim2_client.client.BaseAsyncSCIMClient.discover",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_ريبلاك": "scim2_client.client.BaseAsyncSCIMClient.replace",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_ريكويست": "scim2_client.client.BaseAsyncSCIMClient.request",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_سيرتش": "scim2_client.client.BaseAsyncSCIMClient.search",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_كويري": "scim2_client.client.BaseAsyncSCIMClient.query",
    "سيم_2_كلينت_كلينت_أساس_اسينك_SCIM_كلينت_موديفي": "scim2_client.client.BaseAsyncSCIMClient.modify",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت": "scim2_client.client.BaseSyncSCIMClient",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_إنشاء": "scim2_client.client.BaseSyncSCIMClient.create",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_احذف": "scim2_client.client.BaseSyncSCIMClient.delete",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_بولك": "scim2_client.client.BaseSyncSCIMClient.bulk",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_ديسكوفير": "scim2_client.client.BaseSyncSCIMClient.discover",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_ريبلاك": "scim2_client.client.BaseSyncSCIMClient.replace",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_ريكويست": "scim2_client.client.BaseSyncSCIMClient.request",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_سيرتش": "scim2_client.client.BaseSyncSCIMClient.search",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_كويري": "scim2_client.client.BaseSyncSCIMClient.query",
    "سيم_2_كلينت_كلينت_أساس_تزامن_SCIM_كلينت_موديفي": "scim2_client.client.BaseSyncSCIMClient.modify",
    "سيم_2_كلينت_كلينت_ديسكريب_ريساورك_موديلس": "scim2_client.client.describe_resource_models",
    "سيم_2_كلينت_كلينت_راو_ريسبونس": "scim2_client.client.RawResponse",
    "سيم_2_كلينت_كلينت_ريسبونس_هيديرس": "scim2_client.client.ResponseHeaders",
    "سيم_2_كلينت_كلينت_ريسبونس_هيديرس_جلب": "scim2_client.client.ResponseHeaders.get",
    "سيم_2_كلينت_كلينت_ريكويست_بيلود": "scim2_client.client.RequestPayload",
    "سيم_2_كلينت_يرورس_SCIM_ريسبونس_استثناء": "scim2_client.errors.SCIMResponseException",
    "سيم_2_كلينت_يرورس_SCIM_كلينت_استثناء": "scim2_client.errors.SCIMClientException",
    "سيم_2_كلينت_يرورس_ريسبونس_بيلود_فاليداتيون_استثناء": "scim2_client.errors.ResponsePayloadValidationException",
    "سيم_2_كلينت_يرورس_ريكويست_فاليداتيون_استثناء": "scim2_client.errors.request_validation_exception",
    "سيم_2_كلينت_يرورس_ريكويست_نيتورك_استثناء": "scim2_client.errors.RequestNetworkException",
    "سيم_2_كلينت_يرورس_ونيكسبيكتيد_ستاتوس_كود_استثناء": "scim2_client.errors.UnexpectedStatusCodeException",
    "سيم_2_كلينت_يرورس_ونيكسبيكتيد_كونتينت_فورمات_استثناء": "scim2_client.errors.UnexpectedContentFormatException",
    "سيم_2_كلينت_يرورس_ونيكسبيكتيد_كونتينت_نوع_استثناء": "scim2_client.errors.UnexpectedContentTypeException",
    "سيم_2_كلينت_يرورس_ينفاليد_سيرفيك_ديسكريبتيون_استثناء": "scim2_client.errors.InvalidServiceDescriptionException",
    "سيم_2_كلينت_ينجينيس_اسجي_اسجيسيم_كلينت": "scim2_client.engines.asgi.ASGISCIMClient",
    "سيم_2_كلينت_ينجينيس_اسجي_اسجيسيم_كلينت_ريكويست": "scim2_client.engines.asgi.ASGISCIMClient.request",
    "سيم_2_كلينت_ينجينيس_هتبكس_2_اسينك_SCIM_كلينت": "scim2_client.engines.httpx2.AsyncSCIMClient",
    "سيم_2_كلينت_ينجينيس_هتبكس_2_اسينك_SCIM_كلينت_ريكويست": "scim2_client.engines.httpx2.AsyncSCIMClient.request",
    "سيم_2_كلينت_ينجينيس_هتبكس_2_تزامن_SCIM_كلينت": "scim2_client.engines.httpx2.SyncSCIMClient",
    "سيم_2_كلينت_ينجينيس_هتبكس_2_تزامن_SCIM_كلينت_ريكويست": "scim2_client.engines.httpx2.SyncSCIMClient.request",
    "سيم_2_كلينت_ينجينيس_وسجي_وسجيسيم_كلينت": "scim2_client.engines.wsgi.WSGISCIMClient",
    "سيم_2_كلينت_ينجينيس_وسجي_وسجيسيم_كلينت_ريكويست": "scim2_client.engines.wsgi.WSGISCIMClient.request",
    "سيم_2_كلينت_ينجينيس_ويركزيوج_تيست_SCIM_كلينت": "scim2_client.engines.werkzeug.TestSCIMClient",
    "سيم_2_كلينت_ينجينيس_ويركزيوج_تيست_SCIM_كلينت_ريكويست": "scim2_client.engines.werkzeug.TestSCIMClient.request",
    "سيم_2_كلينت_ينجينيس_ينبروسيس_ين_بروسيس_ريسبونس": "scim2_client.engines.inprocess.InProcessResponse",
    "سيم_2_كلينت_ينجينيس_ينبروسيس_ين_بروسيس_ريسبونس_جسون": "scim2_client.engines.inprocess.InProcessResponse.json",
}

SCIM2_CLIENT_CONSTS = {
    "سيم_2_كلينت_كلينت_NOT_موديفيد": "scim2_client.client.NOT_MODIFIED",
    "سيم_2_كلينت_يرورس_TYPE_تشيكينج": "scim2_client.errors.TYPE_CHECKING",
    "سيم_2_كلينت_ينجينيس_وسجي_TYPE_تشيكينج": "scim2_client.engines.wsgi.TYPE_CHECKING",
}

IMPORT_MODULES = ['scim2_client', 'scim2_client.client', 'scim2_client.engines.asgi', 'scim2_client.engines.httpx2', 'scim2_client.engines.inprocess', 'scim2_client.engines.werkzeug', 'scim2_client.engines.wsgi', 'scim2_client.errors']
IMPORT_CHECK = r"(?<![\w.])(?:scim2_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIM2_CLIENT_HELP = [
    "# scim2_client - مكتبة scim2_client للغة APL",
]

_SCIM2_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scim2_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIM2_CLIENT_CONSTS:
        return SCIM2_CLIENT_CONSTS[word]
    if word in SCIM2_CLIENT_FUNCS:
        return SCIM2_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIM2_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIM2_CLIENT_TOKEN.sub(_scim2_client_replace, text)
