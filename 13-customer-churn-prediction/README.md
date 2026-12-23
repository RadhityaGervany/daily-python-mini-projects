# Customer Churn Prediction

## Description

A machine learning project that predicts customer
churn using synthetic customer data and Logistic
Regression.

## Features

- Generate reproducible synthetic customer data
- Split data into training and testing sets
- Standardize numerical features
- Train a Logistic Regression classifier
- Evaluate accuracy, precision, recall, and F1-score
- Generate a confusion matrix
- Save the trained model pipeline

## Dataset

The dataset contains 1,000 synthetic customer records.

Features:

- Tenure in months
- Monthly charge
- Number of complaints
- Usage days

Target:

- 0: No churn
- 1: Churn

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python generate_data.py
python main.py
```

## Output

- evaluation.csv
- confusion_matrix.png
- churn_model.joblib

## Limitations

The dataset is synthetic and the model is intended
for educational purposes. Performance on real
customer data has not been evaluated.

## Technologies

- Python
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Joblib
