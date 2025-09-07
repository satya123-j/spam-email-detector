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

    if request.method == "POST":
        email_text = request.form.get("email", "")
        norm_text = normalize_text(email_text)

        # Rule-based detection (TOC)
        rs = rule_score(norm_text)
        matches = matched_rules(norm_text)  # list of regex patterns that matched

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
            "matched_rules": matches
        }

        # Count number of matches for each rule
        for pat in matches:
            try:
                match_counts[pat] = len(re.findall(pat, norm_text))
            except Exception:
                match_counts[pat] = 0

        # FA simulation: show for first matched rule
        if matches:
            raw = matches[0]  # original regex pattern
            # Simplify regex to literal string for demo
            clean = raw.replace("\\s+", " ").replace("\\s*", " ").replace("\\d+", "0")
            clean = re.sub(r"[^a-z0-9 ]", "", clean.lower()).strip()
            pattern = raw
            fa_states, accepted = simulate_fa(clean, norm_text)

    return render_template(
        "index.html",
        result=result,
        details=details,
        fa_states=fa_states,
        accepted=accepted,
        pattern=pattern,
        match_counts=match_counts
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
