"""مولّد تلقائياً — مكتبة pathlib_abc لـ APL.

مكتبة pathlib_abc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathlib_abc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHLIB_ABC_FUNCS = {
    "باثليب_ابك_جوينابل_مسار": "pathlib_abc.JoinablePath",
    "باثليب_ابك_جوينابل_مسار_جوينباث": "pathlib_abc.JoinablePath.joinpath",
    "باثليب_ابك_جوينابل_مسار_ريلاتيف_إلى": "pathlib_abc.JoinablePath.relative_to",
    "باثليب_ابك_جوينابل_مسار_فول_طابق": "pathlib_abc.JoinablePath.full_match",
    "باثليب_ابك_جوينابل_مسار_هل_ريلاتيف_إلى": "pathlib_abc.JoinablePath.is_relative_to",
    "باثليب_ابك_جوينابل_مسار_ويث_اسم": "pathlib_abc.JoinablePath.with_name",
    "باثليب_ابك_جوينابل_مسار_ويث_ستيم": "pathlib_abc.JoinablePath.with_stem",
    "باثليب_ابك_جوينابل_مسار_ويث_سوفيكس": "pathlib_abc.JoinablePath.with_suffix",
    "باثليب_ابك_جوينابل_مسار_ويث_سيجمينتس": "pathlib_abc.JoinablePath.with_segments",
    "باثليب_ابك_ريدابل_مسار": "pathlib_abc.ReadablePath",
    "باثليب_ابك_ريدابل_مسار_اقرأ_بايتات": "pathlib_abc.ReadablePath.read_bytes",
    "باثليب_ابك_ريدابل_مسار_اقرأ_نص": "pathlib_abc.ReadablePath.read_text",
    "باثليب_ابك_ريدابل_مسار_انسخ": "pathlib_abc.ReadablePath.copy",
    "باثليب_ابك_ريدابل_مسار_انسخ_ينتو": "pathlib_abc.ReadablePath.copy_into",
    "باثليب_ابك_ريدابل_مسار_جلوب": "pathlib_abc.ReadablePath.glob",
    "باثليب_ابك_ريدابل_مسار_ريدلينك": "pathlib_abc.ReadablePath.readlink",
    "باثليب_ابك_ريدابل_مسار_والك": "pathlib_abc.ReadablePath.walk",
    "باثليب_ابك_ريدابل_مسار_يتيردير": "pathlib_abc.ReadablePath.iterdir",
    "باثليب_ابك_مسار_بارسير": "pathlib_abc.PathParser",
    "باثليب_ابك_مسار_بارسير_سبليتيكست": "pathlib_abc.PathParser.splitext",
    "باثليب_ابك_مسار_بارسير_قسّم": "pathlib_abc.PathParser.split",
    "باثليب_ابك_مسار_بارسير_نورمكاس": "pathlib_abc.PathParser.normcase",
    "باثليب_ابك_مسار_معلومات": "pathlib_abc.PathInfo",
    "باثليب_ابك_مسار_معلومات_هل_دير": "pathlib_abc.PathInfo.is_dir",
    "باثليب_ابك_مسار_معلومات_هل_سيملينك": "pathlib_abc.PathInfo.is_symlink",
    "باثليب_ابك_مسار_معلومات_هل_ملف": "pathlib_abc.PathInfo.is_file",
    "باثليب_ابك_مسار_معلومات_يكسيستس": "pathlib_abc.PathInfo.exists",
    "باثليب_ابك_وريتابل_مسار": "pathlib_abc.WritablePath",
    "باثليب_ابك_وريتابل_مسار_اكتب_بايتات": "pathlib_abc.WritablePath.write_bytes",
    "باثليب_ابك_وريتابل_مسار_اكتب_نص": "pathlib_abc.WritablePath.write_text",
    "باثليب_ابك_وريتابل_مسار_سيملينك_إلى": "pathlib_abc.WritablePath.symlink_to",
    "باثليب_ابك_وريتابل_مسار_مكدير": "pathlib_abc.WritablePath.mkdir",
}

PATHLIB_ABC_CONSTS = {
}

IMPORT_MODULES = ['pathlib_abc']
IMPORT_CHECK = r"(?<![\w.])(?:pathlib_abc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHLIB_ABC_HELP = [
    "# pathlib_abc - مكتبة pathlib_abc للغة APL",
]

_PATHLIB_ABC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathlib_abc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHLIB_ABC_CONSTS:
        return PATHLIB_ABC_CONSTS[word]
    if word in PATHLIB_ABC_FUNCS:
        return PATHLIB_ABC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHLIB_ABC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHLIB_ABC_TOKEN.sub(_pathlib_abc_replace, text)
