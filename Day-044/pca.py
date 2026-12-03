"""
Day 44: Principal Component Analysis (PCA)
Reduce the Wine dataset from 13 features to 2 principal components.
"""

import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# 1. Load the dataset
wine = load_wine()
X = wine.data
y = wine.target

print("Original dataset shape:", X.shape)

# 2. Standardize features because they have different scales
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Reduce 13 features to 2 principal components
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print("Reduced dataset shape:", X_pca.shape)
print("Explained variance ratio:", pca.explained_variance_ratio_)
print(
    "Total variance retained:",
    round(pca.explained_variance_ratio_.sum() * 100, 2),
    "%"
)

# 4. Visualize the two-dimensional data
plt.figure(figsize=(8, 6))

for class_id, class_name in enumerate(wine.target_names):
    plt.scatter(
        X_pca[y == class_id, 0],
        X_pca[y == class_id, 1],
        label=class_name,
        alpha=0.7
    )

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA: Wine Dataset (13 features to 2 components)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
