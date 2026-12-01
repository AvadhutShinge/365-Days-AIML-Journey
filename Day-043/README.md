# Day 043 – Gaussian Mixture Model (GMM)

## Topic
Gaussian Mixture Models (Unsupervised Machine Learning)

## What is a Gaussian Mixture Model?
A Gaussian Mixture Model is a probabilistic clustering algorithm. It assumes that data is generated from a mixture of several Gaussian (normal) distributions. It assigns each data point a probability of belonging to each component, rather than making only a hard assignment.

## What this program does
1. Generates a sample dataset with three groups using Scikit-learn.
2. Standardizes the feature values using StandardScaler.
3. Trains a GaussianMixture model with three components.
4. Predicts cluster labels and membership probabilities.
5. Prints model convergence, iteration count, AIC, BIC, and cluster counts.
6. Visualizes the predicted clusters using Matplotlib.

## Key concepts
- **Gaussian distribution:** A bell-shaped probability distribution described by its mean and variance.
- **Mixture model:** A combination of multiple probability distributions.
- **Component:** One Gaussian distribution in the mixture.
- **Soft clustering:** Each point receives a probability of belonging to every component.
- **AIC and BIC:** Model-selection scores; lower values generally indicate a better trade-off between fit and model complexity when comparing models on the same dataset.

## Requirements
- Python 3
- scikit-learn
- numpy
- matplotlib

## Install libraries
```bash
python -m pip install scikit-learn numpy matplotlib
```

## Run
```bash
python gaussian_mixture_model.py
```

## GMM vs K-Means
- K-Means assigns each point to one cluster using distance from cluster centers.
- GMM models clusters as probability distributions and provides membership probabilities.
- GMM can model clusters with different shapes and orientations, depending on the covariance type.

## Note
The sample dataset is generated for learning purposes. Cluster IDs are arbitrary labels and do not represent real class names.
