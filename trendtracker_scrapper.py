from googleapiclient.discovery import build
from dotenv import load_dotenv
import os
import pandas as pd
import re
import emoji

# Load API key
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

def scrape_youtube_trending():
    youtube = build("youtube", "v3", developerKey=API_KEY)

    response = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode="IN",
        maxResults=50
    ).execute()

    videos = []
    for item in response["items"]:
        title = item["snippet"]["title"]
        videos.append({
            "video_id": item["id"],
            "title": title,
            "channel": item["snippet"]["channelTitle"],
            "published_at": item["snippet"]["publishedAt"],
            "description": item["snippet"].get("description", ""),
            "tags": item["snippet"].get("tags", []),
            "views": item["statistics"].get("viewCount", 0),
            "likes": item["statistics"].get("likeCount", 0),
            "comments": item["statistics"].get("commentCount", 0),
            "clean_title": re.sub(r'[^\w\s]', '', title).lower(),
            "hashtags": " ".join(re.findall(r"#\w+", title)),
            "emojis": "".join(c for c in title if c in emoji.EMOJI_DATA)
        })

    df = pd.DataFrame(videos)
    df.to_csv("youtube_trending_cleaned.csv", index=False)
    print("✅ Updated youtube_trending_cleaned.csv")

# Run once
if __name__ == "__main__":
    scrape_youtube_trending()
