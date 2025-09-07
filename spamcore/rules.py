
import re

# Starter rule set: extend this list!
RAW_PATTERNS = [
    r"free\s+money",
    r"win\s*\$\s*\d{2,7}",
    r"click\s+here",
    r"urgent\s+(action|response)\s+required",
    r"verify\s+(your|account)",
    r"account\s+(suspended|closed|restricted)",
    r"deposit\s+funds",
    r"claim\s+your\s+prize",
    r"limited\s+time\s+offer",
    r"work\s+from\s+home",
]

COMPILED = [re.compile(p, flags=re.IGNORECASE) for p in RAW_PATTERNS]

def rule_score(text: str) -> int:
    return sum(1 for rx in COMPILED if rx.search(text))

def matched_rules(text: str):
    return [rx.pattern for rx in COMPILED if rx.search(text)]
