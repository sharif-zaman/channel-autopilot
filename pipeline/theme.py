"""Colours, fonts and text helpers shared by the video and thumbnail renderers."""
import re
import textwrap

from PIL import ImageFont

BG = (17, 22, 28)
PANEL = (25, 33, 43)
TEXT = (232, 237, 242)
MUTED = (139, 152, 165)
ACCENT = (63, 193, 201)
WARM = (242, 184, 75)
GREEN = (158, 206, 106)
HILITE = (28, 58, 66)
RED = (232, 104, 104)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/dejavu/"]


def font(name, size):
    for d in FONT_DIRS:
        try:
            return ImageFont.truetype(d + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def sans(size, bold=False):
    return font("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


def mono(size, bold=False):
    return font("DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf", size)


def wrap(draw, text, fnt, max_width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


JAVA_KEYWORDS = {
    "import", "public", "class", "static", "double", "int", "void", "for", "if", "return",
    "new", "String", "final", "private", "else", "while", "this", "long", "boolean", "record", "var",
    "switch", "case", "yield", "float", "byte", "char", "throw", "try", "catch", "null", "true", "false",
    "break", "continue", "extends", "implements", "interface", "throws",
}
TOKEN = re.compile(r'(//.*)|("[^"]*")|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)|(.)')


def tokens(line):
    """Yield (text, colour) pieces for one line of Java."""
    for m in TOKEN.finditer(line):
        comment, string, number, word, other = m.groups()
        if comment:
            yield comment, MUTED
        elif string:
            yield string, GREEN
        elif number:
            yield number, WARM
        elif word:
            yield word, ACCENT if word in JAVA_KEYWORDS else TEXT
        else:
            yield other, TEXT


def dedent(lines):
    return textwrap.dedent("\n".join(lines)).split("\n")


def mix(a, b, f):
    """Blend colour a toward colour b by fraction f."""
    return tuple(int(x + (y - x) * f) for x, y in zip(a, b))
