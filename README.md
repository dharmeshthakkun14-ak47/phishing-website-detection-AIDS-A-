# 🔐 Phishing Website Detection Using Machine Learning

A Machine Learning project that aims to identify phishing and legitimate websites by analysing their URL features.

## 📌 About the Project

Phishing is a type of cyberattack where attackers create fake websites to trick users into sharing sensitive information such as passwords, banking details and personal data.

This project focuses on detecting phishing URLs using Machine Learning algorithms. The system analyses different URL characteristics and classifies a website URL as either **Phishing** or **Legitimate**.

The current development stage focuses on dataset analysis, data preprocessing, model training and evaluation.

## 🎯 Project Objectives

- Understand phishing websites and their URL patterns.
- Analyse a labelled phishing URL dataset.
- Perform Exploratory Data Analysis (EDA).
- Identify important features for phishing detection.
- Train and compare different Machine Learning algorithms.
- Select the best-performing model for future application development.

## 📂 Dataset

**Dataset:** PhiUSIIL Phishing URL Dataset  
**Source:** UCI Machine Learning Repository  
**Total Records:** 235,795  
**Records After Duplicate Removal:** 235,370  
**Total Features:** 56  

The dataset contains URL-related information and labels that help distinguish phishing websites from legitimate websites.

### Target Labels

| Label | Classification |
|:---:|---|
| 0 | Phishing |
| 1 | Legitimate |

## 🔍 Exploratory Data Analysis

The following analysis was performed:

- Dataset structure and information analysis.
- Missing-value detection.
- Duplicate URL identification and removal.
- Analysis of phishing and legitimate URL distribution.
- URL length distribution analysis.
- Feature selection for Machine Learning.

### Dataset Visualisation

Visualisations were created using Matplotlib to understand the distribution of URL classes and URL lengths.

## ⚙️ Machine Learning

Three Machine Learning algorithms were trained and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Selected Model: Random Forest

Random Forest was selected as the current final model based on its performance during evaluation.

### Model Performance

**Accuracy: Approximately 99.78%**

Evaluation was performed using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### Confusion Matrix

| Actual / Predicted | Phishing | Legitimate |
|---|---:|---:|
| Phishing | 20,012 | 92 |
| Legitimate | 11 | 26,959 |

The model correctly classified 46,971 out of 47,074 test samples.

*Note: These results are based on the current dataset and test split. Further testing on independent real-world URLs is required.*

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Data visualisation |
| Scikit-learn | Machine Learning |
| Jupyter Notebook | Data analysis and experimentation |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
phishing-website-detection/
│
├── dataset/
│   └── PhiUSIIL_Phishing_URL_Dataset.csv
│
├── models/
│   └── phishing_model.pkl
│
├── notebooks/
│   └── eda.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚧 Development Progress

| Task | Status |
|---|---|
| Dataset collection | ✅ Completed |
| Dataset exploration | ✅ Completed |
| Missing-value analysis | ✅ Completed |
| Duplicate removal | ✅ Completed |
| Exploratory Data Analysis | ✅ Completed |
| Feature selection | ✅ Completed |
| Model training | ✅ Completed |
| Model evaluation | ✅ Completed |
| Random Forest model saving | ✅ Completed |
| Frontend development | ⏳ Pending |
| Backend development | ⏳ Pending |
| Model integration | ⏳ Pending |
| Final application testing | ⏳ Pending |

## 🔮 Future Enhancements

- Develop a user-friendly web interface.
- Build a backend using Flask.
- Allow users to enter URLs for detection.
- Extract URL features automatically.
- Integrate the trained Random Forest model.
- Display prediction results through the web interface.
- Test the application using unseen URLs.

## 👨‍💻 Project Information

**Project Title:** Phishing Website Detection Using Machine Learning  
**Domain:** Artificial Intelligence & Machine Learning  
**Project Type:** Internship Project  
**Status:** Machine Learning Model Development Completed; Web Application in Progress.

---
*Developed as part of a Machine Learning Internship Project.*