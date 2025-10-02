import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load preprocessed data
df = pd.read_csv("youtube_trending_cleaned.csv")
titles = df["clean_title"].dropna()

# Vectorize the text
vectorizer = CountVectorizer(max_df=0.8, min_df=2, stop_words='english')
X = vectorizer.fit_transform(titles)

# Apply KMeans clustering
k = 5  # You can increase if needed
kmeans = KMeans(n_clusters=k, random_state=42)
kmeans.fit(X)

# Add cluster labels to dataframe
df = df.loc[titles.index]
df["cluster"] = kmeans.labels_

# Print top words per cluster
print("\n🔍 Top words per cluster:\n")
terms = vectorizer.get_feature_names_out()
order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]

for i in range(k):
    top_words = [terms[ind] for ind in order_centroids[i, :10]]
    print(f"Cluster {i}: {', '.join(top_words)}")

# Optional: Save clustered data
df.to_csv("youtube_trending_clustered.csv", index=False)
