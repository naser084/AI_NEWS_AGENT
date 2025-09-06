# import os
# import streamlit as st
# import feedparser
# import google.generativeai as genai
# import json

# # ============ CONFIG ============ #
# st.set_page_config(page_title="AI News Agent with Gemini", layout="wide")
# st.title("📰 AI News Agent (Gemini Powered)")

# from dotenv import load_dotenv
# load_dotenv()  # Load variables from .env

# import os
# import google.generativeai as genai

# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# # Load Gemini key
# GEMINI_KEY = os.getenv("GEMINI_API_KEY")
# if not GEMINI_KEY:
#     st.error("⚠️ Please set GEMINI_API_KEY in your environment or .env file.")
# else:
#     genai.configure(api_key=GEMINI_KEY)

# # Gemini model
# model = genai.GenerativeModel("gemini-1.5-flash")

# # ============ FUNCTIONS ============ #
# def fetch_from_google_news_rss(query: str, max_items: int = 5):
#     """Fetch articles from Google News RSS"""
#     q = query.replace(" ", "+")
#     url = f"https://news.google.com/rss/search?q={q}"
#     feed = feedparser.parse(url)
#     items = []
#     for entry in feed.entries[:max_items]:
#         items.append({
#             "title": entry.get("title"),
#             "link": entry.get("link"),
#             "published": entry.get("published"),
#             "snippet": entry.get("summary", "")
#         })
#     return items

# def summarize_article(title: str, snippet: str):
#     """Summarize article using Gemini"""
#     prompt = f"""
#     You are an assistant that reads a news snippet and produces:
#     1) A concise 2-paragraph summary (2–3 sentences each).
#     2) 5 suggested hashtags (comma-separated).
#     3) 3 trending keywords.

#     Title: {title}
#     Snippet: {snippet}

#     Respond as JSON with keys: summary, hashtags, keywords.
#     """
#     try:
#         resp = model.generate_content(prompt)
#         text = resp.text.strip()
#         out = json.loads(text)  # Try parse JSON
#     except Exception:
#         out = {"summary": text if 'text' in locals() else snippet, "hashtags": "", "keywords": ""}
#     return out

# def make_caption(title: str, summary: str, hashtags: str, link: str) -> str:
#     """Format post caption"""
#     hook = title
#     short = summary.split("\n")[0] if "\n" in summary else (summary[:180] + "...")
#     caption = f"{hook}\n\n{short}\n\n{hashtags}\n\nRead more: {link}\n\n#ReadNow"
#     return caption

# # ============ STREAMLIT UI ============ #
# with st.sidebar:
#     st.header("⚙️ Settings")
#     query = st.text_input("Search keywords", value="latest drone news")
#     max_items = st.slider("Articles per run", 1, 10, 3)
#     run_now = st.button("Run Now")

# if run_now:
#     st.info(f"🔎 Searching for: {query}")
#     items = fetch_from_google_news_rss(query, max_items)

#     if not items:
#         st.warning("No articles found.")
#     else:
#         for i, item in enumerate(items):
#             st.markdown("---")
#             st.subheader(f"{i+1}. {item['title']}")
#             st.write("📅 Published:", item.get("published"))
#             st.write("🔗 [Read Full Article](" + item['link'] + ")")

#             result = summarize_article(item['title'], item['snippet'])
#             ai_summary = result.get("summary", "")
#             hashtags = result.get("hashtags", "")

#             st.markdown("**📝 AI Summary**")
#             st.write(ai_summary)
#             st.markdown("**#️⃣ Suggested Hashtags**")
#             st.write(hashtags)

#             caption = make_caption(item['title'], ai_summary, hashtags, item['link'])
#             st.markdown("**📢 Social Caption**")
#             st.code(caption, language=None)

# st.markdown("---")
# st.success("✅ Done! Use this caption for LinkedIn/Twitter/Buffer etc.")



import os
import json
import streamlit as st
import feedparser
import google.generativeai as genai
from dotenv import load_dotenv

# ============ CONFIG ============ #
st.set_page_config(page_title="AI News Agent with Gemini", page_icon="📰", layout="wide")
st.title("📰 AI News Agent (Gemini Powered)")

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Check Gemini key
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    st.error("⚠️ Please set GEMINI_API_KEY in your environment or .env file.")
else:
    genai.configure(api_key=GEMINI_KEY)

# Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

# ============ FUNCTIONS ============ #
def fetch_from_google_news_rss(query: str, max_items: int = 5):
    """Fetch articles from Google News RSS"""
    q = query.replace(" ", "+")
    url = f"https://news.google.com/rss/search?q={q}"
    feed = feedparser.parse(url)
    items = []
    for entry in feed.entries[:max_items]:
        items.append({
            "title": entry.get("title"),
            "link": entry.get("link"),
            "published": entry.get("published"),
            "snippet": entry.get("summary", "")
        })
    return items

def summarize_article(title: str, snippet: str):
    """Summarize article using Gemini"""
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
        out = json.loads(text)  # Try parse JSON
    except Exception:
        out = {"summary": text if 'text' in locals() else snippet, "hashtags": "", "keywords": ""}
    return out

def make_caption(title: str, summary: str, hashtags: str, link: str) -> str:
    """Format post caption"""
    hook = title
    short = summary.split("\n")[0] if "\n" in summary else (summary[:180] + "...")
    caption = f"{hook}\n\n{short}\n\n{hashtags}\n\nRead more: {link}\n\n#ReadNow"
    return caption

# ============ SIDEBAR ============ #
with st.sidebar:
    st.header("⚙️ Settings")
    query = st.text_input("🔍 Search keywords", value="latest drone news")
    max_items = st.slider("📰 Articles per run", 1, 10, 3)
    run_now = st.button("🚀 Run Now")

    st.markdown("---")
    st.subheader("📌 How It Works")
    st.info("""
    1. Fetches news from Google News RSS  
    2. Summarizes with **Gemini AI**  
    3. Generates hashtags & keywords  
    4. Builds social-media captions  
    """)

    st.markdown("---")
    st.subheader("🎨 About This App")
    st.write("""
    Built with **Python + Streamlit + Gemini API**  
    Internship Task: AI News Agent  
    Developer: *Mohd Naser*
    """)

    st.markdown("---")
    st.subheader("⚡ Tips")
    st.success("""
    - Try queries like: *AI news*, *drone technology*, *climate change*  
    - Adjust number of articles with the slider  
    - Copy captions directly for LinkedIn/Twitter
    """)

# ============ MAIN CONTENT ============ #
if run_now:
    st.info(f"🔎 Searching for: **{query}**")
    items = fetch_from_google_news_rss(query, max_items)

    if not items:
        st.warning("⚠️ No articles found. Try another keyword.")
    else:
        for i, item in enumerate(items):
            st.markdown("---")
            st.subheader(f"{i+1}. {item['title']}")
            st.write("📅 Published:", item.get("published", "N/A"))
            st.write("🔗 [Read Full Article](" + item['link'] + ")")

            result = summarize_article(item['title'], item['snippet'])
            ai_summary = result.get("summary", "")
            hashtags = result.get("hashtags", "")

            st.markdown("**📝 AI Summary**")
            st.write(ai_summary)
            st.markdown("**#️⃣ Suggested Hashtags**")
            st.write(hashtags)

            caption = make_caption(item['title'], ai_summary, hashtags, item['link'])
            st.markdown("**📢 Social Caption**")
            st.code(caption, language=None)

st.markdown("---")
st.success("✅ Done! Captions are ready to use 🚀")
