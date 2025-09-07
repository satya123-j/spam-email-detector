
# Spam Email Detector (TOC + ML) — Web App

A portfolio-ready project demonstrating Theory of Computation (regex/automata rules) + Machine Learning to detect spam.
Built with Flask for a simple website UI.

## ✨ Features
- TOC-based **regex rules** compiled in Python (finite automata under the hood)
- **ML classifier** (TF‑IDF + Logistic Regression)
- **Explainability**: shows matched rules + spam probability
- Ready to **deploy** (Heroku/Render) and **showcase** on GitHub

## 🧱 Project Structure
```
spam-email-detector/
├── app.py
├── spamcore/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── rules.py
│   └── model.py
├── scripts/
│   └── train.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── model/                # trained artifacts saved here
├── data/
│   └── SMSSpamCollection.csv (you add this)
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Quickstart
1) **Clone or unzip** this project.
2) Open a terminal in the project folder.
3) Create a virtual environment and install deps:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

4) **Add data** (recommended): place `data/SMSSpamCollection.csv` with columns `label,text`.  
   If you don’t have it yet, the trainer will fall back to a tiny demo set.
5) **Train the model**:
```bash
python scripts/train.py
```
   This creates `model/tfidf.joblib` and `model/clf.joblib`.

6) **Run the website locally**:
```bash
python app.py
# open http://127.0.0.1:5000
```

## 📦 Deploy (Heroku-style / Render)
- Create `Procfile` with:  
  ```
  web: gunicorn app:app
  ```
- Push to GitHub.
- On your hosting (e.g., Render):
  - New Web Service → connect repo → select Python → build command:
    ```
    pip install -r requirements.txt
    ```
    Start command:
    ```
    gunicorn app:app
    ```

## 🧠 How it works
- **Preprocess**: normalize Unicode, strip HTML, lowercase, basic leet deobfuscation.
- **Rules (TOC)**: regex patterns like `free\s+money`, `win\s*\$\d+`. Each regex compiles to a finite automaton.
- **ML**: TF-IDF features + Logistic Regression gives a spam probability.
- **Scoring**: final score = `0.6 * ML + 0.4 * (rule_matches/5)` → threshold 0.5.

## 🧪 Improving
- Add more rules to `spamcore/rules.py`.
- Add header-based checks (SPF/DKIM), URL parsing, homoglyph normalization.
- Swap Logistic Regression for Linear SVM or XGBoost.
- Use Aho‑Corasick for thousands of patterns (multi-pattern matching).

## 📸 Screenshots
- Add screenshots of the web UI and include in your GitHub README.

---

Made for learning + portfolio. Enjoy!
