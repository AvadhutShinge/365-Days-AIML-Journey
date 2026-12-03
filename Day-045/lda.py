"""
Day 45: Linear Discriminant Analysis (LDA)
LDA is a supervised technique used for dimensionality reduction and classification.
This example reduces the Wine dataset to 2 dimensions.
"""

import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the Wine dataset
wine = load_wine()
X = wine.data
y = wine.target

print("Original dataset shape:", X.shape)

# 2. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 3. Standardize features using training data only
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Create and train the LDA model
lda = LinearDiscriminantAnalysis(n_components=2)
X_train_lda = lda.fit_transform(X_train_scaled, y_train)
X_test_lda = lda.transform(X_test_scaled)

# 5. Predict the classes
y_pred = lda.predict(X_test_scaled)

print("\nReduced training data shape:", X_train_lda.shape)
print("Explained variance ratio:", lda.explained_variance_ratio_)
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print("\nClassification report:")
print(classification_report(y_test, y_pred, target_names=wine.target_names))

# 6. Visualize the training data in two LDA dimensions
plt.figure(figsize=(8, 6))

for class_id, class_name in enumerate(wine.target_names):
    plt.scatter(
        X_train_lda[y_train == class_id, 0],
        X_train_lda[y_train == class_id, 1],
        label=class_name,
        alpha=0.7
    )

plt.xlabel("Linear Discriminant 1")
plt.ylabel("Linear Discriminant 2")
plt.title("LDA: Wine Dataset")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
