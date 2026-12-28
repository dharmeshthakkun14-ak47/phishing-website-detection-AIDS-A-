import pandas as pd
import tldextract

print("Loading dataset...")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

# Extract registered domain
def get_domain(url):
    result = tldextract.extract(str(url))

    if not result.suffix:
        return result.domain

    return result.domain + "." + result.suffix


# Extract hostname
def get_hostname(url):
    result = tldextract.extract(str(url))

    parts = []

    if result.subdomain:
        parts.append(result.subdomain)

    if result.domain:
        parts.append(result.domain)

    if result.suffix:
        parts.append(result.suffix)

    return ".".join(parts)


# Extract domain information
print("\nExtracting domain information...")

df["registered_domain"] = df["URL"].apply(get_domain)
df["hostname"] = df["URL"].apply(get_hostname)


# Display sample results
print("\n========== DOMAIN ANALYSIS ==========")

print(
    df[["URL", "hostname", "registered_domain", "label"]]
    .head(25)
    .to_string(index=False)
)


# Registered domain label distribution
print("\n========== TOP REGISTERED DOMAINS ==========")

print(
    df.groupby(["registered_domain", "label"])
    .size()
    .sort_values(ascending=False)
    .head(30)
    .to_string()
)


# Find domains containing both labels
print("\n========== MIXED-LABEL DOMAINS ==========")

domain_labels = df.groupby("registered_domain")["label"].nunique()

mixed_domains = domain_labels[domain_labels > 1].index

mixed_data = df[
    df["registered_domain"].isin(mixed_domains)
]

print(
    mixed_data.groupby(["registered_domain", "label"])
    .size()
    .to_string()
)

print("\nTotal mixed-label domains:", len(mixed_domains))


# Display some mixed-label URL examples
print("\n========== MIXED-LABEL URL EXAMPLES ==========")

if len(mixed_domains) > 0:

    print(
        mixed_data[
            ["URL", "registered_domain", "label"]
        ]
        .head(30)
        .to_string(index=False)
    )

else:
    print("No mixed-label domains found.")


print("\n====================================")
print("DOMAIN ANALYSIS COMPLETED!")
print("====================================")