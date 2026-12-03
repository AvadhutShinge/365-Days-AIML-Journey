# Day 044 - Principal Component Analysis (PCA)

## Objective
Learn how to reduce the number of features in a dataset using Principal Component Analysis (PCA).

## What is PCA?
PCA is a dimensionality reduction technique used in machine learning. It transforms the original features into a smaller set of new features called **principal components**, while retaining as much of the important information (variance) as possible.

## Practical
In this program, we:
1. Load the Wine dataset from Scikit-learn (13 features).
2. Standardize the features using `StandardScaler`.
3. Apply PCA to reduce the data to 2 principal components.
4. Display the explained variance ratio and total variance retained.
5. Visualize the reduced dataset using Matplotlib.

## Libraries used
- `scikit-learn` - dataset, scaling, and PCA
- `matplotlib` - data visualization

## Installation
```bash
python -m pip install scikit-learn matplotlib
```

## Run the program
```bash
python pca.py
```

## Important terms
- **Dimensionality reduction:** Reducing the number of input features.
- **Principal component:** A new feature formed from combinations of the original features.
- **Explained variance ratio:** The proportion of the dataset's variance captured by each principal component.
- **Standardization:** Scaling features so they have a comparable mean and standard deviation.

## Expected result
The program prints the original and reduced dataset shapes and the variance retained by the two components. It then displays a scatter plot of the three wine classes in two dimensions.

## Learning outcome
I learned how PCA can simplify high-dimensional data and help visualize it in fewer dimensions.
