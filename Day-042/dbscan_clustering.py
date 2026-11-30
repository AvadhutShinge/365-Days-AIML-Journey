"""
Day 042: DBSCAN Clustering
Density-Based Spatial Clustering of Applications with Noise.
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler


def main():
    # 1. Create a sample dataset with two moon-shaped groups and some noise
    X, _ = make_moons(n_samples=300, noise=0.08, random_state=42)

    # 2. Scale the features
    X_scaled = StandardScaler().fit_transform(X)

    # 3. Apply DBSCAN
    model = DBSCAN(eps=0.25, min_samples=5)
    labels = model.fit_predict(X_scaled)

    # DBSCAN assigns -1 to points identified as noise/outliers
    unique_labels = sorted(set(labels))
    n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
    n_noise = int(np.sum(labels == -1))

    print("DBSCAN Clustering Results")
    print("-" * 35)
    print(f"Number of clusters: {n_clusters}")
    print(f"Number of noise points: {n_noise}")

    for cluster_id in unique_labels:
        count = int(np.sum(labels == cluster_id))
        name = "Noise (-1)" if cluster_id == -1 else f"Cluster {cluster_id}"
        print(f"{name}: {count} points")

    # 4. Visualize clusters; noise points are shown in black
    plt.figure(figsize=(9, 6))
    for cluster_id in unique_labels:
        mask = labels == cluster_id
        if cluster_id == -1:
            plt.scatter(
                X_scaled[mask, 0], X_scaled[mask, 1],
                c="black", marker="x", label="Noise"
            )
        else:
            plt.scatter(
                X_scaled[mask, 0], X_scaled[mask, 1],
                label=f"Cluster {cluster_id}"
            )

    plt.title("DBSCAN Clustering on Make Moons Dataset")
    plt.xlabel("Feature 1 (scaled)")
    plt.ylabel("Feature 2 (scaled)")
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
