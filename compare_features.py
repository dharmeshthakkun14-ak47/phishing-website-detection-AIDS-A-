import pandas as pd
from feature_extraction import extract_features

print("Loading dataset...")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

feature_names = [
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

# Select 5000 random URLs
sample = df.sample(n=5000, random_state=42).copy()

print("\nChecking 5000 URLs...")
print("Extracting features...")

# Extract features using our function
extracted = pd.DataFrame(
    sample["URL"].astype(str).apply(extract_features).tolist(),
    columns=feature_names,
    index=sample.index
)

# Get original dataset features
original = sample[feature_names]

# Find mismatches
mismatch = extracted.ne(original)

print("\n========== FEATURE MISMATCH REPORT ==========")

for feature in feature_names:

    count = mismatch[feature].sum()
    percentage = (count / len(sample)) * 100

    print(
        f"{feature}: {count} mismatches "
        f"({percentage:.2f}%)"
    )

# Count URLs having at least one mismatch
wrong_rows = mismatch.any(axis=1).sum()

print("\n========== FINAL RESULT ==========")

print("Total URLs checked:", len(sample))
print("URLs with mismatches:", wrong_rows)
print(
    "URLs matching completely:",
    len(sample) - wrong_rows
)

# Show examples of mismatches
print("\n========== MISMATCH EXAMPLES ==========")

for feature in feature_names:

    if mismatch[feature].any():

        print(f"\nFeature: {feature}")

        examples = sample.loc[
            mismatch[feature], ["URL", feature]
        ].head(5)

        for index, row in examples.iterrows():

            print("URL:", row["URL"])
            print("Dataset value:", row[feature])
            print("Our value:", extracted.loc[index, feature])
            print("---")

print("\nComparison completed!")