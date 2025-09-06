# 📰 AI News Agent (Gemini + Streamlit)

**An AI-powered news agent that fetches the latest articles, summarizes them using Gemini, and generates ready-to-post social media captions with Streamlit.**

---

## 🚀 Features
- 🔎 Fetches articles from **Google News RSS**
- 📝 Summarizes content using **Gemini 1.5 Flash**
- #️⃣ Generates hashtags and trending keywords
- 📢 Creates LinkedIn/Twitter-ready captions
- 💾 Logs simulated posts into `posts_log.txt`
- ⏰ Supports daily automation with **APScheduler**
- 🎨 Interactive UI built in **Streamlit**

---

## 📂 Project Structure

ai-news-agent/
├─ app.py # Streamlit web app
├─ scheduler.py 
├─ news_fetcher.py # Fetches articles from RSS
├─ summarizer.py # Summarizes articles with Gemini
├─ formatter.py # Formats captions
├─ poster_stub.py # Simulates posting & logs outputs
├─ requirements.txt # Dependencies
├─ .env.example # Example environment variables
├─ posts_log.txt # Auto-created log of simulated posts
└─ /screenshots # UI & output screenshots