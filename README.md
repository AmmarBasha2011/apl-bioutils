# مكتبة bioutils للغة APL

مكتبة bioutils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bioutils`.

## التثبيت

```
عمار مكتبة تحميل bioutils
```

أو من داخل مشروعك:

```apl
استورد bioutils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bioutils`، فلازم تكون متسطبة:

```
pip install bioutils
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 63، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بياوتيلس_اسيمبليس_جلب_اسيمبلي` | `bioutils.assemblies.get_assembly` | دالة |
| `بياوتيلس_اسيمبليس_جلب_اسيمبلي_ناميس` | `bioutils.assemblies.get_assembly_names` | دالة |
| `بياوتيلس_اسيمبليس_جلب_اسيمبليس` | `bioutils.assemblies.get_assemblies` | دالة |
| `بياوتيلس_اسيمبليس_ماك_اسم_اك_طبّق` | `bioutils.assemblies.make_name_ac_map` | دالة |
| `بياوتيلس_اسيمبليس_ماك_اك_اسم_طبّق` | `bioutils.assemblies.make_ac_name_map` | دالة |
| `بياوتيلس_اكسيسيونس_بريبيند_تشر` | `bioutils.accessions.prepend_chr` | دالة |
| `بياوتيلس_اكسيسيونس_تشر_22_XY` | `bioutils.accessions.chr22XY` | دالة |
| `بياوتيلس_اكسيسيونس_ستريب_تشر` | `bioutils.accessions.strip_chr` | دالة |
| `بياوتيلس_اكسيسيونس_كويرك_ناميسباك` | `bioutils.accessions.coerce_namespace` | دالة |
| `بياوتيلس_اكسيسيونس_ينفير_ناميسباسيس` | `bioutils.accessions.infer_namespaces` | دالة |
| `بياوتيلس_اكسيسيونس_ينفير_ناميسباك` | `bioutils.accessions.infer_namespace` | دالة |
| `بياوتيلس_بار_بار_ميتا` | `bioutils.par.ParMeta` | دالة |
| `بياوتيلس_بار_جلب_بار_ريجيونس` | `bioutils.par.get_par_regions` | دالة |
| `بياوتيلس_بار_جلب_بار_طبّق` | `bioutils.par.get_par_map` | دالة |
| `بياوتيلس_بار_جلب_بار_لابيل` | `bioutils.par.get_par_label` | دالة |
| `بياوتيلس_بار_جلب_بار_مابس` | `bioutils.par.get_par_maps` | دالة |
| `بياوتيلس_بار_جلب_بار_ميتا` | `bioutils.par.get_par_meta` | دالة |
| `بياوتيلس_بار_جلب_بار_ناميس` | `bioutils.par.get_par_names` | دالة |
| `بياوتيلس_بار_ين_بار` | `bioutils.par.in_par` | دالة |
| `بياوتيلس_ديجيست_ديجيست` | `bioutils.digest.Digest` | دالة |
| `بياوتيلس_ديجيست_ديجيست_اس_أساس_64` | `bioutils.digest.Digest.as_base64` | دالة |
| `بياوتيلس_ديجيست_ديجيست_اس_أساس_64_ورل` | `bioutils.digest.Digest.as_base64url` | دالة |
| `بياوتيلس_ديجيست_ديجيست_اس_أساس_64_وس` | `bioutils.digest.Digest.as_base64us` | دالة |
| `بياوتيلس_ديجيست_ديجيست_اس_هيكس` | `bioutils.digest.Digest.as_hex` | دالة |
| `بياوتيلس_ديجيست_ديجيست_فروم_أساس_64` | `bioutils.digest.Digest.from_base64` | دالة |
| `بياوتيلس_ديجيست_ديجيست_فروم_أساس_64_ورل` | `bioutils.digest.Digest.from_base64url` | دالة |
| `بياوتيلس_ديجيست_ديجيست_فروم_أساس_64_وس` | `bioutils.digest.Digest.from_base64us` | دالة |
| `بياوتيلس_ديجيست_ديجيست_فروم_هيكس` | `bioutils.digest.Digest.from_hex` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_سيجويد` | `bioutils.digests.seq_seguid` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_سيقهاش` | `bioutils.digests.seq_seqhash` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_شا_1` | `bioutils.digests.seq_sha1` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_شا_512` | `bioutils.digests.seq_sha512` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_فمك_يد` | `bioutils.digests.seq_vmc_id` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_فمك_يدينتيفير` | `bioutils.digests.seq_vmc_identifier` | دالة |
| `بياوتيلس_ديجيستس_تسلسل_مد_5` | `bioutils.digests.seq_md5` | دالة |
| `بياوتيلس_سيتوباندس_جلب_سيتوباند_طبّق` | `bioutils.cytobands.get_cytoband_map` | دالة |
| `بياوتيلس_سيتوباندس_جلب_سيتوباند_مابس` | `bioutils.cytobands.get_cytoband_maps` | دالة |
| `بياوتيلس_سيتوباندس_جلب_سيتوباند_ناميس` | `bioutils.cytobands.get_cytoband_names` | دالة |
| `بياوتيلس_سيقفيتشير_فيتش_تسلسل` | `bioutils.seqfetcher.fetch_seq` | دالة |
| `بياوتيلس_سيكوينسيس_ا_1_إلى_ا_3` | `bioutils.sequences.aa1_to_aa3` | دالة |
| `بياوتيلس_سيكوينسيس_ا_3_إلى_ا_1` | `bioutils.sequences.aa3_to_aa1` | دالة |
| `بياوتيلس_سيكوينسيس_ا_إلى_ا_1` | `bioutils.sequences.aa_to_aa1` | دالة |
| `بياوتيلس_سيكوينسيس_ا_إلى_ا_3` | `bioutils.sequences.aa_to_aa3` | دالة |
| `بياوتيلس_سيكوينسيس_اعكس_كومبليمينت` | `bioutils.sequences.reverse_complement` | دالة |
| `بياوتيلس_سيكوينسيس_ترانسلات_كدس` | `bioutils.sequences.translate_cds` | دالة |
| `بياوتيلس_سيكوينسيس_ترجمة_تابل` | `bioutils.sequences.TranslationTable` | دالة |
| `بياوتيلس_سيكوينسيس_ريبلاك_ت_إلى_و` | `bioutils.sequences.replace_t_to_u` | دالة |
| `بياوتيلس_سيكوينسيس_ريبلاك_و_إلى_ت` | `bioutils.sequences.replace_u_to_t` | دالة |
| `بياوتيلس_سيكوينسيس_كومبليمينت` | `bioutils.sequences.complement` | دالة |
| `بياوتيلس_سيكوينسيس_لوكس_ليك_ا_3_ب` | `bioutils.sequences.looks_like_aa3_p` | دالة |
| `بياوتيلس_سيكوينسيس_نص_ينوم` | `bioutils.sequences.StrEnum` | دالة |
| `بياوتيلس_سيكوينسيس_نورماليز_تسلسل` | `bioutils.sequences.normalize_sequence` | دالة |
| `بياوتيلس_سيكوينسيس_يليد_تسلسل` | `bioutils.sequences.elide_sequence` | دالة |
| `بياوتيلس_فمك_ديجيست_فمك_ديجيست` | `bioutils.vmc_digest.vmc_digest` | دالة |
| `بياوتيلس_كورديناتيس_ستراند_بم_إلى_صحيح` | `bioutils.coordinates.strand_pm_to_int` | دالة |
| `بياوتيلس_كورديناتيس_ستراند_صحيح_إلى_بم` | `bioutils.coordinates.strand_int_to_pm` | دالة |
| `بياوتيلس_نورماليز_تريم_يسار` | `bioutils.normalize.trim_left` | دالة |
| `بياوتيلس_نورماليز_تريم_يمين` | `bioutils.normalize.trim_right` | دالة |
| `بياوتيلس_نورماليز_رول_يسار` | `bioutils.normalize.roll_left` | دالة |
| `بياوتيلس_نورماليز_رول_يمين` | `bioutils.normalize.roll_right` | دالة |
| `بياوتيلس_نورماليز_نورماليز` | `bioutils.normalize.normalize` | دالة |
| `بياوتيلس_نورماليز_نورماليزاتيون_نمط` | `bioutils.normalize.NormalizationMode` | دالة |
| `بياوتيلس_يكسيبتيونس_بياوتيلس_خطأ` | `bioutils.exceptions.BioutilsError` | دالة |
| `بياوتيلس_فمك_ديجيست_ENC` | `bioutils.vmc_digest.ENC` | ثابت |
| `بياوتيلس_فمك_ديجيست_افتراضي_ديجيست_SIZE` | `bioutils.vmc_digest.DEFAULT_DIGEST_SIZE` | ثابت |
| `بياوتيلس_كورديناتيس_MINUS_ستراند` | `bioutils.coordinates.MINUS_STRAND` | ثابت |
| `بياوتيلس_كورديناتيس_PLUS_ستراند` | `bioutils.coordinates.PLUS_STRAND` | ثابت |
