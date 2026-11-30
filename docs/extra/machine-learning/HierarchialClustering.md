---

id: hierarchical-clustering  
title: Hierarchical Clustering Algorithm  
sidebar_label: Hierarchical Clustering  
description: "Hierarchical clustering is a method of grouping similar data points into clusters based on their relative distances, creating a hierarchy that can be visualized as a dendrogram."  
tags: [Machine Learning, Clustering]

---

# Hierarchical Clustering Algorithm

Hierarchical clustering is a method of grouping similar data points into clusters based on their relative distances from each other. Unlike flat clustering techniques such as k-means, hierarchical clustering does not require a pre-specified number of clusters. Instead, it creates a hierarchy of clusters that can be visualized as a dendrogram, showing the hierarchical relationship between clusters.

## Video Explanation

<LiteYouTubeEmbed
  id="YH0r47m0kFM"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Agglomerative Hierarchical Clustering Single link Complete link Clustering by Dr. Mahesh Huddar"
  lazyLoad={true}
  webp
/>

---

## Table of Contents
- [Introduction](#introduction)
- [How It Works](#how-it-works)
- [Types of Hierarchical Clustering](#types-of-hierarchical-clustering)
- [Linkage Methods](#linkage-methods)
- [Benefits and Use Cases](#benefits-and-use-cases)
- [Implementation](#implementation)

---

## Introduction

Hierarchical clustering is an unsupervised machine learning algorithm that builds a multi-level hierarchy of clusters. This hierarchical structure allows users to choose their desired number of clusters based on the level of detail they need. Hierarchical clustering is often applied in:
- **Biology:** for phylogenetic tree construction to show relationships among species.
- **Social Sciences and Psychology:** to cluster people based on survey data or behavioral patterns.
- **Marketing:** to segment customers based on their purchasing behavior.
- **Text Analysis:** to group similar documents or articles together.

Unlike methods like k-means clustering, hierarchical clustering does not require users to specify the number of clusters in advance. Instead, clusters are determined based on distances between data points and merge or split until a single cluster or the desired cluster number is achieved.

---

## How It Works

Hierarchical clustering uses a distance metric to calculate the similarity between points or clusters. In the **agglomerative approach** (bottom-up):
1. Each data point begins as its own cluster.
2. Calculate the distance between each pair of clusters using a chosen linkage criterion.
3. Merge the two closest clusters.
4. Repeat steps 2-3 until only one cluster remains or a specified number of clusters is reached.

In the **divisive approach** (top-down):
1. All data points start in one large cluster.
2. This cluster is split into smaller clusters recursively until each data point is its own cluster or a predefined threshold is met.

The results can be visualized with a **dendrogram**, a tree-like diagram showing the order and level of merges or splits.

---

## Types of Hierarchical Clustering

### Agglomerative (Bottom-Up)
In the agglomerative approach, each data point is initially its own cluster, and clusters are iteratively merged based on similarity. This approach is more common due to its intuitive nature and ease of implementation.

### Divisive (Top-Down)
The divisive approach begins with a single cluster containing all data points and recursively splits it. Although less commonly used, it can be more effective in some cases, particularly for datasets with natural group separations.

---

## Linkage Methods

The linkage method determines how the distance between clusters is calculated when they are merged or split. Common linkage methods include:

- **Single Linkage:** The distance between two clusters is defined as the minimum distance between any two points in the two clusters. This often results in "chain-like" clusters.
  
- **Complete Linkage:** The distance between two clusters is defined as the maximum distance between any two points in the two clusters, leading to compact clusters.
  
- **Average Linkage:** The distance between two clusters is defined as the average distance between all pairs of points in the two clusters.
  
- **Ward’s Method:** This linkage minimizes the total variance within clusters. It is often preferred when clusters are expected to be roughly spherical.

Each linkage method produces different cluster shapes, and the choice of linkage can significantly affect the final clustering outcome.

---

## Benefits and Use Cases

### Benefits
1. **Flexibility:** Hierarchical clustering can produce a range of cluster sizes and numbers, allowing for detailed exploration of data structure.
2. **Visualization:** The dendrogram provides a clear, visual representation of how clusters relate at different levels, which is useful for understanding the data's structure.
3. **No Need to Predefine Cluster Count:** Hierarchical clustering does not require the user to specify the number of clusters in advance, which is often a requirement in methods like k-means.

### Use Cases
- **Biological Data Analysis:** Constructing phylogenetic trees or understanding genetic similarity between species.
- **Market Segmentation:** Grouping customers by purchasing patterns or demographics.
- **Document Classification:** Organizing large collections of text data into meaningful categories.
- **Image Segmentation:** Grouping pixels or image features for applications in computer vision.

---

## Implementation

### Dependencies
Ensure you have the following libraries installed:
```bash
pip install numpy scipy matplotlib
```

#### Python Implementation 

The example uses **Euclidean distance** and **single linkage**. `pdist` computes the condensed pairwise Euclidean distances, and `linkage` repeatedly merges the two clusters with the smallest single-link distance (the minimum distance between their members). The threshold is a distance cut through the resulting hierarchy.

#### Original worked example

Each row below is one 2D point. There are seven points, so a complete agglomerative tree has six merges. Some candidate distances are tied; the sorted merge heights are stable even if an implementation chooses a different order for tied merges.

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, fcluster, linkage
from scipy.spatial.distance import pdist

# Sample data (2D points)
data = np.array([
    [1, 2],
    [2, 3],
    [3, 4],
    [5, 6],
    [8, 8],
    [7, 7],
    [8, 9]
])

# Step 1: Compute condensed pairwise Euclidean distances.
distance_matrix = pdist(data, metric="euclidean")

# Step 2: Build the hierarchy with single linkage.
Z = linkage(distance_matrix, method="single")

# The six merge heights show how far apart the joined clusters were.
merge_distances = sorted(round(float(distance), 3) for distance in Z[:, 2])
print("Sorted merge distances:", merge_distances)

# A cut at 2.5 is below the final merge at about 2.828.
threshold = 2.5
cluster_ids = fcluster(Z, t=threshold, criterion="distance")
clusters = {}
for point_number, cluster_id in enumerate(cluster_ids, start=1):
    clusters.setdefault(int(cluster_id), []).append(point_number)

print(f"Clusters at threshold {threshold}:")
for points in sorted(clusters.values(), key=lambda group: group[0]):
    print(f"Points {points}")

# Visualize the same hierarchy and threshold-based assignments.
plt.figure(figsize=(10, 7))
dendrogram(Z, labels=[f"Point {i + 1}" for i in range(len(data))])
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

# Optional: Scatter plot of the clustered data
plt.figure(figsize=(8, 5))
plt.scatter(data[:, 0], data[:, 1], c=cluster_ids, cmap='rainbow', s=100)
plt.title("Hierarchical Clustering - Clustered Data Points")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
```

Expected output:

```text
Sorted merge distances: [1.0, 1.414, 1.414, 1.414, 2.236, 2.828]
Clusters at threshold 2.5:
Points [1, 2, 3]
Points [4, 5, 6, 7]
```

For example, Points 5 and 7 are one unit apart and merge first. Point 6 is √2 from that cluster, and Point 4 is √5 from Point 6. On the other side, Points 1 and 2 are √2 apart, then Point 3 joins their cluster at the same height. The two larger groups finally connect at √8 ≈ 2.828, so a cut at 2.5 leaves the two clusters shown above.

#### Boundary example: two observations at the cut distance

Two observations are the smallest input for a linkage merge. Their only Euclidean distance is 3. At 2.99 the cut is below the merge and leaves two singletons; at exactly 3 the merge is included by SciPy's distance criterion.

```python
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import pdist

data = np.array([[0.0], [3.0]])
distances = pdist(data, metric="euclidean")
tree = linkage(distances, method="single")

def groups_at(threshold):
    labels = fcluster(tree, t=threshold, criterion="distance")
    groups = {}
    for point_number, label in enumerate(labels, start=1):
        groups.setdefault(int(label), []).append(point_number)
    return sorted(groups.values(), key=lambda group: group[0])

print("Pairwise distance:", round(float(distances[0]), 1))
print("Merge distance:", round(float(tree[0, 2]), 1))
print("Clusters at threshold 2.99:", groups_at(2.99))
print("Clusters at threshold 3.0:", groups_at(3.0))
```

Expected output:

```text
Pairwise distance: 3.0
Merge distance: 3.0
Clusters at threshold 2.99: [[1], [2]]
Clusters at threshold 3.0: [[1, 2]]
```


