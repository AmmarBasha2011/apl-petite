"""مولّد تلقائياً — مكتبة petite لـ APL.

مكتبة petite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية petite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PETITE_FUNCS = {
    "مكتبة_ابلي_ميجراتيونس": "petite.apply_migrations",
    "مكتبة_جديد_ميجراتيون": "petite.new_migration",
    "مكتبة_سيتوب": "petite.setup",
    "مكتبة_وتيلس_داتاباس_داتاباس": "petite.utils.database.Database",
    "مكتبة_وتيلس_داتاباس_داتاباس_إنشاء_ميجراتيون_تابل": "petite.utils.database.Database.create_migration_table",
    "مكتبة_وتيلس_داتاباس_داتاباس_ابلي_ميجراتيونس": "petite.utils.database.Database.apply_migrations",
    "مكتبة_وتيلس_داتاباس_داتاباس_جلب_آخر_ابليد_ميجراتيون": "petite.utils.database.Database.get_last_applied_migration",
    "مكتبة_وتيلس_كونفيرماتيونس_كونفيرم_نو_ترانساكتيون": "petite.utils.confirmations.confirm_no_transaction",
    "مكتبة_وتيلس_ملف_سيستيم_ملف_سيستيم": "petite.utils.file_system.FileSystem",
    "مكتبة_وتيلس_ملف_سيستيم_ملف_سيستيم_إنشاء_ميجراتيون_ديريكتوري": "petite.utils.file_system.FileSystem.create_migration_directory",
    "مكتبة_وتيلس_ملف_سيستيم_ملف_سيستيم_إنشاء_ميجراتيون_ملف": "petite.utils.file_system.FileSystem.create_migration_file",
    "مكتبة_وتيلس_ملف_سيستيم_ملف_سيستيم_جلب_ميجراتيون": "petite.utils.file_system.FileSystem.get_migration",
    "مكتبة_وتيلس_ملف_سيستيم_ملف_سيستيم_جلب_ميجراتيون_فيليس": "petite.utils.file_system.FileSystem.get_migration_files",
}

PETITE_CONSTS = {
    "مكتبة_NO_ترانساكتيون_ميساج": "petite.NO_TRANSACTION_MESSAGE",
    "مكتبة_بوستجريس_URI_HELP": "petite.POSTGRES_URI_HELP",
    "مكتبة_وتيلس_كونفيرماتيونس_NO_ترانساكتيون_ميساج": "petite.utils.confirmations.NO_TRANSACTION_MESSAGE",
}

IMPORT_MODULES = ['petite', 'petite.utils.confirmations', 'petite.utils.database', 'petite.utils.file_system']
IMPORT_CHECK = r"(?<![\w.])(?:petite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PETITE_HELP = [
    "# petite - مكتبة petite للغة APL",
]

_PETITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _petite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PETITE_CONSTS:
        return PETITE_CONSTS[word]
    if word in PETITE_FUNCS:
        return PETITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PETITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PETITE_TOKEN.sub(_petite_replace, text)
