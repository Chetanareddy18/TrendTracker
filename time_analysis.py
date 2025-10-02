import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv("youtube_trending_clustered.csv")

# Convert 'published_at' to datetime
df['published_at'] = pd.to_datetime(df['published_at'], errors='coerce')

# Drop rows where 'published_at' couldn't be parsed
df = df.dropna(subset=['published_at'])

# Extract hour of publication
df['post_hour'] = df['published_at'].dt.hour

# Plot posting hour distribution per cluster
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='post_hour', hue='cluster', multiple='stack', bins=24, palette='cubehelix')
plt.title("📺 Posting Hour Distribution by Cluster")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Videos")
plt.xticks(range(0, 24))
plt.tight_layout()
plt.show()
