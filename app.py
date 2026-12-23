from flask import Flask, jsonify, request, send_from_directory
import joblib
import pandas as pd
from urllib.parse import urlparse
from feature_extraction import extract_features

app = Flask(__name__, static_folder="frontend", static_url_path="")

# Load trained model
model = joblib.load("models/phishing_model.pkl")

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


@app.route("/")
def home():
    return send_from_directory("frontend", "index.html")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "Backend is working!",
        "model": "Random Forest loaded"
    })


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)

        if not data or "url" not in data:
            return jsonify({"error": "Please provide a URL"}), 400

        url = data["url"]

        if not isinstance(url, str):
            return jsonify({"error": "URL must be text"}), 400

        url = url.strip()

        if not url:
            return jsonify({"error": "URL cannot be empty"}), 400

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)

        if parsed.scheme not in ["http", "https"] or not parsed.hostname:
            return jsonify({"error": "Invalid URL format"}), 400

        features = extract_features(url)

        features_df = pd.DataFrame(
            [features],
            columns=feature_names
        )

        prediction = model.predict(features_df)[0]

        result = "Legitimate" if prediction == 1 else "Phishing" 

        return jsonify({
            "url": url,
            "prediction": result,
            "status": "success"
        })

    except Exception as e:
        print("Prediction Error:", e)

        return jsonify({
            "error": "Unable to process URL"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
    