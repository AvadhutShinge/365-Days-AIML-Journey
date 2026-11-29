# Day 041 – Hierarchical Clustering

## Topic
Hierarchical Clustering (Unsupervised Machine Learning)

## What is Hierarchical Clustering?
Hierarchical clustering is an unsupervised learning method that groups similar data points. In agglomerative clustering, every data point starts in its own cluster. The closest clusters are repeatedly merged until the required number of clusters is reached.

## What this program does
1. Loads the Iris dataset from Scikit-learn.
2. Standardizes the four input features.
3. Creates a Ward-linkage dendrogram to show how clusters are merged.
4. Trains AgglomerativeClustering models with 2 to 6 clusters.
5. Prints silhouette scores to compare the clusterings.
6. Fits a final model with 3 clusters and visualizes the results.

## Requirements
- Python 3
- scikit-learn
- scipy
- matplotlib
- numpy

## Install libraries
```bash
python -m pip install scikit-learn scipy matplotlib numpy
```

## Run
```bash
python hierarchical_clustering.py
```

## Key concepts
- **Agglomerative clustering:** starts with one cluster per data point and merges clusters step by step.
- **Dendrogram:** a tree-like diagram showing the order and distance at which clusters are merged.
- **Ward linkage:** merges clusters in a way that aims to minimize the increase in within-cluster variance.
- **Silhouette score:** measures how well-separated the resulting clusters are. A higher score generally indicates better-defined clusters.

## Important note
The model does not use the Iris species labels to form clusters. Cluster IDs are group labels and do not directly correspond to flower species.
