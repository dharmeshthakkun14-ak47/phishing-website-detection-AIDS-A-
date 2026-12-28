from flask import Flask, jsonify, request, send_from_directory
import joblib
import pandas as pd
import os

from feature_extraction import extract_features


# Flask application
app = Flask(
    __name__,
    static_folder="frontend",
    static_url_path=""
)


# Load trained ML model
model = joblib.load("models/phishing_model.pkl")


# Feature names (must match training order)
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


# ==============================
# HOME PAGE
# ==============================

@app.route("/")
def home():
    return send_from_directory("frontend", "index.html")


# ==============================
# SCANNER PAGE
# ==============================

@app.route("/scanner")
def scanner():
    return send_from_directory("frontend", "scanner.html")


# ==============================
# ABOUT PAGE
# ==============================

@app.route("/about")
def about():
    return send_from_directory("frontend", "about.html")


# ==============================
# CSS AND JAVASCRIPT
# ==============================

@app.route("/style.css")
def style():
    return send_from_directory("frontend", "style.css")


@app.route("/script.js")
def script():
    return send_from_directory("frontend", "script.js")


# ==============================
# BACKEND HEALTH CHECK
# ==============================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "Backend is working!",
        "model": "Random Forest loaded"
    })


# ==============================
# URL PREDICTION
# ==============================

@app.route("/api/predict", methods=["POST"])
def predict():

    try:

        # Get URL from frontend
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "error": "Invalid request data"
            }), 400

        url = data.get("url", "")

        if not isinstance(url, str):
            return jsonify({
                "error": "URL must be text"
            }), 400

        url = url.strip()

        if url == "":
            return jsonify({
                "error": "Please enter a URL"
            }), 400


        # Add HTTPS if protocol is missing
        if not url.startswith(("http://", "https://")):
            url = "https://" + url


        # Validate URL
        from urllib.parse import urlparse

        parsed_url = urlparse(url)

        if (
            parsed_url.scheme not in ["http", "https"]
            or not parsed_url.hostname
            or "." not in parsed_url.hostname
        ):

            return jsonify({
                "error": "Invalid URL"
            }), 400


        # Extract URL features
        features = extract_features(url)


        # Convert features into DataFrame
        features_df = pd.DataFrame(
            [features],
            columns=feature_names
        )


        # Make prediction
        prediction = model.predict(features_df)[0]


        # Dataset mapping:
        # 0 = Phishing
        # 1 = Legitimate

        if prediction == 1:
            result = "Legitimate"
        else:
            result = "Phishing"


        # Send result to frontend
        return jsonify({

            "url": url,

            "prediction": result,

            "status": "success"

        })


    except Exception as e:

        print("Prediction Error:", str(e))

        return jsonify({
            "error": "Something went wrong while analysing the URL."
        }), 500


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":

    app.run(
        debug=True
    )