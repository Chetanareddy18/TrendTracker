# trendtracker.py

import os
import subprocess

# Step 1: Preprocess the dataset
print("🔄 Preprocessing trending data...")
subprocess.run(["python", "preprocess_trending.py"])

# Step 2: Analyze keywords (bar chart + word cloud)
print("🔍 Analyzing keywords...")
subprocess.run(["python", "analyze_keywords.py"])

# Step 3: Time-based analysis
print("⏰ Performing time analysis...")
subprocess.run(["python", "time_analysis.py"])

# Step 4: Engagement metrics (like/view/comment ratio)
print("📊 Analyzing engagement metrics...")
subprocess.run(["python", "engagement_analysis.py"])

# Step 5: Topic modeling (KMeans + TF-IDF)
print("🧠 Running topic modeling...")
subprocess.run(["python", "topic_modeling_kmeans.py"])

print("\n✅ All tasks completed successfully!")
