import re

# Starter rule set (extend)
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
    """Return total number of pattern matches (sum of all matches counts)."""
    total = 0
    for rx in COMPILED:
        total += len(list(rx.finditer(text)))
    return total

def matched_rules(text: str):
    """
    Return list of tuples for matches:
      [(pattern_str, matched_substring, start_index), ...]
    The list includes each pattern that had at least one match, using the first match found for that pattern.
    """
    results = []
    for rx, raw in zip(COMPILED, RAW_PATTERNS):
        it = rx.finditer(text)
        first = next(it, None)
        if first:
            results.append((raw, first.group(0), first.start()))
    return results
