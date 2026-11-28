"""
Day 040: K-Means Clustering
Unsupervised learning example using the Iris dataset.
"""

import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def main():
    # 1. Load the Iris dataset
    iris = load_iris()
    X = iris.data

    # 2. Scale features so every measurement contributes fairly
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 3. Compare different values of K
    print("K-Means clustering on the Iris dataset")
    print("-" * 45)
    for k in range(2, 7):
        model = KMeans(n_clusters=k, random_state=42, n_init=10)
        cluster_labels = model.fit_predict(X_scaled)
        score = silhouette_score(X_scaled, cluster_labels)
        print(f"K = {k}: silhouette score = {score:.3f}")

    # 4. Train the final model with 3 clusters
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)

    print("\nCluster counts:")
    for cluster_id, count in enumerate(
        __import__("numpy").bincount(clusters)
    ):
        print(f"Cluster {cluster_id}: {count} samples")

    # 5. Reduce the four features to two dimensions for visualization
    pca = PCA(n_components=2)
    X_2d = pca.fit_transform(X_scaled)
    centers_2d = pca.transform(kmeans.cluster_centers_)

    plt.figure(figsize=(8, 5))
    scatter = plt.scatter(
        X_2d[:, 0],
        X_2d[:, 1],
        c=clusters,
        cmap="viridis",
        s=50,
        alpha=0.8,
    )
    plt.scatter(
        centers_2d[:, 0],
        centers_2d[:, 1],
        c="red",
        marker="X",
        s=200,
        label="Cluster centers",
    )
    plt.title("K-Means Clustering of Iris Dataset (K = 3)")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.legend()
    plt.colorbar(scatter, label="Cluster")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
