"""Try the new model on a few safe, well-known URLs. No website is opened."""
import joblib
import pandas as pd

from dataset_features import FEATURE_NAMES, extract_features

model = joblib.load("models/features_v2_model.pkl")

# All of these are legitimate
urls = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.google.com/search?q=python",
    "https://en.wikipedia.org/wiki/Phishing",
    "https://github.com/scikit-learn/scikit-learn",
    "https://docs.python.org/3/tutorial/",
    "https://github.com",
]

X = pd.DataFrame([extract_features(url) for url in urls])[FEATURE_NAMES]

for url, label in zip(urls, model.predict(X)):
    print("PHISHING  " if label == 0 else "Legitimate", url)
    