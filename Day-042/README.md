# Day 042 – DBSCAN Clustering

## Topic
DBSCAN (Density-Based Spatial Clustering of Applications with Noise)

## What is DBSCAN?
DBSCAN is an unsupervised machine learning algorithm that groups data points that are close together in dense regions. It can also identify points that do not belong to any cluster as noise or outliers.

## What this program does
1. Creates a sample two-moons dataset using Scikit-learn.
2. Scales the feature values using StandardScaler.
3. Applies DBSCAN with `eps=0.25` and `min_samples=5`.
4. Prints the number of clusters and noise points.
5. Displays the clusters and marks noise points separately.

## Important parameters
- **eps (Epsilon):** The maximum distance between two points for them to be considered neighbors.
- **min_samples:** The minimum number of points needed in an epsilon-neighborhood for a point to be considered a core point.

## Important concepts
- **Core point:** A point with at least `min_samples` points in its epsilon-neighborhood (including itself).
- **Border point:** A point that is near a core point but does not itself have enough neighbors to be a core point.
- **Noise point:** A point that is neither a core point nor reachable from a core point. DBSCAN labels it as `-1`.
- **Density-based clustering:** Forms clusters from connected dense regions instead of requiring a predefined number of clusters.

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
python dbscan_clustering.py
```

## Note
Feature scaling is important because DBSCAN uses distances to find neighboring points. The `eps` value may need adjustment for a different dataset.
