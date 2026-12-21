\# Phishing Website Detection Using Machine Learning



\## About the Project



This project aims to detect phishing websites using Machine Learning techniques.



Phishing websites are fake websites designed to steal sensitive information such as usernames, passwords and banking details.



The goal of this project is to build a system that analyses website URLs and predicts whether they are \*\*Phishing\*\* or \*\*Legitimate\*\*.



Currently, the project focuses on dataset analysis, preprocessing and training machine learning models.



\## Dataset



\- \*\*Dataset Name:\*\* PhiUSIIL Phishing URL Dataset

\- \*\*Source:\*\* UCI Machine Learning Repository

\- \*\*Original Records:\*\* 235,795

\- \*\*Features:\*\* 56 columns

\- \*\*Records After Removing Duplicates:\*\* 235,370

\- \*\*Target Column:\*\* `label`



\### Label Information



| Label | Meaning |

|---|---|

| 0 | Phishing |

| 1 | Legitimate |



\## Technologies Used



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- Jupyter Notebook

\- VS Code



\## Project Workflow



1\. Collected the phishing URL dataset.

2\. Loaded and explored the dataset using Pandas.

3\. Checked missing values and duplicate URLs.

4\. Removed duplicate URLs.

5\. Performed Exploratory Data Analysis (EDA).

6\. Created visualisations to understand the dataset.

7\. Selected 11 features for model training.

8\. Split the dataset into training and testing sets.

9\. Trained multiple Machine Learning algorithms.

10\. Evaluated model performance.

11\. Selected Random Forest as the current final model.



\## Machine Learning Algorithms



The following algorithms were trained and compared:



\- Logistic Regression

\- Decision Tree

\- Random Forest



\*\*Selected Model:\*\* Random Forest Classifier



\## Model Performance



The Random Forest model achieved approximately \*\*99.78% accuracy\*\* on the test dataset.



\### Confusion Matrix



| | Predicted Phishing | Predicted Legitimate |

|---|---:|---:|

| Actual Phishing | 20,012 | 92 |

| Actual Legitimate | 11 | 26,959 |



The model was evaluated using:

\- Accuracy

\- Precision

\- Recall

\- F1-score

\- Confusion Matrix



\*Note: These results are based on the current dataset and test split. Further testing on unseen, real-world URLs will be needed.\*



\## Project Structure



```text

phishing url(internship)/

│

├── dataset/

│   └── PhiUSIIL\\\_Phishing\\\_URL\\\_Dataset.csv

│

├── models/

│   └── phishing\\\_model.pkl

│

├── notebooks/

│   └── eda.ipynb

│

├── backend/

│

├── frontend/

│

├── requirements.txt

├── README.md

└── .gitignore

```



\## Current Progress



\- \[x] Dataset collection

\- \[x] Data exploration

\- \[x] Missing-value analysis

\- \[x] Duplicate removal

\- \[x] Exploratory Data Analysis

\- \[x] Feature selection

\- \[x] Model training

\- \[x] Model evaluation

\- \[x] Random Forest model saved

\- \[ ] Frontend development

\- \[ ] Backend development

\- \[ ] Frontend and backend integration

\- \[ ] Final application testing



\## Future Scope



\- Develop a user-friendly frontend.

\- Build a backend using Flask.

\- Allow users to enter website URLs.

\- Extract URL features automatically.

\- Integrate the trained Random Forest model.

\- Display phishing or legitimate predictions.



\## Author



Developed as part of a Machine Learning Internship Project.

