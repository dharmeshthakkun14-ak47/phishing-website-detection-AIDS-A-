import pandas as pd
import joblib

from scipy.sparse import hstack, csr_matrix
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

from feature_extraction import extract_features


# Load dataset
print("Loading dataset...")

df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

df = df.dropna(subset=["URL", "label"])
df = df.drop_duplicates(subset=["URL"])

# Get URLs and labels
urls = df["URL"].astype(str)
y = df["label"]


# Split dataset
X_train_urls, X_test_urls, y_train, y_test = train_test_split(
    urls,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Extract numerical features
print("Extracting numerical features...")

X_train_numeric = pd.DataFrame(
    X_train_urls.apply(extract_features).tolist()
)

X_test_numeric = pd.DataFrame(
    X_test_urls.apply(extract_features).tolist()
)


# Extract character patterns
print("Extracting URL patterns...")

vectorizer = TfidfVectorizer(
    analyzer="char",
    ngram_range=(3, 5),
    max_features=30000,
    min_df=3,
    dtype="float32"
)

X_train_text = vectorizer.fit_transform(X_train_urls)

X_test_text = vectorizer.transform(X_test_urls)


# Combine numerical and text features
X_train = hstack([
    X_train_text,
    csr_matrix(X_train_numeric.values)
])

X_test = hstack([
    X_test_text,
    csr_matrix(X_test_numeric.values)
])


# Train model
print("Training improved model...")

model = SGDClassifier(
    loss="log_loss",
    max_iter=20,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)


# Test model
y_pred = model.predict(X_test)


# Display results
print("\nImproved Model Results")
print("----------------------")

print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")

print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Phishing", "Legitimate"]
))


# Save improved model separately
joblib.dump(
    {
        "model": model,
        "vectorizer": vectorizer
    },
    "models/improved_model.pkl"
)

print("\nImproved model saved successfully!")