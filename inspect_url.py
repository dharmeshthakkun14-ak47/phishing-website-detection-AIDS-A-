import pandas as pd
from urllib.parse import urlparse

print("Loading dataset...")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

# Select 10 random URLs
sample = df.sample(n=10, random_state=42)

print("\n========== URL FEATURE INVESTIGATION ==========")

for index, row in sample.iterrows():

    url = str(row["URL"])
    parsed = urlparse(url)

    domain = parsed.hostname or ""

    print("\n----------------------------------------")
    print("URL:", repr(url))

    print("\nURL LENGTH")
    print("Dataset:", row["URLLength"])
    print("Our length:", len(url))
    print("Length minus 1:", len(url) - 1)

    print("\nLETTER COUNT")
    print("Dataset:", row["NoOfLettersInURL"])
    print("All URL letters:", sum(c.isalpha() for c in url))
    print("Domain letters:", sum(c.isalpha() for c in domain))
    print("Domain without www:",
          sum(c.isalpha() for c in domain.replace("www.", "")))
    print("Letters without scheme:",
          sum(c.isalpha() for c in url.split("://")[-1]))

    print("\nDOMAIN DETAILS")
    print("Parsed domain:", domain)
    print("Scheme:", parsed.scheme)

print("\n========== INVESTIGATION COMPLETED ==========")