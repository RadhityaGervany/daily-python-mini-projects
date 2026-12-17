# Iris Flower Clustering Analysis

## Description

A machine learning project that applies K-Means
clustering to the Iris dataset using Python.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Features

- Load the Iris dataset
- Standardize numerical features
- Apply K-Means clustering
- Evaluate clusters using Silhouette Score
- Visualize clusters using PCA
- Export clustering results to CSV

## How to Run

1. Clone this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the program:

   ```bash
   python main.py
   ```

## Output

The output folder contains:

- iris_clustering.png
- iris_clustered_data.csv

## Learning Objectives

- Understand unsupervised learning
- Learn K-Means clustering
- Understand feature scaling
- Evaluate clustering performance
- Visualize high-dimensional data using PCA

## Cluster Evaluation

The project evaluates K-Means clustering with
different numbers of clusters, ranging from 2 to 6.

Evaluation uses the Silhouette Score to measure
how well-separated the clusters are.

The experiment generates:

- `cluster_evaluation.csv`
- `cluster_evaluation.png`

A higher Silhouette Score indicates better
cluster separation, although it does not
automatically mean the clusters are meaningful.
