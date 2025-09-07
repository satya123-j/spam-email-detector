
import re
import unicodedata

ZERO_WIDTH_RE = re.compile(r"[\u200B-\u200F\uFEFF]")
HTML_TAG_RE = re.compile(r"<[^>]+>")

LEET_MAP = {
    "0": "o",
    "1": "l",
    "3": "e",
    "4": "a",
    "5": "s",
    "7": "t",
    "@": "a",
    "$": "s"
}

def _replace_leet(s: str) -> str:
    return ''.join(LEET_MAP.get(ch, ch) for ch in s)

def normalize_text(s: str) -> str:
    if not isinstance(s, str):
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = ZERO_WIDTH_RE.sub("", s)
    s = HTML_TAG_RE.sub(" ", s)
    s = s.lower()
    s = _replace_leet(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s
