"""مولّد تلقائياً — مكتبة bioutils لـ APL.

مكتبة bioutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bioutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIOUTILS_FUNCS = {
    "بياوتيلس_اسيمبليس_جلب_اسيمبلي": "bioutils.assemblies.get_assembly",
    "بياوتيلس_اسيمبليس_جلب_اسيمبلي_ناميس": "bioutils.assemblies.get_assembly_names",
    "بياوتيلس_اسيمبليس_جلب_اسيمبليس": "bioutils.assemblies.get_assemblies",
    "بياوتيلس_اسيمبليس_ماك_اسم_اك_طبّق": "bioutils.assemblies.make_name_ac_map",
    "بياوتيلس_اسيمبليس_ماك_اك_اسم_طبّق": "bioutils.assemblies.make_ac_name_map",
    "بياوتيلس_اكسيسيونس_بريبيند_تشر": "bioutils.accessions.prepend_chr",
    "بياوتيلس_اكسيسيونس_تشر_22_XY": "bioutils.accessions.chr22XY",
    "بياوتيلس_اكسيسيونس_ستريب_تشر": "bioutils.accessions.strip_chr",
    "بياوتيلس_اكسيسيونس_كويرك_ناميسباك": "bioutils.accessions.coerce_namespace",
    "بياوتيلس_اكسيسيونس_ينفير_ناميسباسيس": "bioutils.accessions.infer_namespaces",
    "بياوتيلس_اكسيسيونس_ينفير_ناميسباك": "bioutils.accessions.infer_namespace",
    "بياوتيلس_بار_بار_ميتا": "bioutils.par.ParMeta",
    "بياوتيلس_بار_جلب_بار_ريجيونس": "bioutils.par.get_par_regions",
    "بياوتيلس_بار_جلب_بار_طبّق": "bioutils.par.get_par_map",
    "بياوتيلس_بار_جلب_بار_لابيل": "bioutils.par.get_par_label",
    "بياوتيلس_بار_جلب_بار_مابس": "bioutils.par.get_par_maps",
    "بياوتيلس_بار_جلب_بار_ميتا": "bioutils.par.get_par_meta",
    "بياوتيلس_بار_جلب_بار_ناميس": "bioutils.par.get_par_names",
    "بياوتيلس_بار_ين_بار": "bioutils.par.in_par",
    "بياوتيلس_ديجيست_ديجيست": "bioutils.digest.Digest",
    "بياوتيلس_ديجيست_ديجيست_اس_أساس_64": "bioutils.digest.Digest.as_base64",
    "بياوتيلس_ديجيست_ديجيست_اس_أساس_64_ورل": "bioutils.digest.Digest.as_base64url",
    "بياوتيلس_ديجيست_ديجيست_اس_أساس_64_وس": "bioutils.digest.Digest.as_base64us",
    "بياوتيلس_ديجيست_ديجيست_اس_هيكس": "bioutils.digest.Digest.as_hex",
    "بياوتيلس_ديجيست_ديجيست_فروم_أساس_64": "bioutils.digest.Digest.from_base64",
    "بياوتيلس_ديجيست_ديجيست_فروم_أساس_64_ورل": "bioutils.digest.Digest.from_base64url",
    "بياوتيلس_ديجيست_ديجيست_فروم_أساس_64_وس": "bioutils.digest.Digest.from_base64us",
    "بياوتيلس_ديجيست_ديجيست_فروم_هيكس": "bioutils.digest.Digest.from_hex",
    "بياوتيلس_ديجيستس_تسلسل_سيجويد": "bioutils.digests.seq_seguid",
    "بياوتيلس_ديجيستس_تسلسل_سيقهاش": "bioutils.digests.seq_seqhash",
    "بياوتيلس_ديجيستس_تسلسل_شا_1": "bioutils.digests.seq_sha1",
    "بياوتيلس_ديجيستس_تسلسل_شا_512": "bioutils.digests.seq_sha512",
    "بياوتيلس_ديجيستس_تسلسل_فمك_يد": "bioutils.digests.seq_vmc_id",
    "بياوتيلس_ديجيستس_تسلسل_فمك_يدينتيفير": "bioutils.digests.seq_vmc_identifier",
    "بياوتيلس_ديجيستس_تسلسل_مد_5": "bioutils.digests.seq_md5",
    "بياوتيلس_سيتوباندس_جلب_سيتوباند_طبّق": "bioutils.cytobands.get_cytoband_map",
    "بياوتيلس_سيتوباندس_جلب_سيتوباند_مابس": "bioutils.cytobands.get_cytoband_maps",
    "بياوتيلس_سيتوباندس_جلب_سيتوباند_ناميس": "bioutils.cytobands.get_cytoband_names",
    "بياوتيلس_سيقفيتشير_فيتش_تسلسل": "bioutils.seqfetcher.fetch_seq",
    "بياوتيلس_سيكوينسيس_ا_1_إلى_ا_3": "bioutils.sequences.aa1_to_aa3",
    "بياوتيلس_سيكوينسيس_ا_3_إلى_ا_1": "bioutils.sequences.aa3_to_aa1",
    "بياوتيلس_سيكوينسيس_ا_إلى_ا_1": "bioutils.sequences.aa_to_aa1",
    "بياوتيلس_سيكوينسيس_ا_إلى_ا_3": "bioutils.sequences.aa_to_aa3",
    "بياوتيلس_سيكوينسيس_اعكس_كومبليمينت": "bioutils.sequences.reverse_complement",
    "بياوتيلس_سيكوينسيس_ترانسلات_كدس": "bioutils.sequences.translate_cds",
    "بياوتيلس_سيكوينسيس_ترجمة_تابل": "bioutils.sequences.TranslationTable",
    "بياوتيلس_سيكوينسيس_ريبلاك_ت_إلى_و": "bioutils.sequences.replace_t_to_u",
    "بياوتيلس_سيكوينسيس_ريبلاك_و_إلى_ت": "bioutils.sequences.replace_u_to_t",
    "بياوتيلس_سيكوينسيس_كومبليمينت": "bioutils.sequences.complement",
    "بياوتيلس_سيكوينسيس_لوكس_ليك_ا_3_ب": "bioutils.sequences.looks_like_aa3_p",
    "بياوتيلس_سيكوينسيس_نص_ينوم": "bioutils.sequences.StrEnum",
    "بياوتيلس_سيكوينسيس_نورماليز_تسلسل": "bioutils.sequences.normalize_sequence",
    "بياوتيلس_سيكوينسيس_يليد_تسلسل": "bioutils.sequences.elide_sequence",
    "بياوتيلس_فمك_ديجيست_فمك_ديجيست": "bioutils.vmc_digest.vmc_digest",
    "بياوتيلس_كورديناتيس_ستراند_بم_إلى_صحيح": "bioutils.coordinates.strand_pm_to_int",
    "بياوتيلس_كورديناتيس_ستراند_صحيح_إلى_بم": "bioutils.coordinates.strand_int_to_pm",
    "بياوتيلس_نورماليز_تريم_يسار": "bioutils.normalize.trim_left",
    "بياوتيلس_نورماليز_تريم_يمين": "bioutils.normalize.trim_right",
    "بياوتيلس_نورماليز_رول_يسار": "bioutils.normalize.roll_left",
    "بياوتيلس_نورماليز_رول_يمين": "bioutils.normalize.roll_right",
    "بياوتيلس_نورماليز_نورماليز": "bioutils.normalize.normalize",
    "بياوتيلس_نورماليز_نورماليزاتيون_نمط": "bioutils.normalize.NormalizationMode",
    "بياوتيلس_يكسيبتيونس_بياوتيلس_خطأ": "bioutils.exceptions.BioutilsError",
}

BIOUTILS_CONSTS = {
    "بياوتيلس_فمك_ديجيست_ENC": "bioutils.vmc_digest.ENC",
    "بياوتيلس_فمك_ديجيست_افتراضي_ديجيست_SIZE": "bioutils.vmc_digest.DEFAULT_DIGEST_SIZE",
    "بياوتيلس_كورديناتيس_MINUS_ستراند": "bioutils.coordinates.MINUS_STRAND",
    "بياوتيلس_كورديناتيس_PLUS_ستراند": "bioutils.coordinates.PLUS_STRAND",
}

IMPORT_MODULES = ['bioutils', 'bioutils.accessions', 'bioutils.assemblies', 'bioutils.coordinates', 'bioutils.cytobands', 'bioutils.digest', 'bioutils.digests', 'bioutils.exceptions', 'bioutils.normalize', 'bioutils.par', 'bioutils.seqfetcher', 'bioutils.sequences', 'bioutils.vmc_digest']
IMPORT_CHECK = r"(?<![\w.])(?:bioutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIOUTILS_HELP = [
    "# bioutils - مكتبة bioutils للغة APL",
]

_BIOUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bioutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIOUTILS_CONSTS:
        return BIOUTILS_CONSTS[word]
    if word in BIOUTILS_FUNCS:
        return BIOUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIOUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIOUTILS_TOKEN.sub(_bioutils_replace, text)
