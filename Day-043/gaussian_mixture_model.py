"""
Day 043: Gaussian Mixture Model (GMM)
Soft clustering with Scikit-learn on a sample dataset.
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler


def main():
    # 1. Generate a sample dataset with three groups
    X, _ = make_blobs(
        n_samples=300,
        centers=3,
        cluster_std=[1.0, 1.5, 0.8],
        random_state=42
    )

    # 2. Standardize the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 3. Train a Gaussian Mixture Model
    gmm = GaussianMixture(
        n_components=3,
        covariance_type="full",
        random_state=42
    )
    gmm.fit(X_scaled)

    # 4. Predict cluster labels and membership probabilities
    labels = gmm.predict(X_scaled)
    probabilities = gmm.predict_proba(X_scaled)

    print("Gaussian Mixture Model Results")
    print("-" * 40)
    print(f"Number of components: {gmm.n_components}")
    print(f"Converged: {gmm.converged_}")
    print(f"Iterations: {gmm.n_iter_}")
    print(f"Model BIC: {gmm.bic(X_scaled):.2f}")
    print(f"Model AIC: {gmm.aic(X_scaled):.2f}")
    print("\nCluster counts:")
    for cluster_id in range(gmm.n_components):
        count = int(np.sum(labels == cluster_id))
        print(f"Cluster {cluster_id}: {count} points")

    print("\nFirst five membership probability rows:")
    print(np.round(probabilities[:5], 3))

    # 5. Visualize the predicted clusters
    plt.figure(figsize=(9, 6))
    scatter = plt.scatter(
        X_scaled[:, 0],
        X_scaled[:, 1],
        c=labels,
        cmap="viridis",
        s=35,
        alpha=0.8
    )
    plt.title("Gaussian Mixture Model Clustering")
    plt.xlabel("Feature 1 (standardized)")
    plt.ylabel("Feature 2 (standardized)")
    plt.colorbar(scatter, label="Predicted cluster")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
