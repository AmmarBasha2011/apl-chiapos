"""مولّد تلقائياً — مكتبة chiapos لـ APL.

مكتبة chiapos للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chiapos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHIAPOS_FUNCS = {
    "تشيابوس_ديسك_بروفير": "chiapos.DiskProver",
    "تشيابوس_ديسك_بروفير_جلب_حجم": "chiapos.DiskProver.get_size",
    "تشيابوس_ديسك_بروفير_جلب_فول_بروف": "chiapos.DiskProver.get_full_proof",
    "تشيابوس_ديسك_بروفير_جلب_فيلينام": "chiapos.DiskProver.get_filename",
    "تشيابوس_ديسك_بروفير_جلب_كواليتيس_فور_تشالينج": "chiapos.DiskProver.get_qualities_for_challenge",
    "تشيابوس_ديسك_بروفير_جلب_كومبريسيون_ليفيل": "chiapos.DiskProver.get_compression_level",
    "تشيابوس_ديسك_بروفير_جلب_ميمو": "chiapos.DiskProver.get_memo",
    "تشيابوس_ديسك_بروفير_جلب_يد": "chiapos.DiskProver.get_id",
    "تشيابوس_ديسك_بروفير_فروم_بايتات": "chiapos.DiskProver.from_bytes",
    "تشيابوس_ديسك_بلوتير": "chiapos.DiskPlotter",
    "تشيابوس_ديسك_بلوتير_إنشاء_بلوت_ديسك": "chiapos.DiskPlotter.create_plot_disk",
    "تشيابوس_فيريفير": "chiapos.Verifier",
    "تشيابوس_فيريفير_فاليدات_بروف": "chiapos.Verifier.validate_proof",
    "تشيابوس_كونتيكست_كويوي": "chiapos.ContextQueue",
    "تشيابوس_كونتيكست_كويوي_ينيت": "chiapos.ContextQueue.init",
}

CHIAPOS_CONSTS = {
}

IMPORT_MODULES = ['chiapos']
IMPORT_CHECK = r"(?<![\w.])(?:chiapos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHIAPOS_HELP = [
    "# chiapos - مكتبة chiapos للغة APL",
]

_CHIAPOS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chiapos_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHIAPOS_CONSTS:
        return CHIAPOS_CONSTS[word]
    if word in CHIAPOS_FUNCS:
        return CHIAPOS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHIAPOS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHIAPOS_TOKEN.sub(_chiapos_replace, text)
