# spamcore/fa_simulator.py

def simulate_fa(pattern: str, text: str, start_index: int = 0):
    """
    Simulate a simple FA (literal string match) for the given pattern against the text.
    - pattern: the literal substring we want the FA to find (already lowercased).
    - text: the full normalized text (lowercased).
    - start_index: the absolute index in the full text where the substring begins (used for display).
    
    Returns (states_list, accepted_bool).
    states_list: list of tuples (abs_index, char_from_text, transition_str)
    """
    pattern = (pattern or "").lower()
    text = (text or "").lower()

    states = []
    if not pattern:
        return states, False

    current_state = 0
    accept_state = len(pattern)

    # We'll simulate scanning the full text, but show progress starting at start_index.
    # For clarity we run through the full text and show whether pattern progress advanced.
    # However, because we extracted the matched substring, we can focus simulation on the substring region.
    # Simulate from start_index up to start_index + len(pattern)
    abs_start = max(0, int(start_index))
    abs_end = min(len(text), abs_start + accept_state)

    for i in range(abs_start, abs_end):
        ch = text[i]
        if current_state < accept_state and ch == pattern[current_state]:
            states.append((i, ch, f"q{current_state} → q{current_state+1}"))
            current_state += 1
        else:
            states.append((i, ch, f"q{current_state} → q{current_state} (no match)"))

        if current_state == accept_state:
            return states, True

    return states, current_state == accept_state
