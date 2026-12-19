# Customer Segmentation Analysis

## Description

A Data Science project that analyzes customer
transaction behavior using RFM Analysis and
K-Means clustering.

## RFM Metrics

- Recency: Days since the last transaction.
- Frequency: Number of transactions.
- Monetary: Total transaction amount.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Features

- Generate synthetic transaction data
- Calculate RFM metrics
- Standardize customer features
- Perform K-Means clustering
- Evaluate clusters using Silhouette Score
- Visualize customer segments
- Export analysis results to CSV

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the dataset:

```bash
python generate_data.py
```

Run the analysis:

```bash
python main.py
```

## Output

- customer_segments.csv
- cluster_summary.csv
- segment_distribution.png
- customer_segmentation.png

## Learning Objectives

- Understand RFM analysis
- Learn customer segmentation
- Apply K-Means clustering
- Understand feature scaling
- Interpret clustering results
