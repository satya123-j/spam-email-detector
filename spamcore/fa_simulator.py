# spamcore/fa_simulator.py
def simulate_fa(pattern: str, text: str):
    """
    Simulate a simple Finite Automaton for literal string matching.
    Returns (states_list, accepted_bool).
    states_list: list of tuples (index, char_from_text, transition_str)
    """
    pattern = (pattern or "").lower()
    text = (text or "").lower()

    states = []
    current_state = 0
    accept_state = len(pattern)

    # If empty pattern -> not meaningful; return empty
    if accept_state == 0:
        return states, False

    for i, ch in enumerate(text):
        if current_state < accept_state and ch == pattern[current_state]:
            states.append((i, ch, f"q{current_state} → q{current_state+1}"))
            current_state += 1
        else:
            states.append((i, ch, f"q{current_state} → q{current_state} (no match)"))

        if current_state == accept_state:
            # Found the full pattern in the input
            return states, True

    # End of input
    return states, current_state == accept_state
