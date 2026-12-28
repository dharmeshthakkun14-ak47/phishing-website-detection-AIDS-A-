"""Train a model that looks ONLY at the domain name, then test it.

Saves models/domain_model.pkl. Existing models are not touched.
"""
from pathlib import Path
from urllib.parse import urlparse

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit

from dataset_features import FEATURE_NAMES, extract_features

SAVE_PATH = Path("models/domain_model.pkl")


def domain_only(url):
    # https://www.github.com/scikit-learn  ->  github.com
    if "://" not in url:
        url = "//" + url
    try:
        host = urlparse(url).hostname or ""
    except ValueError:
        return ""
    return host.removeprefix("www.")


def make_features(domains):
    return pd.DataFrame([extract_features(d) for d in domains])[FEATURE_NAMES]


if SAVE_PATH.exists():
    raise SystemExit(f"{SAVE_PATH} already exists. Rename it first.")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv",
                 usecols=["URL", "label"], encoding="utf-8-sig")
df["domain"] = df["URL"].apply(domain_only)

# Keep each domain only once per label
df = df[df["domain"] != ""].drop_duplicates(subset=["domain", "label"])
df = df.reset_index(drop=True)
print("Domains used, by label:")
print(df["label"].value_counts())

X = make_features(df["domain"])
y = df["label"]

splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train, test = next(splitter.split(X, y, groups=df["domain"]))

print("\nTraining...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X.iloc[train], y.iloc[train])

predicted = model.predict(X.iloc[test])
print("Accuracy:", accuracy_score(y.iloc[test], predicted))
print("Confusion matrix (0 = phishing, 1 = legitimate):")
print(confusion_matrix(y.iloc[test], predicted))

joblib.dump(model, SAVE_PATH, compress=3)
print("\nSaved:", SAVE_PATH)

# All of these are legitimate
safe_urls = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.google.com/search?q=python",
    "https://en.wikipedia.org/wiki/Phishing",
    "https://github.com/scikit-learn/scikit-learn",
    "https://docs.python.org/3/tutorial/",
    "https://github.com",
]

print("\nSafe URL test:")
results = model.predict(make_features([domain_only(u) for u in safe_urls]))
for url, label in zip(safe_urls, results):
    print("PHISHING  " if label == 0 else "Legitimate", url)