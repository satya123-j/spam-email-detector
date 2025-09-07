
# Train TF-IDF + Logistic Regression with simple normalization
# Saves model/tfidf.joblib and model/clf.joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
import joblib

from spamcore.preprocess import normalize_text

DATA_CSV = "data/SMSSpamCollection.csv"  # expected columns: ['label','text'] where label in {'spam','ham'}

def load_data():
    if os.path.exists(DATA_CSV):
        df = pd.read_csv("data/SMSSpamCollection.tsv", sep="\t", names=["label", "text"])
        # Try to infer column names if using UCI format.
        if "label" not in df.columns or "text" not in df.columns:
            # Try common alternatives
            if set(df.columns[:2]) == set(["v1", "v2"]):
                df = df.rename(columns={"v1": "label", "v2": "text"})
        return df[["label", "text"]]
    else:
        # Fallback tiny dataset so the pipeline runs
        print(f"[WARN] {DATA_CSV} not found. Using tiny fallback dataset for demo.")
        data = {
            "label": ["spam","spam","ham","ham","spam","ham"],
            "text": [
                "Win $1000 now, click here",
                "Free money waiting for you",
                "See you at lunch tomorrow",
                "Project meeting rescheduled to Friday",
                "Urgent action required to verify your account",
                "Thanks for your help earlier"
            ]
        }
        return pd.DataFrame(data)

def main():
    df = load_data()
    df["y"] = df["label"].map({"ham": 0, "spam": 1})
    df["text_norm"] = df["text"].apply(normalize_text)

    X_train, X_test, y_train, y_test = train_test_split(
        df["text_norm"], df["y"], test_size=0.2, random_state=42, stratify=df["y"]
    )

    vec = TfidfVectorizer(ngram_range=(1,2), max_features=40000)
    Xtr = vec.fit_transform(X_train)
    Xte = vec.transform(X_test)

    clf = LogisticRegression(max_iter=1000, n_jobs=None)
    clf.fit(Xtr, y_train)

    ypred = clf.predict(Xte)
    yprob = clf.predict_proba(Xte)[:,1]

    print(classification_report(y_test, ypred, digits=4))
    try:
        auc = roc_auc_score(y_test, yprob)
        print("ROC AUC:", round(auc, 4))
    except Exception as e:
        print("AUC not available:", e)

    # Save artifacts
    os.makedirs("model", exist_ok=True)
    joblib.dump(vec, "model/tfidf.joblib")
    joblib.dump(clf, "model/clf.joblib")
    print("Saved model/tfidf.joblib and model/clf.joblib")

if __name__ == "__main__":
    main()
