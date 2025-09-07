
from flask import Flask, render_template, request
import joblib
from spamcore.preprocess import normalize_text
from spamcore.rules import rule_score, matched_rules
from spamcore.model import get_vectorizer, get_classifier

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    details = None

    if request.method == "POST":
        email_text = request.form.get("email", "")

        # Normalize / clean text
        norm_text = normalize_text(email_text)

        # Rule-based score and matches (TOC part)
        rs = rule_score(norm_text)
        matches = matched_rules(norm_text)

        # ML probability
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

    return render_template("index.html", result=result, details=details)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
