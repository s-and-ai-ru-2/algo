import numpy as np
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster
from scipy.spatial.distance import pdist
import matplotlib.pyplot as plt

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

# Step 1: Compute the pairwise distance matrix
distance_matrix = pdist(data)

# Step 2: Perform hierarchical clustering using a specified linkage method
Z = linkage(distance_matrix, method='single')  # Options: 'single', 'complete', 'average', 'ward'

# Step 3: Visualize the clustering as a dendrogram
plt.figure(figsize=(10, 7))
dendrogram(Z, labels=[f'Point {i+1}' for i in range(len(data))])
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

# Step 4: Extract clusters by setting a threshold
threshold = 2.5  # Adjust threshold based on dataset and desired cluster separation
clusters = fcluster(Z, threshold, criterion='distance')

print("Cluster Assignments:", clusters)

# Optional: Scatter plot of clustered data
plt.figure(figsize=(8, 5))
plt.scatter(data[:, 0], data[:, 1], c=clusters, cmap='rainbow', s=100)
plt.title("Hierarchical Clustering - Clustered Data Points")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()


# --- Next Python fence ---

identical_points = np.array([[2, 5], [2, 5]])
identical_distances = pdist(identical_points)
identical_linkage = linkage(identical_distances, method='single')
identical_clusters = fcluster(identical_linkage, 0.1, criterion='distance')

print("Pairwise Distance:", identical_distances)
print("Merge Distance:", identical_linkage[0, 2])
print("Cluster Assignments:", identical_clusters)

import json as _json
print('CHECK_JSON:' + _json.dumps({'point_count': len(data), 'minimum_distance': float(distance_matrix[0]), 'worked_clusters': clusters.tolist(), 'identical_distance': float(identical_distances[0]), 'identical_merge_distance': float(identical_linkage[0, 2]), 'identical_clusters': identical_clusters.tolist()}))
