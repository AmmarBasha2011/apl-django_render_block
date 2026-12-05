"""مولّد تلقائياً — مكتبة django_render_block لـ APL.

مكتبة render_block للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية render_block، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_RENDER_BLOCK_FUNCS = {
    "ريندير_بلوك_أساس_ريندير_بلوك": "render_block.base.render_block",
    "ريندير_بلوك_أساس_ريندير_بلوك_إلى_نص": "render_block.base.render_block_to_string",
    "ريندير_بلوك_جينجا_2_جينجا_2_ريندير_بلوك": "render_block.jinja2.jinja2_render_block",
    "ريندير_بلوك_دجانجو_دجانجو_ريندير_بلوك": "render_block.django.django_render_block",
    "ريندير_بلوك_يكسيبتيونس_بلوك_نوت_فاوند": "render_block.exceptions.BlockNotFound",
    "ريندير_بلوك_يكسيبتيونس_ونسوبورتيد_ينجين": "render_block.exceptions.UnsupportedEngine",
}

DJANGO_RENDER_BLOCK_CONSTS = {
    "ريندير_بلوك_دجانجو_BLOCK_كونتيكست_KEY": "render_block.django.BLOCK_CONTEXT_KEY",
}

IMPORT_MODULES = ['render_block', 'render_block.base', 'render_block.django', 'render_block.exceptions', 'render_block.jinja2']
IMPORT_CHECK = r"(?<![\w.])(?:render_block)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_RENDER_BLOCK_HELP = [
    "# django_render_block - مكتبة render_block للغة APL",
]

_DJANGO_RENDER_BLOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_render_block_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_RENDER_BLOCK_CONSTS:
        return DJANGO_RENDER_BLOCK_CONSTS[word]
    if word in DJANGO_RENDER_BLOCK_FUNCS:
        return DJANGO_RENDER_BLOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_RENDER_BLOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_RENDER_BLOCK_TOKEN.sub(_django_render_block_replace, text)
