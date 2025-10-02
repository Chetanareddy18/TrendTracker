import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import seaborn as sns
import emoji
import os

# Load cleaned data
df = pd.read_csv("youtube_trending_cleaned.csv")

# ---------------------------------------------
# ✅ Top Keywords from Titles
# ---------------------------------------------
if "clean_title" in df.columns:
    all_words = " ".join(df["clean_title"].dropna())
    word_freq = Counter(all_words.split())
    common_words = word_freq.most_common(15)

    # Bar Chart: Top 15 keywords
    if common_words:
        words, counts = zip(*common_words)
        plt.figure(figsize=(10, 5))
        sns.barplot(x=list(words), y=list(counts), palette="viridis")
        plt.title("Top Keywords in Trending Video Titles")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # Word Cloud
    wc = WordCloud(width=800, height=400, background_color='white').generate(all_words)
    plt.figure(figsize=(12, 6))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title("Word Cloud of Trending Video Titles")
    plt.tight_layout()
    plt.show()

    # Save word cloud image
    wc.to_file("wordcloud.png")
    print("✅ Saved word cloud to wordcloud.png")

# ---------------------------------------------
# ✅ Top Hashtags
# ---------------------------------------------
if "hashtags" in df.columns and df["hashtags"].dropna().any():
    all_hashtags = " ".join(df["hashtags"].dropna())
    hashtag_freq = Counter(all_hashtags.split())
    top_hashtags = hashtag_freq.most_common(15)

    if top_hashtags:
        hashtags, counts = zip(*top_hashtags)
        plt.figure(figsize=(10, 5))
        sns.barplot(x=list(hashtags), y=list(counts), palette="cubehelix")
        plt.title("Top Hashtags in Trending Videos")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

# ---------------------------------------------
# ✅ Top Emojis
# ---------------------------------------------
if "emojis" in df.columns and df["emojis"].dropna().any():
    all_emojis = "".join(df["emojis"].dropna())
    emoji_freq = Counter(char for char in all_emojis if emoji.is_emoji(char))
    top_emojis = emoji_freq.most_common(10)

    if top_emojis:
        emojis_, counts = zip(*top_emojis)
        plt.figure(figsize=(8, 4))
        sns.barplot(x=list(emojis_), y=list(counts), palette="rocket")
        plt.title("Top Emojis in Trending Videos")
        plt.tight_layout()
        plt.show()
