Last updated: 2026-12-07

# مكتبة simplekv للغة APL

مكتبة simplekv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simplekv`.

## التثبيت

```
عمار مكتبة تحميل simplekv
```

أو من داخل مشروعك:

```apl
استورد simplekv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simplekv`، فلازم تكون متسطبة:

```
pip install simplekv
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 76، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبليكف_انسخ_ميكسين` | `simplekv.CopyMixin` | دالة |
| `سيمبليكف_انسخ_ميكسين_انسخ` | `simplekv.CopyMixin.copy` | دالة |
| `سيمبليكف_جيت_جيت_كوميت_ستور` | `simplekv.git.GitCommitStore` | دالة |
| `سيمبليكف_جيت_جيت_كوميت_ستور_تكرار_مفاتيح` | `simplekv.git.GitCommitStore.iter_keys` | دالة |
| `سيمبليكف_دب_سقل_SQL_التشيمي_ستور` | `simplekv.db.sql.SQLAlchemyStore` | دالة |
| `سيمبليكف_دب_سقل_SQL_التشيمي_ستور_تكرار_مفاتيح` | `simplekv.db.sql.SQLAlchemyStore.iter_keys` | دالة |
| `سيمبليكف_دب_مونجو_مونجو_ستور` | `simplekv.db.mongo.MongoStore` | دالة |
| `سيمبليكف_دب_مونجو_مونجو_ستور_تكرار_مفاتيح` | `simplekv.db.mongo.MongoStore.iter_keys` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف` | `simplekv.cache.CacheDecorator` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_احذف` | `simplekv.cache.CacheDecorator.delete` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_افتح` | `simplekv.cache.CacheDecorator.open` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_انسخ` | `simplekv.cache.CacheDecorator.copy` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_بوت` | `simplekv.cache.CacheDecorator.put` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_بوت_ملف` | `simplekv.cache.CacheDecorator.put_file` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب` | `simplekv.cache.CacheDecorator.get` | دالة |
| `سيمبليكف_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_ملف` | `simplekv.cache.CacheDecorator.get_file` | دالة |
| `سيمبليكف_فس_فيليسيستيم_ستور` | `simplekv.fs.FilesystemStore` | دالة |
| `سيمبليكف_فس_فيليسيستيم_ستور_تكرار_بريفيكسيس` | `simplekv.fs.FilesystemStore.iter_prefixes` | دالة |
| `سيمبليكف_فس_فيليسيستيم_ستور_تكرار_مفاتيح` | `simplekv.fs.FilesystemStore.iter_keys` | دالة |
| `سيمبليكف_فس_فيليسيستيم_ستور_مفاتيح` | `simplekv.fs.FilesystemStore.keys` | دالة |
| `سيمبليكف_فس_ويب_فيليسيستيم_ستور` | `simplekv.fs.WebFilesystemStore` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف` | `simplekv.crypt.HMACDecorator` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_افتح` | `simplekv.crypt.HMACDecorator.open` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_انسخ` | `simplekv.crypt.HMACDecorator.copy` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_بوت` | `simplekv.crypt.HMACDecorator.put` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_بوت_ملف` | `simplekv.crypt.HMACDecorator.put_file` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_جلب` | `simplekv.crypt.HMACDecorator.get` | دالة |
| `سيمبليكف_كريبت_HMAC_مزخرف_جلب_ملف` | `simplekv.crypt.HMACDecorator.get_file` | دالة |
| `سيمبليكف_كريبت_فيريفيكاتيون_استثناء` | `simplekv.crypt.VerificationException` | دالة |
| `سيمبليكف_كونتريب_يكستينديد_كيسباك_ميكسين` | `simplekv.contrib.ExtendedKeyspaceMixin` | دالة |
| `سيمبليكف_مزخرف_URL_ينكود_مفاتيح_مزخرف` | `simplekv.decorator.URLEncodeKeysDecorator` | دالة |
| `سيمبليكف_مزخرف_اقرأ_فقط_مزخرف` | `simplekv.decorator.ReadOnlyDecorator` | دالة |
| `سيمبليكف_مزخرف_بريفيكس_مزخرف` | `simplekv.decorator.PrefixDecorator` | دالة |
| `سيمبليكف_مزخرف_ستور_مزخرف` | `simplekv.decorator.StoreDecorator` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف` | `simplekv.decorator.KeyTransformingDecorator` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_احذف` | `simplekv.decorator.KeyTransformingDecorator.delete` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_افتح` | `simplekv.decorator.KeyTransformingDecorator.open` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_انسخ` | `simplekv.decorator.KeyTransformingDecorator.copy` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_بوت` | `simplekv.decorator.KeyTransformingDecorator.put` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_بوت_ملف` | `simplekv.decorator.KeyTransformingDecorator.put_file` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_تكرار_بريفيكسيس` | `simplekv.decorator.KeyTransformingDecorator.iter_prefixes` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_تكرار_مفاتيح` | `simplekv.decorator.KeyTransformingDecorator.iter_keys` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_جلب` | `simplekv.decorator.KeyTransformingDecorator.get` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_جلب_ملف` | `simplekv.decorator.KeyTransformingDecorator.get_file` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_مفاتيح` | `simplekv.decorator.KeyTransformingDecorator.keys` | دالة |
| `سيمبليكف_مزخرف_مفتاح_ترانسفورمينج_مزخرف_ورل_فور` | `simplekv.decorator.KeyTransformingDecorator.url_for` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور` | `simplekv.KeyValueStore` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_احذف` | `simplekv.KeyValueStore.delete` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_افتح` | `simplekv.KeyValueStore.open` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_بوت` | `simplekv.KeyValueStore.put` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_بوت_ملف` | `simplekv.KeyValueStore.put_file` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_تكرار_بريفيكسيس` | `simplekv.KeyValueStore.iter_prefixes` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_تكرار_مفاتيح` | `simplekv.KeyValueStore.iter_keys` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_جلب` | `simplekv.KeyValueStore.get` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_جلب_ملف` | `simplekv.KeyValueStore.get_file` | دالة |
| `سيمبليكف_مفتاح_قيمة_ستور_مفاتيح` | `simplekv.KeyValueStore.keys` | دالة |
| `سيمبليكف_ميموري_ريديستور_ريديس_ستور` | `simplekv.memory.redisstore.RedisStore` | دالة |
| `سيمبليكف_ميموري_ريديستور_ريديس_ستور_تكرار_مفاتيح` | `simplekv.memory.redisstore.RedisStore.iter_keys` | دالة |
| `سيمبليكف_ميموري_ريديستور_ريديس_ستور_مفاتيح` | `simplekv.memory.redisstore.RedisStore.keys` | دالة |
| `سيمبليكف_ميموري_قاموس_ستور` | `simplekv.memory.DictStore` | دالة |
| `سيمبليكف_ميموري_قاموس_ستور_تكرار_مفاتيح` | `simplekv.memory.DictStore.iter_keys` | دالة |
| `سيمبليكف_نيت_بوتوستور_بوتو_ستور` | `simplekv.net.botostore.BotoStore` | دالة |
| `سيمبليكف_نيت_بوتوستور_بوتو_ستور_تكرار_مفاتيح` | `simplekv.net.botostore.BotoStore.iter_keys` | دالة |
| `سيمبليكف_نيت_بوتوستور_طبّق_بوتو_يكسيبتيونس` | `simplekv.net.botostore.map_boto_exceptions` | دالة |
| `سيمبليكف_ورل_مفتاح_قيمة_ستور` | `simplekv.UrlKeyValueStore` | دالة |
| `سيمبليكف_ورل_ميكسين` | `simplekv.UrlMixin` | دالة |
| `سيمبليكف_ورل_ميكسين_ورل_فور` | `simplekv.UrlMixin.url_for` | دالة |
| `سيمبليكف_وقت_إلى_ليف_ميكسين` | `simplekv.TimeToLiveMixin` | دالة |
| `سيمبليكف_وقت_إلى_ليف_ميكسين_بوت` | `simplekv.TimeToLiveMixin.put` | دالة |
| `سيمبليكف_وقت_إلى_ليف_ميكسين_بوت_ملف` | `simplekv.TimeToLiveMixin.put_file` | دالة |
| `سيمبليكف_يدجين_UUID_مزخرف` | `simplekv.idgen.UUIDDecorator` | دالة |
| `سيمبليكف_يدجين_UUID_مزخرف_بوت` | `simplekv.idgen.UUIDDecorator.put` | دالة |
| `سيمبليكف_يدجين_UUID_مزخرف_بوت_ملف` | `simplekv.idgen.UUIDDecorator.put_file` | دالة |
| `سيمبليكف_يدجين_هاش_مزخرف` | `simplekv.idgen.HashDecorator` | دالة |
| `سيمبليكف_يدجين_هاش_مزخرف_بوت` | `simplekv.idgen.HashDecorator.put` | دالة |
| `سيمبليكف_يدجين_هاش_مزخرف_بوت_ملف` | `simplekv.idgen.HashDecorator.put_file` | دالة |
| `سيمبليكف_NOT_SET` | `simplekv.NOT_SET` | ثابت |
| `سيمبليكف_VALID_KEY_ريجيكسب` | `simplekv.VALID_KEY_REGEXP` | ثابت |
| `سيمبليكف_VALID_NON_NUM` | `simplekv.VALID_NON_NUM` | ثابت |
| `سيمبليكف_جيت_جيت_كوميت_ستور_اوثور` | `simplekv.git.GitCommitStore.AUTHOR` | ثابت |
| `سيمبليكف_فوريفير` | `simplekv.FOREVER` | ثابت |
| `سيمبليكف_كونتريب_VALID_KEY_ريجيكسب_يكستينديد` | `simplekv.contrib.VALID_KEY_REGEXP_EXTENDED` | ثابت |
| `سيمبليكف_كونتريب_VALID_NON_NUM` | `simplekv.contrib.VALID_NON_NUM` | ثابت |
| `سيمبليكف_كونتريب_VALID_NON_NUM_يكستينديد` | `simplekv.contrib.VALID_NON_NUM_EXTENDED` | ثابت |
| `سيمبليكف_ميموري_ريديستور_NOT_SET` | `simplekv.memory.redisstore.NOT_SET` | ثابت |
| `سيمبليكف_ميموري_ريديستور_فوريفير` | `simplekv.memory.redisstore.FOREVER` | ثابت |
