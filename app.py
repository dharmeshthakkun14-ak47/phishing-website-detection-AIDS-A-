from flask import (
    Flask, jsonify, request, send_from_directory,
    redirect, session, url_for, render_template_string
)

import joblib
import pandas as pd
import os
import sqlite3

from functools import wraps
from urllib.parse import urlparse
from dotenv import load_dotenv

from google_auth_oauthlib.flow import Flow
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

from feature_extraction import extract_features


# ==============================
# LOAD ENVIRONMENT VARIABLES
# ==============================

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
SECRET_KEY = os.getenv("SECRET_KEY")

if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET or not SECRET_KEY:
    raise ValueError("Google credentials or SECRET_KEY missing in .env file")

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"


# ==============================
# FLASK APPLICATION
# ==============================

app = Flask(
    __name__,
    static_folder="frontend",
    static_url_path=""
)

app.secret_key = SECRET_KEY

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


# ==============================
# LOAD TRAINED ML MODEL
# ==============================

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


# ==============================
# TRUSTED DOMAINS
# ==============================

TRUSTED_DOMAINS = {
    "google.com",
    "google.co.in",
    "gmail.com",
    "googleapis.com",
    "gstatic.com",

    "github.com",
    "githubassets.com",

    "microsoft.com",
    "microsoftonline.com",
    "live.com",
    "outlook.com",
    "office.com",
    "office365.com",
    "azure.com",

    "amazon.com",
    "amazon.in",
    "amazon.co.uk",
    "amazon.de",
    "amazon.co.jp",

    "zoom.us",
    "zoom.com"
}


def is_trusted_website(url):

    hostname = urlparse(url).hostname

    if not hostname:
        return False

    hostname = hostname.lower().rstrip(".")

    for domain in TRUSTED_DOMAINS:

        if hostname == domain or hostname.endswith("." + domain):
            return True

    return False


# ==============================
# GENERATE REASONING
# ==============================

def generate_reasoning(features, prediction):

    values = dict(zip(feature_names, features))

    risk_reasons = []
    safe_reasons = []

    if values["URLLength"] > 75:
        risk_reasons.append("The URL is unusually long.")
    else:
        safe_reasons.append("The URL length is within a normal range.")

    if values["DomainLength"] > 30:
        risk_reasons.append("The domain name is unusually long.")
    else:
        safe_reasons.append("The domain length does not show an unusual pattern.")

    if values["IsDomainIP"] == 1:
        risk_reasons.append(
            "The website uses an IP address instead of a regular domain name."
        )
    else:
        safe_reasons.append("The website uses a regular domain name.")

    if values["NoOfSubDomain"] >= 3:
        risk_reasons.append("The URL contains multiple subdomains.")
    else:
        safe_reasons.append(
            "The URL does not contain an unusually high number of subdomains."
        )

    if values["HasObfuscation"] == 1:
        risk_reasons.append("Possible URL obfuscation patterns were detected.")
    else:
        safe_reasons.append("No URL obfuscation was detected.")

    if values["NoOfDegitsInURL"] > 10:
        risk_reasons.append("The URL contains an unusually high number of digits.")
    else:
        safe_reasons.append(
            "The number of digits in the URL is within a normal range."
        )

    if values["NoOfEqualsInURL"] >= 2:
        risk_reasons.append("Multiple equals signs were found in the URL.")

    if values["NoOfQMarkInURL"] >= 2:
        risk_reasons.append("Multiple question marks were found in the URL.")

    if values["NoOfAmpersandInURL"] >= 3:
        risk_reasons.append("The URL contains several ampersands.")

    if values["IsHTTPS"] == 0:
        risk_reasons.append("The URL does not use HTTPS encryption.")
    else:
        safe_reasons.append("The URL uses HTTPS encryption.")

    if prediction == "Phishing":

        reasons = risk_reasons

        if not reasons:
            reasons.append(
                "The machine learning model identified a suspicious combination of URL characteristics."
            )

        recommendation = (
            "Avoid visiting this website or entering personal information."
        )

    else:

        reasons = safe_reasons

        if risk_reasons:
            reasons.append(
                "Some unusual URL characteristics were present, but the model classified the overall URL as legitimate."
            )
        else:
            reasons.append(
                "No major suspicious URL characteristics were detected."
            )

        recommendation = (
            "No obvious phishing indicators were identified in this URL. "
            "However, always verify the website before sharing sensitive information."
        )

    return {
        "reasons": reasons,
        "recommendation": recommendation
    }


# ==============================
# DATABASE CONNECTION
# ==============================

def get_db():

    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row

    return conn


# ==============================
# LOGIN REQUIRED
# ==============================

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


# ==============================
# GOOGLE OAUTH FLOW
# ==============================

def create_google_flow():

    client_config = {

        "web": {

            "client_id": GOOGLE_CLIENT_ID,

            "client_secret": GOOGLE_CLIENT_SECRET,

            "auth_uri": "https://accounts.google.com/o/oauth2/auth",

            "token_uri": "https://oauth2.googleapis.com/token",

            "redirect_uris": [
                url_for("google_callback", _external=True)
            ]

        }

    }

    flow = Flow.from_client_config(
        client_config,

        scopes=[
            "openid",
            "https://www.googleapis.com/auth/userinfo.email",
            "https://www.googleapis.com/auth/userinfo.profile"
        ]
    )

    flow.redirect_uri = url_for(
        "google_callback",
        _external=True
    )

    return flow


# ==============================
# LOGIN PAGE
# ==============================

@app.route("/login")
def login():

    if "user_id" in session:
        return redirect(url_for("home"))

    return render_template_string("""

    <!DOCTYPE html>
    <html>

    <head>

        <title>Login | PhishGuard</title>

        <style>

            body {
                font-family: Arial, sans-serif;
                background: #f4e8d8;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }

            .box {
                background: white;
                padding: 45px;
                border-radius: 15px;
                text-align: center;
                width: 320px;
            }

            h1 {
                color: #543c2d;
            }

            p {
                color: #777;
            }

            a {
                display: block;
                background: #543c2d;
                color: white;
                padding: 14px;
                text-decoration: none;
                border-radius: 8px;
                margin-top: 25px;
            }

        </style>

    </head>

    <body>

        <div class="box">

            <h1>PhishGuard</h1>

            <p>Sign in to continue to PhishGuard.</p>

            <a href="/login/google">
                Continue with Google
            </a>

        </div>

    </body>

    </html>

    """)


# ==============================
# GOOGLE LOGIN
# ==============================

@app.route("/login/google")
def google_login():

    flow = create_google_flow()

    authorization_url, state = flow.authorization_url(
        access_type="online",
        prompt="select_account",
        code_challenge_method="S256"
    )

    session["oauth_state"] = state
    session["oauth_code_verifier"] = flow.code_verifier

    return redirect(authorization_url)


# ==============================
# GOOGLE CALLBACK
# ==============================

@app.route("/login/google/callback")
def google_callback():

    try:

        saved_state = session.get("oauth_state")
        saved_verifier = session.get("oauth_code_verifier")

        if not saved_state or not saved_verifier:
            return "Login session expired. Please try again.", 400

        flow = create_google_flow()

        flow.state = saved_state
        flow.code_verifier = saved_verifier

        flow.fetch_token(
            authorization_response=request.url
        )

        credentials = flow.credentials

        user_info = id_token.verify_oauth2_token(
            credentials.id_token,
            google_requests.Request(),
            GOOGLE_CLIENT_ID
        )

        google_id = user_info["sub"]
        name = user_info.get("name", "User")
        email = user_info.get("email", "")
        picture = user_info.get("picture", "")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""

            INSERT INTO users
            (google_id, name, email, picture)

            VALUES (?, ?, ?, ?)

            ON CONFLICT(google_id)
            DO UPDATE SET

            name = excluded.name,
            email = excluded.email,
            picture = excluded.picture

        """, (
            google_id,
            name,
            email,
            picture
        ))

        conn.commit()

        user = cursor.execute(
            "SELECT id FROM users WHERE google_id = ?",
            (google_id,)
        ).fetchone()

        conn.close()

        session.clear()

        session["user_id"] = user["id"]
        session["user_name"] = name
        session["user_email"] = email
        session["user_picture"] = picture

        return redirect(url_for("home"))

    except Exception as e:

        print("Google Login Error:", str(e))

        return "Google login failed. Please try again.", 400


# ==============================
# HOME PAGE
# ==============================

@app.route("/")
@login_required
def home():

    return send_from_directory(
        "frontend",
        "index.html"
    )


# ==============================
# SCANNER PAGE
# ==============================

@app.route("/scanner")
@login_required
def scanner():

    return send_from_directory(
        "frontend",
        "scanner.html"
    )


# ==============================
# ABOUT PAGE
# ==============================

@app.route("/about")
@login_required
def about():

    return send_from_directory(
        "frontend",
        "about.html"
    )


# ==============================
# DASHBOARD
# ==============================

@app.route("/dashboard")
@login_required
def dashboard():

    conn = get_db()
    cursor = conn.cursor()

    user_id = session["user_id"]

    total_scans = cursor.execute("""
        SELECT COUNT(*)
        FROM scan_history
        WHERE user_id = ?
    """, (user_id,)).fetchone()[0]

    phishing_count = cursor.execute("""
        SELECT COUNT(*)
        FROM scan_history
        WHERE user_id = ?
        AND prediction = 'Phishing'
    """, (user_id,)).fetchone()[0]

    legitimate_count = cursor.execute("""
        SELECT COUNT(*)
        FROM scan_history
        WHERE user_id = ?
        AND prediction = 'Legitimate'
    """, (user_id,)).fetchone()[0]

    history = cursor.execute("""
        SELECT url, prediction, scan_date
        FROM scan_history
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 10
    """, (user_id,)).fetchall()

    conn.close()

    return render_template_string("""

    <!DOCTYPE html>
    <html>

    <head>

        <title>Dashboard | PhishGuard</title>

        <style>

            body {
                font-family: Arial, sans-serif;
                background: #f4e8d8;
                padding: 40px;
                color: #543c2d;
            }

            .container {
                max-width: 1000px;
                margin: auto;
            }

            .cards {
                display: flex;
                gap: 20px;
                margin: 30px 0;
                flex-wrap: wrap;
            }

            .card {
                background: white;
                padding: 25px;
                border-radius: 12px;
                flex: 1;
                min-width: 150px;
            }

            table {
                width: 100%;
                background: white;
                border-collapse: collapse;
                border-radius: 10px;
                overflow: hidden;
            }

            th, td {
                padding: 15px;
                text-align: left;
                border-bottom: 1px solid #eee;
            }

            th {
                background: #543c2d;
                color: white;
            }

            a {
                color: #543c2d;
            }

        </style>

    </head>

    <body>

        <div class="container">

            <h1>Welcome, {{ name }}!</h1>

            <p>{{ email }}</p>

            <a href="/">Home</a> |
            <a href="/scanner">Scan URL</a> |
            <a href="/logout">Logout</a>

            <div class="cards">

                <div class="card">
                    <h3>Total Scans</h3>
                    <h1>{{ total }}</h1>
                </div>

                <div class="card">
                    <h3>Phishing URLs</h3>
                    <h1>{{ phishing }}</h1>
                </div>

                <div class="card">
                    <h3>Legitimate URLs</h3>
                    <h1>{{ legitimate }}</h1>
                </div>

            </div>

            <h2>Recent Scan History</h2>

            <table>

                <tr>
                    <th>URL</th>
                    <th>Result</th>
                    <th>Date</th>
                </tr>

                {% for item in history %}

                <tr>
                    <td>{{ item['url'] }}</td>
                    <td>{{ item['prediction'] }}</td>
                    <td>{{ item['scan_date'] }}</td>
                </tr>

                {% else %}

                <tr>
                    <td colspan="3">No scans yet.</td>
                </tr>

                {% endfor %}

            </table>

        </div>

    </body>

    </html>

    """,

    name=session.get("user_name"),
    email=session.get("user_email"),
    total=total_scans,
    phishing=phishing_count,
    legitimate=legitimate_count,
    history=history

    )


# ==============================
# LOGOUT
# ==============================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==============================
# CSS AND JAVASCRIPT
# ==============================

@app.route("/style.css")
@login_required
def style():

    return send_from_directory(
        "frontend",
        "style.css"
    )


@app.route("/script.js")
@login_required
def script():

    return send_from_directory(
        "frontend",
        "script.js"
    )


@app.route("/auth.js")
@login_required
def auth():

    return send_from_directory(
        "frontend",
        "auth.js"
    )


# ==============================
# USER INFORMATION
# ==============================

@app.route("/api/user")
@login_required
def get_user():

    return jsonify({
        "name": session.get("user_name"),
        "email": session.get("user_email"),
        "picture": session.get("user_picture")
    })


# ==============================
# BACKEND HEALTH CHECK
# ==============================

@app.route("/api/health")
def health():

    return jsonify({

        "status": "Backend is working!",

        "model": "Random Forest loaded"

    })


# ==============================
# URL PREDICTION
# ==============================

@app.route("/api/predict", methods=["POST"])
@login_required
def predict():

    try:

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

        parsed_url = urlparse(url)

        if (
            parsed_url.scheme not in ["http", "https"]
            or not parsed_url.hostname
            or "." not in parsed_url.hostname
        ):

            return jsonify({
                "error": "Invalid URL"
            }), 400

        # Check trusted domain

        if is_trusted_website(url):

            result = "Legitimate"

            explanation = {

                "reasons": [
                    "The domain has a well-established online presence.",
                    "The website uses a recognised domain structure associated with established online services."
                ],

                "recommendation": (
                    "No major URL-level security concerns were identified."
                )

            }

        else:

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

            explanation = generate_reasoning(
                features,
                result
            )

        # Save scan history

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""

            INSERT INTO scan_history
            (user_id, url, prediction)

            VALUES (?, ?, ?)

        """, (
            session["user_id"],
            url,
            result
        ))

        conn.commit()
        conn.close()

        # Send result to frontend

        return jsonify({

            "url": url,

            "prediction": result,

            "reasons": explanation["reasons"],

            "recommendation": explanation["recommendation"],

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

    app.run(debug=True)