Last updated: 2026-12-08

# مكتبة py_pnadc للغة APL

مكتبة pnadc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pnadc`.

## التثبيت

```
عمار مكتبة تحميل py_pnadc
```

أو من داخل مشروعك:

```apl
استورد pnadc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pnadc`، فلازم تكون متسطبة:

```
pip install py-pnadc
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 8، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بنادك_بروسيسينج_إنشاء_فريد_مفاتيح` | `pnadc.processing.create_unique_keys` | دالة |
| `بنادك_بروسيسينج_تكست_إلى_باركويت` | `pnadc.processing.txt_to_parquet` | دالة |
| `بنادك_بيبيلين_حمّل_ميكروداتا` | `pnadc.pipeline.load_microdata` | دالة |
| `بنادك_دونلودس_دونلود_ميكروداتا` | `pnadc.downloads.download_microdata` | دالة |
| `بنادك_وتيلس_بارس_لياوت_ميتاداتا` | `pnadc.utils.parse_layout_metadata` | دالة |
| `بنادك_وتيلس_دونلود_ثابت_ويدث_لياوت` | `pnadc.utils.download_fixed_width_layout` | دالة |
| `بنادك_وتيلس_ديتيكت_ينكودينج` | `pnadc.utils.detect_encoding` | دالة |
| `بنادك_وتيلس_ضبط_باركويت_مسار` | `pnadc.utils.set_parquet_path` | دالة |
| `بنادك_دونلودس_FTP_BASE_URL` | `pnadc.downloads.FTP_BASE_URL` | ثابت |
| `بنادك_كونستانتس_DOC_BASE_URL` | `pnadc.constants.DOC_BASE_URL` | ثابت |
| `بنادك_كونستانتس_FTP_BASE_URL` | `pnadc.constants.FTP_BASE_URL` | ثابت |
| `بنادك_كونستانتس_لياوت_ZIP_URL` | `pnadc.constants.LAYOUT_ZIP_URL` | ثابت |
| `بنادك_كونستانتس_لياوت_فيرسيون_DATE` | `pnadc.constants.LAYOUT_VERSION_DATE` | ثابت |
