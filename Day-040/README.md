# Day 040 – K-Means Clustering

## Topic
K-Means Clustering (Unsupervised Machine Learning)

## What is K-Means?
K-Means is an unsupervised machine learning algorithm. It groups similar data points into a chosen number of clusters (K).

## What this program does
1. Loads the Iris dataset from Scikit-learn.
2. Scales the four input features using StandardScaler.
3. Tries different K values from 2 to 6 and prints their silhouette scores.
4. Trains a final K-Means model with 3 clusters.
5. Uses PCA to reduce the data to two dimensions and plots the clusters and their centers.

## Requirements
- Python 3
- scikit-learn
- matplotlib
- numpy

## Install libraries
```bash
python -m pip install scikit-learn matplotlib numpy
```

## Run
```bash
python kmeans_clustering.py
```

## Important note
K-Means does not use the Iris species labels while creating clusters. The cluster numbers are group IDs, not the original flower names. PCA is used only to display the four-dimensional data in a two-dimensional graph.

## Key learning
- Unsupervised learning
- Clustering
- Feature scaling
- Silhouette score
- Principal Component Analysis (PCA) for visualization
