"""Train a model on small letter chunks from the domain name, then test it.

Saves models/domain_tfidf_model.pkl. Existing models are not touched.
"""
from pathlib import Path
from urllib.parse import urlparse

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline

SAVE_PATH = Path("models/domain_tfidf_model.pkl")


def domain_only(url):
    # https://www.github.com/scikit-learn  ->  github.com
    if "://" not in url:
        url = "//" + url
    try:
        host = urlparse(url).hostname or ""
    except ValueError:
        return ""
    return host.removeprefix("www.")


if SAVE_PATH.exists():
    raise SystemExit(f"{SAVE_PATH} already exists. Rename it first.")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv",
                 usecols=["URL", "label"], encoding="utf-8-sig")
df["domain"] = df["URL"].apply(domain_only)
df = df[df["domain"] != ""].drop_duplicates(subset=["domain", "label"])
df = df.reset_index(drop=True)

# Same split as train_domain.py, so the results can be compared
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train, test = next(splitter.split(df, df["label"], groups=df["domain"]))

print("Training...")
model = make_pipeline(
    # Cut each domain into chunks of 2 to 4 characters
    TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=5),
    LogisticRegression(max_iter=1000),
)
model.fit(df["domain"].iloc[train], df["label"].iloc[train])

actual = df["label"].iloc[test]
predicted = model.predict(df["domain"].iloc[test])
table = confusion_matrix(actual, predicted)

print("Accuracy:", accuracy_score(actual, predicted))
print("Phishing missed:", table[0, 1], "of", table[0].sum())
print("Legitimate wrongly flagged:", table[1, 0], "of", table[1].sum())

joblib.dump(model, SAVE_PATH, compress=3)
print("\nSaved:", SAVE_PATH)

# All of these are legitimate
safe_urls = [
    "https://www.google.com/search?q=python",
    "https://en.wikipedia.org/wiki/Phishing",
    "https://github.com/scikit-learn/scikit-learn",
    "https://docs.python.org/3/tutorial/",
    "https://stackoverflow.com/questions",
    "https://www.irctc.co.in",
    "https://www.iitm.ac.in",
    "https://mail.google.com",
]

print("\nSafe URL test:")
results = model.predict([domain_only(u) for u in safe_urls])
for url, label in zip(safe_urls, results):
    print("PHISHING  " if label == 0 else "Legitimate", url)
    