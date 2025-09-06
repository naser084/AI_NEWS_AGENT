# poster_stub.py
from typing import Dict
from datetime import datetime

LOG_FILE = "posts_log.txt"

def _log_post(platform: str, caption: str):
    """Helper function to log simulated posts to a file"""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                f"{platform.upper()} POST:\n{caption}\n{'-'*60}\n")

def post_to_linkedin(caption: str, image_url: str = None) -> Dict:
    """
    Simulate posting to LinkedIn.
    In real life, replace with LinkedIn API integration.
    """
    _log_post("linkedin", caption)
    return {"status": "ok", "platform": "linkedin", "caption": caption[:120] + "..."}

def post_to_twitter(caption: str, image_url: str = None) -> Dict:
    """
    Simulate posting to Twitter/X.
    In real life, replace with Twitter API integration.
    """
    _log_post("twitter", caption)
    return {"status": "ok", "platform": "twitter", "caption": caption[:120] + "..."}
