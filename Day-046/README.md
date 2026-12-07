# Day 046 - Quadratic Discriminant Analysis (QDA)

## Objective
Practice the Quadratic Discriminant Analysis (QDA) algorithm using Python and the Iris dataset.

## What is QDA?
Quadratic Discriminant Analysis is a supervised machine learning algorithm used for classification. It models each class with its own covariance matrix, so it can create curved (quadratic) decision boundaries.

## Dataset
This project uses the built-in Iris dataset from scikit-learn to classify flowers into:
- Setosa
- Versicolor
- Virginica

## Libraries Used
- NumPy
- Matplotlib
- scikit-learn

## Steps
1. Load the Iris dataset.
2. Split the data into training and testing sets.
3. Train the QDA model.
4. Predict flower classes for test data.
5. Evaluate the model using accuracy, confusion matrix, and classification report.
6. Plot a 2D decision-boundary visualization.

## Installation
```bash
pip install numpy matplotlib scikit-learn
```

## Run
```bash
python qda.py
```

## QDA vs LDA
- LDA assumes all classes share the same covariance matrix and usually creates linear decision boundaries.
- QDA allows each class to have its own covariance matrix and can create quadratic decision boundaries.

## Learning Outcome
Learned how to train and evaluate a QDA classification model using scikit-learn.
