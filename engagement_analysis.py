import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv("youtube_trending_cleaned.csv")

# 🔍 Check available columns
print("Available columns:", df.columns.tolist())

# ✅ Normalize missing columns
expected_cols = ["likes", "views", "comment_count"]
for col in expected_cols:
    if col not in df.columns:
        print(f"⚠️ Column '{col}' not found in dataset.")
        df[col] = 0  # You can also raise an error or skip this metric

# ✅ Calculate engagement metrics
df["like_ratio"] = df["likes"] / df["views"].replace(0, 1)  # avoid division by zero
df["comment_ratio"] = df["comment_count"] / df["views"].replace(0, 1)

# ✅ Plot: Like Ratio Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["like_ratio"], bins=30, kde=True, color="skyblue")
plt.title("Like-to-View Ratio Distribution")
plt.xlabel("Like Ratio")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ✅ Plot: Comment Ratio Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["comment_ratio"], bins=30, kde=True, color="orange")
plt.title("Comment-to-View Ratio Distribution")
plt.xlabel("Comment Ratio")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# ✅ Save the dataset with new columns (optional)
df.to_csv("youtube_trending_engagement.csv", index=False)
