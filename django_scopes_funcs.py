"""مولّد تلقائياً — مكتبة django_scopes لـ APL.

مكتبة django_scopes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_scopes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SCOPES_FUNCS = {
    "دجانجو_سكوبيس_حالة_جلب_سكوب": "django_scopes.state.get_scope",
    "دجانجو_سكوبيس_حالة_سكوب": "django_scopes.state.scope",
    "دجانجو_سكوبيس_حالة_سكوبيس_ديسابليد": "django_scopes.state.scopes_disabled",
    "دجانجو_سكوبيس_فورمس_ساف_موديل_تشويك_فيلد": "django_scopes.forms.SafeModelChoiceField",
    "دجانجو_سكوبيس_فورمس_ساف_موديل_مولتيبل_تشويك_فيلد": "django_scopes.forms.SafeModelMultipleChoiceField",
    "دجانجو_سكوبيس_ماناجير_ديسابليد_كويري_ضبط": "django_scopes.manager.DisabledQuerySet",
    "دجانجو_سكوبيس_ماناجير_ديسابليد_كويري_ضبط_خطأ": "django_scopes.manager.DisabledQuerySet.error",
    "دجانجو_سكوبيس_ماناجير_ديسابليد_كويري_ضبط_لاشيء": "django_scopes.manager.DisabledQuerySet.none",
    "دجانجو_سكوبيس_ماناجير_سكوبيد_ماناجير": "django_scopes.manager.ScopedManager",
    "دجانجو_سكوبيس_يكسيبتيونس_سكوب_خطأ": "django_scopes.exceptions.ScopeError",
}

DJANGO_SCOPES_CONSTS = {
}

IMPORT_MODULES = ['django_scopes', 'django_scopes.exceptions', 'django_scopes.forms', 'django_scopes.manager', 'django_scopes.state']
IMPORT_CHECK = r"(?<![\w.])(?:django_scopes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SCOPES_HELP = [
    "# django_scopes - مكتبة django_scopes للغة APL",
]

_DJANGO_SCOPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_scopes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SCOPES_CONSTS:
        return DJANGO_SCOPES_CONSTS[word]
    if word in DJANGO_SCOPES_FUNCS:
        return DJANGO_SCOPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SCOPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SCOPES_TOKEN.sub(_django_scopes_replace, text)
