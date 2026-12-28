import pandas as pd
from urllib.parse import urlparse

# Load dataset
df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

brands = ["github", "google", "paypal", "microsoft"]

# Extract domains
df["domain"] = df["URL"].apply(
    lambda u: urlparse(str(u)).hostname or ""
)

# Check each brand
for brand in brands:

    print("\n==========", brand, "==========")

    data = df[
        df["URL"].str.contains(brand, case=False, na=False)
    ]

    result = data.groupby(
        ["domain", "label"]
    ).size()

    print(result.to_string())