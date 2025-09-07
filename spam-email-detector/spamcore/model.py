
import os
import joblib

_VEC = None
_CLF = None

def _model_path(name: str) -> str:
    here = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(here, "model", name)

def get_vectorizer():
    global _VEC
    if _VEC is None:
        path = _model_path("tfidf.joblib")
        if not os.path.exists(path):
            raise FileNotFoundError(
                "Missing model file 'model/tfidf.joblib'. Run training first (see scripts/train.py)."
            )
        _VEC = joblib.load(path)
    return _VEC

def get_classifier():
    global _CLF
    if _CLF is None:
        path = _model_path("clf.joblib")
        if not os.path.exists(path):
            raise FileNotFoundError(
                "Missing model file 'model/clf.joblib'. Run training first (see scripts/train.py)."
            )
        _CLF = joblib.load(path)
    return _CLF
