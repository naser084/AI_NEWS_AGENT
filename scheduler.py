# # scheduler.py
# from apscheduler.schedulers.blocking import BlockingScheduler
# from news_fetcher import fetch_from_google_news_rss
# from summarizer import batch_summarize
# from formatter import make_caption
# from poster_stub import post_to_linkedin

# def job():
#     items = fetch_from_google_news_rss("latest drone news", 3)
#     summaries = batch_summarize(items)
#     for s in summaries:
#         caption = make_caption(s["title"], s.get("summary",""), s.get("hashtags",""), s["link"])
#         # simulate or post
#         print("Simulated post:", caption[:120])

# if __name__ == "__main__":
#     sched = BlockingScheduler(timezone="Asia/Kolkata")
#     sched.add_job(job, 'cron', hour=9, minute=0)  # 9:00 AM IST daily
#     print("Scheduler started (9:00 AM IST daily). Press Ctrl+C to exit.")
#     sched.start()


# scheduler.py
from apscheduler.schedulers.blocking import BlockingScheduler
from news_fetcher import fetch_from_google_news_rss
from summarizer import batch_summarize
from formatter import make_caption
# ❌ Removed: from poster_stub import post_to_linkedin

def job():
    items = fetch_from_google_news_rss("latest drone news", 3)
    summaries = batch_summarize(items)
    for s in summaries:
        caption = make_caption(s["title"], s.get("summary",""), s.get("hashtags",""), s["link"])
        print("Simulated post:", caption[:120])

if __name__ == "__main__":
    sched = BlockingScheduler(timezone="Asia/Kolkata")
    sched.add_job(job, 'cron', hour=9, minute=0)  # 9:00 AM IST daily
    print("Scheduler started (9:00 AM IST daily). Press Ctrl+C to exit.")
    sched.start()
