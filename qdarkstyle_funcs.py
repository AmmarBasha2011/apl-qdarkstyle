"""مولّد تلقائياً — مكتبة qdarkstyle لـ APL.

سمة داكنة لواجهات Qt.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qdarkstyle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QDARKSTYLE_FUNCS = {
    "كيو_دارك_ستايل_باليت_باليت": "qdarkstyle.palette.Palette",
    "كيو_دارك_ستايل_باليت_باليت_إلى_قاموس": "qdarkstyle.palette.Palette.to_dict",
    "كيو_دارك_ستايل_باليت_باليت_كولور_باليت": "qdarkstyle.palette.Palette.color_palette",
    "كيو_دارك_ستايل_حمّل_ستيليشيت": "qdarkstyle.load_stylesheet",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيسيد": "qdarkstyle.load_stylesheet_pyside",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيسيد_2": "qdarkstyle.load_stylesheet_pyside2",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيسيد_6": "qdarkstyle.load_stylesheet_pyside6",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيقت": "qdarkstyle.load_stylesheet_pyqt",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيقت_5": "qdarkstyle.load_stylesheet_pyqt5",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_بيقت_6": "qdarkstyle.load_stylesheet_pyqt6",
    "كيو_دارك_ستايل_حمّل_ستيليشيت_فروم_ينفيرونمينت": "qdarkstyle.load_stylesheet_from_environment",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت": "qdarkstyle.dark.palette.DarkPalette",
    "كيو_دارك_ستايل_دارك_داركستيل_رك_ق_كلينوب_ريساورسيس": "qdarkstyle.dark.darkstyle_rc.qCleanupResources",
    "كيو_دارك_ستايل_دارك_داركستيل_رك_ق_ينيت_ريساورسيس": "qdarkstyle.dark.darkstyle_rc.qInitResources",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي": "qdarkstyle.colorsystem.Blue",
    "كيو_دارك_ستايل_كولورسيستيم_جري": "qdarkstyle.colorsystem.Gray",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت": "qdarkstyle.light.palette.LightPalette",
    "كيو_دارك_ستايل_ليغت_ليغتستيل_رك_ق_كلينوب_ريساورسيس": "qdarkstyle.light.lightstyle_rc.qCleanupResources",
    "كيو_دارك_ستايل_ليغت_ليغتستيل_رك_ق_ينيت_ريساورسيس": "qdarkstyle.light.lightstyle_rc.qInitResources",
}

QDARKSTYLE_CONSTS = {
    "كيو_دارك_ستايل_MAIN_SCSS_FILE": "qdarkstyle.MAIN_SCSS_FILE",
    "كيو_دارك_ستايل_QRC_FILE_سوفيكس": "qdarkstyle.QRC_FILE_SUFFIX",
    "كيو_دارك_ستايل_QSS_FILE_سوفيكس": "qdarkstyle.QSS_FILE_SUFFIX",
    "كيو_دارك_ستايل_QSS_PATH": "qdarkstyle.QSS_PATH",
    "كيو_دارك_ستايل_REPO_PATH": "qdarkstyle.REPO_PATH",
    "كيو_دارك_ستايل_STYLE_بريفيكس": "qdarkstyle.STYLE_PREFIX",
    "كيو_دارك_ستايل_SVG_PATH": "qdarkstyle.SVG_PATH",
    "كيو_دارك_ستايل_باكاج_PATH": "qdarkstyle.PACKAGE_PATH",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_TEXT_1": "qdarkstyle.palette.Palette.COLOR_TEXT_1",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_TEXT_2": "qdarkstyle.palette.Palette.COLOR_TEXT_2",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_TEXT_3": "qdarkstyle.palette.Palette.COLOR_TEXT_3",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_TEXT_4": "qdarkstyle.palette.Palette.COLOR_TEXT_4",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_اكسينت_1": "qdarkstyle.palette.Palette.COLOR_ACCENT_1",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_اكسينت_2": "qdarkstyle.palette.Palette.COLOR_ACCENT_2",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_اكسينت_3": "qdarkstyle.palette.Palette.COLOR_ACCENT_3",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_اكسينت_4": "qdarkstyle.palette.Palette.COLOR_ACCENT_4",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_اكسينت_5": "qdarkstyle.palette.Palette.COLOR_ACCENT_5",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_1": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_1",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_2": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_2",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_3": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_3",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_4": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_4",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_5": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_5",
    "كيو_دارك_ستايل_باليت_باليت_COLOR_باكجراوند_6": "qdarkstyle.palette.Palette.COLOR_BACKGROUND_6",
    "كيو_دارك_ستايل_باليت_باليت_PATH_ريساورسيس": "qdarkstyle.palette.Palette.PATH_RESOURCES",
    "كيو_دارك_ستايل_باليت_باليت_SIZE_بوردير_راديوس": "qdarkstyle.palette.Palette.SIZE_BORDER_RADIUS",
    "كيو_دارك_ستايل_باليت_باليت_W_ستاتوس_BAR_باكجراوند_COLOR": "qdarkstyle.palette.Palette.W_STATUS_BAR_BACKGROUND_COLOR",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_1": "qdarkstyle.palette.Palette.BORDER_1",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_2": "qdarkstyle.palette.Palette.BORDER_2",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_3": "qdarkstyle.palette.Palette.BORDER_3",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_سيليكتيون_1": "qdarkstyle.palette.Palette.BORDER_SELECTION_1",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_سيليكتيون_2": "qdarkstyle.palette.Palette.BORDER_SELECTION_2",
    "كيو_دارك_ستايل_باليت_باليت_بوردير_سيليكتيون_3": "qdarkstyle.palette.Palette.BORDER_SELECTION_3",
    "كيو_دارك_ستايل_باليت_باليت_وباسيتي_تولتيب": "qdarkstyle.palette.Palette.OPACITY_TOOLTIP",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_TEXT_1": "qdarkstyle.dark.palette.DarkPalette.COLOR_TEXT_1",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_TEXT_2": "qdarkstyle.dark.palette.DarkPalette.COLOR_TEXT_2",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_TEXT_3": "qdarkstyle.dark.palette.DarkPalette.COLOR_TEXT_3",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_TEXT_4": "qdarkstyle.dark.palette.DarkPalette.COLOR_TEXT_4",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_اكسينت_1": "qdarkstyle.dark.palette.DarkPalette.COLOR_ACCENT_1",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_اكسينت_2": "qdarkstyle.dark.palette.DarkPalette.COLOR_ACCENT_2",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_اكسينت_3": "qdarkstyle.dark.palette.DarkPalette.COLOR_ACCENT_3",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_اكسينت_4": "qdarkstyle.dark.palette.DarkPalette.COLOR_ACCENT_4",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_اكسينت_5": "qdarkstyle.dark.palette.DarkPalette.COLOR_ACCENT_5",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_1": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_1",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_2": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_2",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_3": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_3",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_4": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_4",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_5": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_5",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_باكجراوند_6": "qdarkstyle.dark.palette.DarkPalette.COLOR_BACKGROUND_6",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_COLOR_ديسابليد": "qdarkstyle.dark.palette.DarkPalette.COLOR_DISABLED",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_ID": "qdarkstyle.dark.palette.DarkPalette.ID",
    "كيو_دارك_ستايل_دارك_باليت_دارك_باليت_وباسيتي_تولتيب": "qdarkstyle.dark.palette.DarkPalette.OPACITY_TOOLTIP",
    "كيو_دارك_ستايل_ديبريكاتيون_MSG": "qdarkstyle.DEPRECATION_MSG",
    "كيو_دارك_ستايل_ديبريكاتيون_MSG_ونسوبورتيد": "qdarkstyle.DEPRECATION_MSG_UNSUPPORTED",
    "كيو_دارك_ستايل_ريساورك_بريفيكس": "qdarkstyle.RESOURCE_PREFIX",
    "كيو_دارك_ستايل_ستيليس_SCSS_FILE": "qdarkstyle.STYLES_SCSS_FILE",
    "كيو_دارك_ستايل_فاريابليس_SCSS_FILE": "qdarkstyle.VARIABLES_SCSS_FILE",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B0": "qdarkstyle.colorsystem.Blue.B0",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B10": "qdarkstyle.colorsystem.Blue.B10",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B100": "qdarkstyle.colorsystem.Blue.B100",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B110": "qdarkstyle.colorsystem.Blue.B110",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B120": "qdarkstyle.colorsystem.Blue.B120",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B130": "qdarkstyle.colorsystem.Blue.B130",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B140": "qdarkstyle.colorsystem.Blue.B140",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B150": "qdarkstyle.colorsystem.Blue.B150",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B20": "qdarkstyle.colorsystem.Blue.B20",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B30": "qdarkstyle.colorsystem.Blue.B30",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B40": "qdarkstyle.colorsystem.Blue.B40",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B50": "qdarkstyle.colorsystem.Blue.B50",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B60": "qdarkstyle.colorsystem.Blue.B60",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B70": "qdarkstyle.colorsystem.Blue.B70",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B80": "qdarkstyle.colorsystem.Blue.B80",
    "كيو_دارك_ستايل_كولورسيستيم_بلوي_B90": "qdarkstyle.colorsystem.Blue.B90",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B0": "qdarkstyle.colorsystem.Gray.B0",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B10": "qdarkstyle.colorsystem.Gray.B10",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B100": "qdarkstyle.colorsystem.Gray.B100",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B110": "qdarkstyle.colorsystem.Gray.B110",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B120": "qdarkstyle.colorsystem.Gray.B120",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B130": "qdarkstyle.colorsystem.Gray.B130",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B140": "qdarkstyle.colorsystem.Gray.B140",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B150": "qdarkstyle.colorsystem.Gray.B150",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B20": "qdarkstyle.colorsystem.Gray.B20",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B30": "qdarkstyle.colorsystem.Gray.B30",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B40": "qdarkstyle.colorsystem.Gray.B40",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B50": "qdarkstyle.colorsystem.Gray.B50",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B60": "qdarkstyle.colorsystem.Gray.B60",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B70": "qdarkstyle.colorsystem.Gray.B70",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B80": "qdarkstyle.colorsystem.Gray.B80",
    "كيو_دارك_ستايل_كولورسيستيم_جري_B90": "qdarkstyle.colorsystem.Gray.B90",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_TEXT_1": "qdarkstyle.light.palette.LightPalette.COLOR_TEXT_1",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_TEXT_2": "qdarkstyle.light.palette.LightPalette.COLOR_TEXT_2",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_TEXT_3": "qdarkstyle.light.palette.LightPalette.COLOR_TEXT_3",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_TEXT_4": "qdarkstyle.light.palette.LightPalette.COLOR_TEXT_4",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_اكسينت_1": "qdarkstyle.light.palette.LightPalette.COLOR_ACCENT_1",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_اكسينت_2": "qdarkstyle.light.palette.LightPalette.COLOR_ACCENT_2",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_اكسينت_3": "qdarkstyle.light.palette.LightPalette.COLOR_ACCENT_3",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_اكسينت_4": "qdarkstyle.light.palette.LightPalette.COLOR_ACCENT_4",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_اكسينت_5": "qdarkstyle.light.palette.LightPalette.COLOR_ACCENT_5",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_1": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_1",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_2": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_2",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_3": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_3",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_4": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_4",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_5": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_5",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_باكجراوند_6": "qdarkstyle.light.palette.LightPalette.COLOR_BACKGROUND_6",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_COLOR_ديسابليد": "qdarkstyle.light.palette.LightPalette.COLOR_DISABLED",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_ID": "qdarkstyle.light.palette.LightPalette.ID",
    "كيو_دارك_ستايل_ليغت_باليت_ليغت_باليت_وباسيتي_تولتيب": "qdarkstyle.light.palette.LightPalette.OPACITY_TOOLTIP",
    "كيو_دارك_ستايل_يكسامبل_PATH": "qdarkstyle.EXAMPLE_PATH",
    "كيو_دارك_ستايل_يماجيس_PATH": "qdarkstyle.IMAGES_PATH",
}

IMPORT_MODULES = ['qdarkstyle', 'qdarkstyle.colorsystem', 'qdarkstyle.dark.darkstyle_rc', 'qdarkstyle.dark.palette', 'qdarkstyle.light.lightstyle_rc', 'qdarkstyle.light.palette', 'qdarkstyle.palette']
IMPORT_CHECK = r"(?<![\w.])(?:qdarkstyle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QDARKSTYLE_HELP = [
    "# qdarkstyle - سمة داكنة لواجهات Qt",
]

_QDARKSTYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qdarkstyle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QDARKSTYLE_CONSTS:
        return QDARKSTYLE_CONSTS[word]
    if word in QDARKSTYLE_FUNCS:
        return QDARKSTYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QDARKSTYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QDARKSTYLE_TOKEN.sub(_qdarkstyle_replace, text)
