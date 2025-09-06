# news_fetcher.py
import feedparser
from typing import List, Dict
import datetime

def fetch_from_google_news_rss(query: str, max_items: int = 5) -> List[Dict]:
    # google news rss: https://news.google.com/rss/search?q=YOUR+QUERY
    q = query.replace(" ", "+")
    url = f"https://news.google.com/rss/search?q={q}"
    feed = feedparser.parse(url)
    items = []
    for entry in feed.entries[:max_items]:
        items.append({
            "title": entry.get("title"),
            "link": entry.get("link"),
            "published": entry.get("published"),
            "summary": entry.get("summary") or "",
        })
    return items

if __name__ == "__main__":
    print(fetch_from_google_news_rss("latest drone news", 3))
