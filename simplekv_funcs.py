"""مولّد تلقائياً — مكتبة simplekv لـ APL.

مكتبة simplekv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplekv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLEKV_FUNCS = {
    "سيمبليكف_انسخ_ميكسين": "simplekv.CopyMixin",
    "سيمبليكف_انسخ_ميكسين_انسخ": "simplekv.CopyMixin.copy",
    "سيمبليكف_جيت_جيت_كوميت_ستور": "simplekv.git.GitCommitStore",
    "سيمبليكف_جيت_جيت_كوميت_ستور_تكرار_مفاتيح": "simplekv.git.GitCommitStore.iter_keys",
    "سيمبليكف_دب_سقل_SQL_التشيمي_ستور": "simplekv.db.sql.SQLAlchemyStore",
    "سيمبليكف_دب_سقل_SQL_التشيمي_ستور_تكرار_مفاتيح": "simplekv.db.sql.SQLAlchemyStore.iter_keys",
    "سيمبليكف_دب_مونجو_مونجو_ستور": "simplekv.db.mongo.MongoStore",
    "سيمبليكف_دب_مونجو_مونجو_ستور_تكرار_مفاتيح": "simplekv.db.mongo.MongoStore.iter_keys",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف": "simplekv.cache.CacheDecorator",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_احذف": "simplekv.cache.CacheDecorator.delete",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_افتح": "simplekv.cache.CacheDecorator.open",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_انسخ": "simplekv.cache.CacheDecorator.copy",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_بوت": "simplekv.cache.CacheDecorator.put",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_بوت_ملف": "simplekv.cache.CacheDecorator.put_file",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب": "simplekv.cache.CacheDecorator.get",
    "سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_ملف": "simplekv.cache.CacheDecorator.get_file",
    "سيمبليكف_فس_فيليسيستيم_ستور": "simplekv.fs.FilesystemStore",
    "سيمبليكف_فس_فيليسيستيم_ستور_تكرار_بريفيكسيس": "simplekv.fs.FilesystemStore.iter_prefixes",
    "سيمبليكف_فس_فيليسيستيم_ستور_تكرار_مفاتيح": "simplekv.fs.FilesystemStore.iter_keys",
    "سيمبليكف_فس_فيليسيستيم_ستور_مفاتيح": "simplekv.fs.FilesystemStore.keys",
    "سيمبليكف_فس_ويب_فيليسيستيم_ستور": "simplekv.fs.WebFilesystemStore",
    "سيمبليكف_كريبت_HMAC_مزخرف": "simplekv.crypt.HMACDecorator",
    "سيمبليكف_كريبت_HMAC_مزخرف_افتح": "simplekv.crypt.HMACDecorator.open",
    "سيمبليكف_كريبت_HMAC_مزخرف_انسخ": "simplekv.crypt.HMACDecorator.copy",
    "سيمبليكف_كريبت_HMAC_مزخرف_بوت": "simplekv.crypt.HMACDecorator.put",
    "سيمبليكف_كريبت_HMAC_مزخرف_بوت_ملف": "simplekv.crypt.HMACDecorator.put_file",
    "سيمبليكف_كريبت_HMAC_مزخرف_جلب": "simplekv.crypt.HMACDecorator.get",
    "سيمبليكف_كريبت_HMAC_مزخرف_جلب_ملف": "simplekv.crypt.HMACDecorator.get_file",
    "سيمبليكف_كريبت_فيريفيكاتيون_استثناء": "simplekv.crypt.VerificationException",
    "سيمبليكف_كونتريب_يكستينديد_كيسباك_ميكسين": "simplekv.contrib.ExtendedKeyspaceMixin",
    "سيمبليكف_مزخرف_URL_ينكود_مفاتيح_مزخرف": "simplekv.decorator.URLEncodeKeysDecorator",
    "سيمبليكف_مزخرف_اقرأ_فقط_مزخرف": "simplekv.decorator.ReadOnlyDecorator",
    "سيمبليكف_مزخرف_بريفيكس_مزخرف": "simplekv.decorator.PrefixDecorator",
    "سيمبليكف_مزخرف_ستور_مزخرف": "simplekv.decorator.StoreDecorator",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف": "simplekv.decorator.KeyTransformingDecorator",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_احذف": "simplekv.decorator.KeyTransformingDecorator.delete",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_افتح": "simplekv.decorator.KeyTransformingDecorator.open",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_انسخ": "simplekv.decorator.KeyTransformingDecorator.copy",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_بوت": "simplekv.decorator.KeyTransformingDecorator.put",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_بوت_ملف": "simplekv.decorator.KeyTransformingDecorator.put_file",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_تكرار_بريفيكسيس": "simplekv.decorator.KeyTransformingDecorator.iter_prefixes",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_تكرار_مفاتيح": "simplekv.decorator.KeyTransformingDecorator.iter_keys",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_جلب": "simplekv.decorator.KeyTransformingDecorator.get",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_جلب_ملف": "simplekv.decorator.KeyTransformingDecorator.get_file",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_مفاتيح": "simplekv.decorator.KeyTransformingDecorator.keys",
    "سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_ورل_فور": "simplekv.decorator.KeyTransformingDecorator.url_for",
    "سيمبليكف_مفتاح_قيمة_ستور": "simplekv.KeyValueStore",
    "سيمبليكف_مفتاح_قيمة_ستور_احذف": "simplekv.KeyValueStore.delete",
    "سيمبليكف_مفتاح_قيمة_ستور_افتح": "simplekv.KeyValueStore.open",
    "سيمبليكف_مفتاح_قيمة_ستور_بوت": "simplekv.KeyValueStore.put",
    "سيمبليكف_مفتاح_قيمة_ستور_بوت_ملف": "simplekv.KeyValueStore.put_file",
    "سيمبليكف_مفتاح_قيمة_ستور_تكرار_بريفيكسيس": "simplekv.KeyValueStore.iter_prefixes",
    "سيمبليكف_مفتاح_قيمة_ستور_تكرار_مفاتيح": "simplekv.KeyValueStore.iter_keys",
    "سيمبليكف_مفتاح_قيمة_ستور_جلب": "simplekv.KeyValueStore.get",
    "سيمبليكف_مفتاح_قيمة_ستور_جلب_ملف": "simplekv.KeyValueStore.get_file",
    "سيمبليكف_مفتاح_قيمة_ستور_مفاتيح": "simplekv.KeyValueStore.keys",
    "سيمبليكف_ميموري_ريديستور_ريديس_ستور": "simplekv.memory.redisstore.RedisStore",
    "سيمبليكف_ميموري_ريديستور_ريديس_ستور_تكرار_مفاتيح": "simplekv.memory.redisstore.RedisStore.iter_keys",
    "سيمبليكف_ميموري_ريديستور_ريديس_ستور_مفاتيح": "simplekv.memory.redisstore.RedisStore.keys",
    "سيمبليكف_ميموري_قاموس_ستور": "simplekv.memory.DictStore",
    "سيمبليكف_ميموري_قاموس_ستور_تكرار_مفاتيح": "simplekv.memory.DictStore.iter_keys",
    "سيمبليكف_نيت_بوتوستور_بوتو_ستور": "simplekv.net.botostore.BotoStore",
    "سيمبليكف_نيت_بوتوستور_بوتو_ستور_تكرار_مفاتيح": "simplekv.net.botostore.BotoStore.iter_keys",
    "سيمبليكف_نيت_بوتوستور_طبّق_بوتو_يكسيبتيونس": "simplekv.net.botostore.map_boto_exceptions",
    "سيمبليكف_ورل_مفتاح_قيمة_ستور": "simplekv.UrlKeyValueStore",
    "سيمبليكف_ورل_ميكسين": "simplekv.UrlMixin",
    "سيمبليكف_ورل_ميكسين_ورل_فور": "simplekv.UrlMixin.url_for",
    "سيمبليكف_وقت_إلى_ليف_ميكسين": "simplekv.TimeToLiveMixin",
    "سيمبليكف_وقت_إلى_ليف_ميكسين_بوت": "simplekv.TimeToLiveMixin.put",
    "سيمبليكف_وقت_إلى_ليف_ميكسين_بوت_ملف": "simplekv.TimeToLiveMixin.put_file",
    "سيمبليكف_يدجين_UUID_مزخرف": "simplekv.idgen.UUIDDecorator",
    "سيمبليكف_يدجين_UUID_مزخرف_بوت": "simplekv.idgen.UUIDDecorator.put",
    "سيمبليكف_يدجين_UUID_مزخرف_بوت_ملف": "simplekv.idgen.UUIDDecorator.put_file",
    "سيمبليكف_يدجين_هاش_مزخرف": "simplekv.idgen.HashDecorator",
    "سيمبليكف_يدجين_هاش_مزخرف_بوت": "simplekv.idgen.HashDecorator.put",
    "سيمبليكف_يدجين_هاش_مزخرف_بوت_ملف": "simplekv.idgen.HashDecorator.put_file",
}

SIMPLEKV_CONSTS = {
    "سيمبليكف_NOT_SET": "simplekv.NOT_SET",
    "سيمبليكف_VALID_KEY_ريجيكسب": "simplekv.VALID_KEY_REGEXP",
    "سيمبليكف_VALID_NON_NUM": "simplekv.VALID_NON_NUM",
    "سيمبليكف_جيت_جيت_كوميت_ستور_اوثور": "simplekv.git.GitCommitStore.AUTHOR",
    "سيمبليكف_فوريفير": "simplekv.FOREVER",
    "سيمبليكف_كونتريب_VALID_KEY_ريجيكسب_يكستينديد": "simplekv.contrib.VALID_KEY_REGEXP_EXTENDED",
    "سيمبليكف_كونتريب_VALID_NON_NUM": "simplekv.contrib.VALID_NON_NUM",
    "سيمبليكف_كونتريب_VALID_NON_NUM_يكستينديد": "simplekv.contrib.VALID_NON_NUM_EXTENDED",
    "سيمبليكف_ميموري_ريديستور_NOT_SET": "simplekv.memory.redisstore.NOT_SET",
    "سيمبليكف_ميموري_ريديستور_فوريفير": "simplekv.memory.redisstore.FOREVER",
}

IMPORT_MODULES = ['simplekv', 'simplekv.cache', 'simplekv.contrib', 'simplekv.crypt', 'simplekv.db.mongo', 'simplekv.db.sql', 'simplekv.decorator', 'simplekv.fs', 'simplekv.git', 'simplekv.idgen', 'simplekv.memory', 'simplekv.memory.redisstore', 'simplekv.net.botostore']
IMPORT_CHECK = r"(?<![\w.])(?:simplekv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLEKV_HELP = [
    "# simplekv - مكتبة simplekv للغة APL",
]

_SIMPLEKV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simplekv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLEKV_CONSTS:
        return SIMPLEKV_CONSTS[word]
    if word in SIMPLEKV_FUNCS:
        return SIMPLEKV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLEKV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLEKV_TOKEN.sub(_simplekv_replace, text)
