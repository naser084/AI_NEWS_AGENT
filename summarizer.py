# summarizer.py (Gemini version)
import os
import json
import google.generativeai as genai
from typing import Dict, List

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def summarize_article(title: str, snippet: str) -> Dict:
    prompt = f"""
    You are an assistant that reads a news snippet and produces:
    1) A concise 2-paragraph summary (2–3 sentences each).
    2) 5 suggested hashtags (comma-separated).
    3) 3 trending keywords.

    Title: {title}
    Snippet: {snippet}

    Respond as JSON with keys: summary, hashtags, keywords.
    """
    try:
        resp = model.generate_content(prompt)
        text = resp.text.strip()

        # Try parse JSON
        out = json.loads(text)
    except Exception:
        out = {"summary": text if 'text' in locals() else snippet, "hashtags": "", "keywords": ""}
    return out

def batch_summarize(items: List[Dict]) -> List[Dict]:
    results = []
    for it in items:
        s = summarize_article(it["title"], it.get("snippet",""))
        results.append({**it, **s})
    return results
