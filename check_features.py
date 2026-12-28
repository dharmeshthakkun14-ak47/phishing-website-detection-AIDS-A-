import pandas as pd
from feature_extraction import extract_features

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")
df = df.dropna(subset=["URL", "label"])

columns = [
    "URLLength", "DomainLength", "IsDomainIP",
    "NoOfSubDomain", "HasObfuscation",
    "NoOfLettersInURL", "NoOfDegitsInURL",
    "NoOfEqualsInURL", "NoOfQMarkInURL",
    "NoOfAmpersandInURL", "IsHTTPS"
]

X = pd.DataFrame(
    df["URL"].apply(extract_features).tolist(),
    columns=columns
)

X["URL"] = df["URL"].values
X["label"] = df["label"].values

groups = X.groupby(columns)

count = 0

for _, group in groups:
    if group["label"].nunique() > 1:
        print(group[["URL", "label"]].to_string(index=False))
        print("-" * 50)

        count += 1

    if count == 5:
        break

print("Displayed 5 mixed combinations.")