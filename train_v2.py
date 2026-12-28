"""Train a NEW model on features calculated from the URL itself.

Saves models/features_v2_model.pkl. Existing models are not touched.
"""
from pathlib import Path
from urllib.parse import urlparse

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit

from dataset_features import FEATURE_NAMES, extract_features

SAVE_PATH = Path("models/features_v2_model.pkl")
if SAVE_PATH.exists():
    raise SystemExit(f"{SAVE_PATH} already exists. Rename it first.")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv",
                 usecols=["URL", "label"], encoding="utf-8-sig")
df = df.drop_duplicates(subset="URL").reset_index(drop=True)

print("Calculating features...")
X = pd.DataFrame([extract_features(url) for url in df["URL"]])[FEATURE_NAMES]
y = df["label"]


def get_host(url):
    try:
        return urlparse(url).hostname or url
    except ValueError:
        return url


# The same domain never appears in both training and testing
groups = df["URL"].apply(get_host)
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train, test = next(splitter.split(X, y, groups))

print("Training...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X.iloc[train], y.iloc[train])

predicted = model.predict(X.iloc[test])
print("Accuracy:", accuracy_score(y.iloc[test], predicted))
print("Confusion matrix (0 = phishing, 1 = legitimate):")
print(confusion_matrix(y.iloc[test], predicted))

# Are legitimate and phishing URLs shaped very differently in this dataset?
has_path = df["URL"].str.contains(r"^https?://[^/]+/.", regex=True)
print("\nShare of URLs that have a page path, by label:")
print(has_path.groupby(y).mean())

joblib.dump(model, SAVE_PATH, compress=3)
print("\nSaved:", SAVE_PATH)