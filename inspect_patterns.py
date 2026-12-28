import pandas as pd
import re
from urllib.parse import urlparse

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

sample = df.sample(n=5000, random_state=42)

results = {
    "URLLength": {},
    "NoOfLettersInURL": {}
}

for _, row in sample.iterrows():

    url = str(row["URL"])

    without_scheme = re.sub(r"^https?://", "", url)
    without_www = without_scheme.replace("www.", "", 1)

    domain = urlparse(url).hostname or ""

    length_tests = {
        "Full URL length": len(url),
        "Length minus 1": len(url) - 1,
        "Without trailing slash": len(url.rstrip("/")),
        "Without scheme": len(without_scheme)
    }

    letter_tests = {
        "All URL letters": sum(c.isalpha() for c in url),
        "Without scheme": sum(c.isalpha() for c in without_scheme),
        "Without scheme and www": sum(c.isalpha() for c in without_www),
        "Domain letters": sum(c.isalpha() for c in domain),
        "Without scheme and last character":
            sum(c.isalpha() for c in without_scheme[:-1])
    }

    for name, value in length_tests.items():
        results["URLLength"][name] = (
            results["URLLength"].get(name, 0)
            + (value == row["URLLength"])
        )

    for name, value in letter_tests.items():
        results["NoOfLettersInURL"][name] = (
            results["NoOfLettersInURL"].get(name, 0)
            + (value == row["NoOfLettersInURL"])
        )


print("\n========== URL LENGTH RESULTS ==========")

for name, count in results["URLLength"].items():
    print(f"{name}: {count}/5000 ({count / 50:.2f}%)")


print("\n========== LETTER COUNT RESULTS ==========")

for name, count in results["NoOfLettersInURL"].items():
    print(f"{name}: {count}/5000 ({count / 50:.2f}%)")


print("\nInvestigation completed!")