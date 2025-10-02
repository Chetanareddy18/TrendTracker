import pandas as pd
import re
import emoji
import nltk
from nltk.corpus import stopwords
from datetime import datetime
import nltk
nltk.download('stopwords')

# Load stopwords
stop_words = set(stopwords.words('english'))

# Load your scraped CSV
df = pd.read_csv("youtube_trending.csv")

# --- Clean & preprocess ---

def clean_text(text):
    if pd.isnull(text):
        return ""
    # Lowercase
    text = text.lower()
    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", '', text)
    # Remove punctuation and numbers
    text = re.sub(r"[^a-zA-Z\s]", '', text)
    # Remove stopwords
    words = [word for word in text.split() if word not in stop_words]
    return " ".join(words)

def extract_emojis(text):
    return ''.join(char for char in str(text) if emoji.is_emoji(char))

def extract_hashtags(text):
    return re.findall(r"#\w+", str(text))

def extract_hour(timestamp):
    try:
        return pd.to_datetime(timestamp).hour
    except:
        return None

# Apply transformations
df["clean_title"] = df["title"].apply(clean_text)
df["clean_description"] = df["description"].apply(clean_text)
df["emojis"] = df["title"].apply(extract_emojis)
df["hashtags"] = df["description"].apply(extract_hashtags)
df["publish_hour"] = df["published_at"].apply(extract_hour)

# Save to new file
df.to_csv("youtube_trending_cleaned.csv", index=False)
print("✅ Preprocessing complete. Saved to youtube_trending_cleaned.csv")
