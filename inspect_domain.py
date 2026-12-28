"""What do legitimate and phishing URLs in the dataset look like?

Read-only: it does not change the dataset or any model.
"""
import pandas as pd

df = pd.read_csv(
    "dataset/PhiUSIIL_Phishing_URL_Dataset.csv",
    usecols=["URL", "label"],
    encoding="utf-8-sig",
)

checks = {
    "starts with https://www.": r"^https://www\.",
    "starts with https://": r"^https://",
    "has a page path": r"^https?://[^/]+/.",
}

print("Percentage of URLs (0 = phishing, 1 = legitimate)")
for name, pattern in checks.items():
    result = df["URL"].str.contains(pattern, regex=True)
    print("\n" + name)
    print((result.groupby(df["label"]).mean() * 100).round(2))