import pandas as pd
import joblib

from scipy.sparse import hstack, csr_matrix
from feature_extraction import extract_features


# Load both models
old_model = joblib.load("models/phishing_model.pkl")

new_data = joblib.load("models/improved_model.pkl")
new_model = new_data["model"]
vectorizer = new_data["vectorizer"]


# URLs for testing
urls = [
    "https://www.google.com",
    "https://github.com/",
    "https://www.microsoft.com",
    "https://www.amazon.com",
    "https://www.wikipedia.org",
    "https://www.apple.com",
    "https://www.paypal.com",
    "https://www.youtube.com",
    "http://paypal-security-verify.example/login",
    "http://bank-account-update.example/secure/login"
]


# Extract numerical features
features = pd.DataFrame(
    [extract_features(url) for url in urls],
    columns=[
        "URLLength",
        "DomainLength",
        "IsDomainIP",
        "NoOfSubDomain",
        "HasObfuscation",
        "NoOfLettersInURL",
        "NoOfDegitsInURL",
        "NoOfEqualsInURL",
        "NoOfQMarkInURL",
        "NoOfAmpersandInURL",
        "IsHTTPS"
    ]
)


# Old model predictions
old_predictions = old_model.predict(features)


# New model predictions
text_features = vectorizer.transform(urls)

new_features = hstack([
    text_features,
    csr_matrix(features.values)
])

new_predictions = new_model.predict(new_features)


# Display comparison
print("\nMODEL COMPARISON")
print("=" * 85)

for i, url in enumerate(urls):

    old_result = "LEGITIMATE" if old_predictions[i] == 1 else "PHISHING"
    new_result = "LEGITIMATE" if new_predictions[i] == 1 else "PHISHING"

    print("\nURL:", url)
    print("Old Random Forest:", old_result)
    print("New Improved Model:", new_result)
    print("-" * 85)