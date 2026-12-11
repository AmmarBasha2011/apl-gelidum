"""مولّد تلقائياً — مكتبة gelidum لـ APL.

مكتبة gelidum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gelidum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GELIDUM_FUNCS = {
    "جيليدوم_تيبينج_فروزين": "gelidum.typing.Frozen",
    "جيليدوم_تيبينج_فريزابل": "gelidum.typing.Freezable",
    "جيليدوم_ديبيندينسيس_باكاج_هل_ينستاليد": "gelidum.dependencies.package_is_installed",
    "جيليدوم_ديكوراتورس_فريز_بارامس": "gelidum.decorators.freeze_params",
    "جيليدوم_ديكوراتورس_فريز_فريزابل": "gelidum.decorators.freeze_freezable",
    "جيليدوم_عند_فريز_عند_فريز_فونك_كريتور": "gelidum.on_freeze.on_freeze_func_creator",
    "جيليدوم_عند_فريز_عند_فريز_كوبير": "gelidum.on_freeze.OnFreezeCopier",
    "جيليدوم_عند_فريز_عند_فريز_وريجينال_وبج_تراكير": "gelidum.on_freeze.OnFreezeOriginalObjTracker",
    "جيليدوم_عند_فريز_عند_فريز_يدينتيتي_فونك": "gelidum.on_freeze.OnFreezeIdentityFunc",
    "جيليدوم_فروزين_فروزين_أساس_فروزين_أساس": "gelidum.frozen.frozen_base.FrozenBase",
    "جيليدوم_فروزين_فروزين_أساس_فروزين_أساس_جلب_جيليدوم_هوت_كلاس_اسم": "gelidum.frozen.frozen_base.FrozenBase.get_gelidum_hot_class_name",
    "جيليدوم_فروزين_فروزين_أساس_فروزين_أساس_جلب_جيليدوم_هوت_كلاس_مودول": "gelidum.frozen.frozen_base.FrozenBase.get_gelidum_hot_class_module",
    "جيليدوم_فروزين_فروزين_كلاس_كريتور_امسح_فروزين_كلاسيس": "gelidum.frozen.frozen_class_creator.clear_frozen_classes",
    "جيليدوم_فروزين_فروزين_كلاس_كريتور_جلب_فروزين_كلاس": "gelidum.frozen.frozen_class_creator.get_frozen_class",
    "جيليدوم_فروزين_فروزين_كلاس_كريتور_جلب_فروزين_كلاسيس": "gelidum.frozen.frozen_class_creator.get_frozen_classes",
    "جيليدوم_فروزين_فروزين_كلاس_كريتور_ماك_فروزين_كلاس": "gelidum.frozen.frozen_class_creator.make_frozen_class",
    "جيليدوم_فروزين_فروزين_كلاس_كريتور_ماك_فريد_كلاس": "gelidum.frozen.frozen_class_creator.make_unique_class",
    "جيليدوم_وتيلس_يسبويلتين": "gelidum.utils.isbuiltin",
    "جيليدوم_يكسيبتيونس_فروزين_استثناء": "gelidum.exceptions.FrozenException",
}

GELIDUM_CONSTS = {
    "جيليدوم_NUMPY_ينستاليد": "gelidum.NUMPY_INSTALLED",
    "جيليدوم_تيبينج_TYPE_تشيكينج": "gelidum.typing.TYPE_CHECKING",
    "جيليدوم_ديبيندينسيس_NUMPY_ينستاليد": "gelidum.dependencies.NUMPY_INSTALLED",
    "جيليدوم_كوليكتيونس_NUMPY_ينستاليد": "gelidum.collections.NUMPY_INSTALLED",
}

IMPORT_MODULES = ['gelidum', 'gelidum.collections', 'gelidum.collections.frozendict', 'gelidum.collections.frozenlist', 'gelidum.collections.frozenndarray', 'gelidum.collections.frozenzet', 'gelidum.decorators', 'gelidum.dependencies', 'gelidum.exceptions', 'gelidum.freeze', 'gelidum.frozen.frozen_base', 'gelidum.frozen.frozen_class_creator', 'gelidum.frozen.isfrozen', 'gelidum.on_freeze', 'gelidum.typing', 'gelidum.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gelidum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GELIDUM_HELP = [
    "# gelidum - مكتبة gelidum للغة APL",
]

_GELIDUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gelidum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GELIDUM_CONSTS:
        return GELIDUM_CONSTS[word]
    if word in GELIDUM_FUNCS:
        return GELIDUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GELIDUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GELIDUM_TOKEN.sub(_gelidum_replace, text)
