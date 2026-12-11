
from sklearn.cluster import KMeans

# Study hours of eight students
hours = [[1], [2], [2], [3], [9], [10], [11], [12]]

# Create K-Means model
model = KMeans(n_clusters=2, random_state=42, n_init=10)

# Train the model
model.fit(hours)

# Display groups
for i in range(len(hours)):
    print("Study hours:", hours[i][0],
          "Group:", model.labels_[i])

# Display cluster centres
print("Cluster centres:", model.cluster_centers_)
