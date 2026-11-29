"""
Day 041: Hierarchical Clustering
Agglomerative clustering on the Iris dataset.
"""

import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering
from sklearn.datasets import load_iris
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def main():
    # 1. Load the Iris dataset
    iris = load_iris()
    X = iris.data

    # 2. Scale the features
    X_scaled = StandardScaler().fit_transform(X)

    # 3. Build a hierarchical linkage matrix for the dendrogram
    linkage_matrix = linkage(X_scaled, method="ward")

    plt.figure(figsize=(12, 6))
    dendrogram(linkage_matrix, truncate_mode="lastp", p=30)
    plt.title("Hierarchical Clustering Dendrogram (Iris Dataset)")
    plt.xlabel("Data points / merged clusters")
    plt.ylabel("Distance")
    plt.tight_layout()
    plt.show()

    # 4. Try different numbers of clusters
    print("Agglomerative Hierarchical Clustering")
    print("-" * 45)
    for n_clusters in range(2, 7):
        model = AgglomerativeClustering(
            n_clusters=n_clusters,
            linkage="ward"
        )
        labels = model.fit_predict(X_scaled)
        score = silhouette_score(X_scaled, labels)
        print(
            f"Clusters = {n_clusters}: "
            f"silhouette score = {score:.3f}"
        )

    # 5. Fit the final model with three clusters
    final_model = AgglomerativeClustering(
        n_clusters=3,
        linkage="ward"
    )
    cluster_labels = final_model.fit_predict(X_scaled)

    print("\nCluster counts:")
    for cluster_id in sorted(set(cluster_labels)):
        count = (cluster_labels == cluster_id).sum()
        print(f"Cluster {cluster_id}: {count} samples")

    # 6. Plot clusters using the first two original features
    plt.figure(figsize=(8, 5))
    scatter = plt.scatter(
        X_scaled[:, 0],
        X_scaled[:, 1],
        c=cluster_labels,
        cmap="viridis",
        s=50,
        alpha=0.8
    )
    plt.title("Hierarchical Clustering of Iris (3 Clusters)")
    plt.xlabel("Standardized sepal length")
    plt.ylabel("Standardized sepal width")
    plt.colorbar(scatter, label="Cluster")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
