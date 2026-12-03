# Day 045 - Linear Discriminant Analysis (LDA)

## Objective
Understand Linear Discriminant Analysis (LDA) and use it for dimensionality reduction and classification.

## What is LDA?
Linear Discriminant Analysis (LDA) is a **supervised** machine learning technique. It finds combinations of features that best separate known classes. It can be used for dimensionality reduction and classification.

## Practical
This program uses the Wine dataset from Scikit-learn:
1. Load the dataset, which contains 13 features and 3 classes.
2. Split the data into training and testing sets.
3. Standardize the features.
4. Train LDA and reduce the training data to 2 dimensions.
5. Predict the wine classes and calculate accuracy.
6. Display a scatter plot of the reduced training data.

## Libraries used
- `scikit-learn` - dataset, preprocessing, LDA, splitting, and evaluation
- `matplotlib` - visualization

## Installation
```bash
python -m pip install scikit-learn matplotlib
```

## Run the program
```bash
python lda.py
```

## Important terms
- **Supervised learning:** Learning from data that has known labels.
- **Discriminant:** A direction that helps separate different classes.
- **Dimensionality reduction:** Representing data using fewer features.
- **Accuracy:** The proportion of predictions that are correct.

## PCA vs LDA
- PCA is unsupervised and focuses on retaining overall data variance.
- LDA is supervised and focuses on separating known classes.

## Expected result
The program prints the reduced data shape, explained variance ratio, accuracy, and classification report. It also displays a two-dimensional scatter plot of the wine classes.

## Learning outcome
I learned how LDA uses class labels to find directions that separate classes and how it can reduce dimensions while supporting classification.
