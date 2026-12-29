Last updated: 2026-12-10

# مكتبة pathlib_abc للغة APL

مكتبة pathlib_abc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathlib_abc`.

## التثبيت

```
عمار مكتبة تحميل pathlib_abc
```

أو من داخل مشروعك:

```apl
استورد pathlib_abc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathlib_abc`، فلازم تكون متسطبة:

```
pip install pathlib_abc
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثليب_ابك_جوينابل_مسار` | `pathlib_abc.JoinablePath` | دالة |
| `باثليب_ابك_جوينابل_مسار_جوينباث` | `pathlib_abc.JoinablePath.joinpath` | دالة |
| `باثليب_ابك_جوينابل_مسار_ريلاتيف_إلى` | `pathlib_abc.JoinablePath.relative_to` | دالة |
| `باثليب_ابك_جوينابل_مسار_فول_طابق` | `pathlib_abc.JoinablePath.full_match` | دالة |
| `باثليب_ابك_جوينابل_مسار_هل_ريلاتيف_إلى` | `pathlib_abc.JoinablePath.is_relative_to` | دالة |
| `باثليب_ابك_جوينابل_مسار_ويث_اسم` | `pathlib_abc.JoinablePath.with_name` | دالة |
| `باثليب_ابك_جوينابل_مسار_ويث_ستيم` | `pathlib_abc.JoinablePath.with_stem` | دالة |
| `باثليب_ابك_جوينابل_مسار_ويث_سوفيكس` | `pathlib_abc.JoinablePath.with_suffix` | دالة |
| `باثليب_ابك_جوينابل_مسار_ويث_سيجمينتس` | `pathlib_abc.JoinablePath.with_segments` | دالة |
| `باثليب_ابك_ريدابل_مسار` | `pathlib_abc.ReadablePath` | دالة |
| `باثليب_ابك_ريدابل_مسار_اقرأ_بايتات` | `pathlib_abc.ReadablePath.read_bytes` | دالة |
| `باثليب_ابك_ريدابل_مسار_اقرأ_نص` | `pathlib_abc.ReadablePath.read_text` | دالة |
| `باثليب_ابك_ريدابل_مسار_انسخ` | `pathlib_abc.ReadablePath.copy` | دالة |
| `باثليب_ابك_ريدابل_مسار_انسخ_ينتو` | `pathlib_abc.ReadablePath.copy_into` | دالة |
| `باثليب_ابك_ريدابل_مسار_جلوب` | `pathlib_abc.ReadablePath.glob` | دالة |
| `باثليب_ابك_ريدابل_مسار_ريدلينك` | `pathlib_abc.ReadablePath.readlink` | دالة |
| `باثليب_ابك_ريدابل_مسار_والك` | `pathlib_abc.ReadablePath.walk` | دالة |
| `باثليب_ابك_ريدابل_مسار_يتيردير` | `pathlib_abc.ReadablePath.iterdir` | دالة |
| `باثليب_ابك_مسار_بارسير` | `pathlib_abc.PathParser` | دالة |
| `باثليب_ابك_مسار_بارسير_سبليتيكست` | `pathlib_abc.PathParser.splitext` | دالة |
| `باثليب_ابك_مسار_بارسير_قسّم` | `pathlib_abc.PathParser.split` | دالة |
| `باثليب_ابك_مسار_بارسير_نورمكاس` | `pathlib_abc.PathParser.normcase` | دالة |
| `باثليب_ابك_مسار_معلومات` | `pathlib_abc.PathInfo` | دالة |
| `باثليب_ابك_مسار_معلومات_هل_دير` | `pathlib_abc.PathInfo.is_dir` | دالة |
| `باثليب_ابك_مسار_معلومات_هل_سيملينك` | `pathlib_abc.PathInfo.is_symlink` | دالة |
| `باثليب_ابك_مسار_معلومات_هل_ملف` | `pathlib_abc.PathInfo.is_file` | دالة |
| `باثليب_ابك_مسار_معلومات_يكسيستس` | `pathlib_abc.PathInfo.exists` | دالة |
| `باثليب_ابك_وريتابل_مسار` | `pathlib_abc.WritablePath` | دالة |
| `باثليب_ابك_وريتابل_مسار_اكتب_بايتات` | `pathlib_abc.WritablePath.write_bytes` | دالة |
| `باثليب_ابك_وريتابل_مسار_اكتب_نص` | `pathlib_abc.WritablePath.write_text` | دالة |
| `باثليب_ابك_وريتابل_مسار_سيملينك_إلى` | `pathlib_abc.WritablePath.symlink_to` | دالة |
| `باثليب_ابك_وريتابل_مسار_مكدير` | `pathlib_abc.WritablePath.mkdir` | دالة |
