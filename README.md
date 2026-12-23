# 🔐 Phishing Website Detection Using Machine Learning

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Random_Forest-green)
![Flask](https://img.shields.io/badge/Backend-Flask-black?logo=flask)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS%20%7C%20JavaScript-orange)
![Accuracy](https://img.shields.io/badge/Test_Accuracy-99.51%25-brightgreen)

### 🚀 A Machine Learning Based Web Application for Detecting Potentially Phishing URLs.

---

## 📌 About The Project

Phishing is one of the most common cybersecurity threats. Attackers create fake websites that imitate legitimate platforms to steal sensitive information such as passwords, banking details and personal data.

This project uses **Machine Learning** to analyse URL characteristics and classify website URLs as:

- 🟢 Legitimate
- 🔴 Phishing

The application combines a Random Forest classification model with a Flask backend and an interactive web frontend to provide URL predictions.

---

## 🎯 Project Objectives

- 🔍 Identify potentially phishing URLs using machine learning.
- 🧠 Extract meaningful features from website URLs.
- 📊 Train and evaluate machine learning models.
- 🌐 Develop an interactive web application.
- ⚙️ Integrate the trained ML model with Flask.
- ⚡ Provide quick URL predictions through a simple interface.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Main programming language |
| 🐼 Pandas | Dataset handling and processing |
| 🔢 NumPy | Numerical operations |
| 🤖 Scikit-learn | Machine learning |
| 🌳 Random Forest | Classification algorithm |
| 📦 Joblib | Saving and loading the model |
| 🌐 Flask | Backend development |
| 🎨 HTML | Frontend structure |
| 🖌️ CSS | Frontend styling |
| ⚡ JavaScript | Frontend functionality |
| 🔗 Git & GitHub | Version control |

---

## 📂 Dataset

**Dataset:** PhiUSIIL Phishing URL Dataset

- 📌 Total records: Approximately 235,795
- 📌 Selected input features: 11
- 📌 Target column: `label`

The dataset contains labelled URLs and different characteristics that help the machine learning model distinguish between phishing and legitimate URLs.

### 🔎 Selected Features

The model uses the following 11 URL-based features:

| No. | Feature |
|---:|---|
| 1 | URLLength |
| 2 | DomainLength |
| 3 | IsDomainIP |
| 4 | NoOfSubDomain |
| 5 | HasObfuscation |
| 6 | NoOfLettersInURL |
| 7 | NoOfDegitsInURL |
| 8 | NoOfEqualsInURL |
| 9 | NoOfQMarkInURL |
| 10 | NoOfAmpersandInURL |
| 11 | IsHTTPS |

---

## 🤖 Machine Learning Model

### 🌳 Random Forest Classifier

Random Forest is an ensemble machine learning algorithm that combines multiple decision trees to make predictions.

### ⚙️ Training Workflow

1. 📥 Load the phishing URL dataset.
2. 🧹 Select the required URL features.
3. 🎯 Separate input features and target labels.
4. ✂️ Split the dataset into training and testing sets.
5. 🌳 Train the Random Forest classifier.
6. 📊 Evaluate model performance.
7. 💾 Save the trained model using Joblib.

### 📈 Model Performance

The latest retrained model achieved the following results:

| Metric | Result |
|---|---:|
| Accuracy | **99.51%** |
| Training Data | 80% |
| Testing Data | 20% |
| Test Records | 47,159 |

### 📊 Confusion Matrix

| Actual / Predicted | Phishing | Legitimate |
|---|---:|---:|
| 🔴 Phishing | 19,986 | 203 |
| 🟢 Legitimate | 29 | 26,941 |

*Note: These results represent performance on the held-out test dataset.*

---

## 🏗️ Project Architecture

```text
                 👤 USER
                   |
                   v
            🌐 WEB INTERFACE
              HTML / CSS / JS
                   |
                   v
             ⚙️ FLASK BACKEND
                   |
                   v
           🔍 FEATURE EXTRACTION
                   |
                   v
            🌳 RANDOM FOREST
                   |
                   v
              📊 PREDICTION
                   |
                   v
            🖥️ DISPLAY RESULT
```

---

## 📁 Project Structure

```text
phishing url(internship)/
│
├── 📂 dataset/
│   └── PhiUSIIL_Phishing_URL_Dataset.csv
│
├── 📂 frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── 📂 models/
│   ├── phishing_model.pkl
│   └── phishing_model_backup.pkl
│
├── 📂 notebooks/
│   └── eda.ipynb
│
├── app.py
├── feature_extraction.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

## 🌐 Live Demo

🚧 **Deployment coming soon!**

The hosted application link will be added here once deployment is complete.

---

## ▶️ How It Works

1. Open the web application.
2. Enter a website URL in the input field.
3. Click the **Scan Website** button.
4. The frontend sends the URL to the Flask backend.
5. The backend extracts 11 URL features.
6. The Random Forest model analyses the extracted features.
7. The prediction is displayed on the frontend.

---

## 📸 Application Screenshots

Screenshots of the application:

![Legitimate URL Result](screenshots/legitimate.png)

![Phishing URL Result](screenshots/phishing.png)

---

## 🔮 Future Improvements

- 📊 Improve model generalisation and prediction reliability.
- 🧠 Experiment with additional machine learning algorithms.
- 🔍 Introduce more URL-based security features.
- 📈 Add detailed prediction reports.
- 🎨 Improve the user interface and dashboard.
- ☁️ Deploy the application online.
- 🛡️ Evaluate the system using independently labelled real-world URLs.

---

⭐ **If you find this project interesting, consider giving it a star!**

💙 *Built with Python, Machine Learning and curiosity.*