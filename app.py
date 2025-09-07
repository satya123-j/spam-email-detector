from flask import Flask, render_template, request
import re
from spamcore.preprocess import normalize_text
from spamcore.rules import rule_score, matched_rules
from spamcore.model import get_vectorizer, get_classifier
from spamcore.fa_simulator import simulate_fa

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    details = None
    fa_states = []
    accepted = False
    pattern = None
    match_counts = {}
    matched_substring = None
    matched_start = None

    if request.method == "POST":
        email_text = request.form.get("email", "")
        norm_text = normalize_text(email_text)

        # Rule-based detection (TOC)
        rs = rule_score(norm_text)
        matches = matched_rules(norm_text)  # list of tuples: (pattern, substring, start)

        # Machine Learning detection
        vec = get_vectorizer()
        clf = get_classifier()
        X = vec.transform([norm_text])
        p_spam = float(clf.predict_proba(X)[0, 1])

        # Combine scores
        final_score = 0.6 * p_spam + 0.4 * (min(rs, 5) / 5.0)
        label = "SPAM 🚨" if final_score >= 0.5 else "Not Spam ✅"

        result = {"label": label, "final_score": round(final_score, 3)}
        details = {
            "probability_spam": round(p_spam, 3),
            "rule_match_count": int(rs),
            "matched_rules": [m[0] for m in matches]  # raw patterns
        }

        # Count number of matches for each regex rule (full counts)
        for raw_pattern in [p for p,_,_ in matches]:
            try:
                match_counts[raw_pattern] = len(re.findall(raw_pattern, norm_text, flags=re.IGNORECASE))
            except Exception:
                match_counts[raw_pattern] = 0

        # If we have matches, pick the first match and simulate the exact matched substring
        if matches:
            raw_pattern, substring, start_idx = matches[0]
            matched_substring = substring
            matched_start = start_idx

            # Simulate FA using the exact matched substring and its start index
            fa_states, accepted = simulate_fa(substring.lower(), norm_text, start_index=start_idx)
            pattern = raw_pattern

    return render_template(
        "index.html",
        result=result,
        details=details,
        fa_states=fa_states,
        accepted=accepted,
        pattern=pattern,
        match_counts=match_counts,
        matched_substring=matched_substring,
        matched_start=matched_start
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
