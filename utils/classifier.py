import re
import string

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.pipeline import make_pipeline

from utils.dataset_io import DATA_DIR, DATASET_FILE, load_dataset
from utils.preprocess import preprocess

MODEL_FILE = DATA_DIR / 'model.joblib'
PUNCT_TO_SPACE = str.maketrans(string.punctuation, ' ' * len(string.punctuation))

_model = None
_model_time = None


def clean(text):
    text = preprocess(text).translate(PUNCT_TO_SPACE)
    return re.sub(r'\s+', ' ', text).strip()


def train():
    df = load_dataset()
    model = make_pipeline(
        CountVectorizer(ngram_range=(1, 2)),
        RandomForestClassifier(n_jobs=-1, class_weight='balanced', random_state=47),
    )
    model.fit(df['text'].map(clean), df['label'])
    joblib.dump(model, MODEL_FILE, compress=3)
    print(f'Đã train trên {len(df)} bài -> {MODEL_FILE}')


def get_model():
    global _model, _model_time
    outdated = DATASET_FILE.exists() and (
        not MODEL_FILE.exists() or DATASET_FILE.stat().st_mtime > MODEL_FILE.stat().st_mtime
    )
    if outdated:
        train()
    mtime = MODEL_FILE.stat().st_mtime
    if _model is None or mtime != _model_time:
        _model, _model_time = joblib.load(MODEL_FILE), mtime
    return _model


def classify(text, threshold=0.5):
    model = get_model()
    p = dict(zip(model.classes_, model.predict_proba([clean(text)])[0]))
    if p['false'] >= threshold:
        return 'false'
    return 'true' if p['true'] >= p['maybe'] else 'maybe'
