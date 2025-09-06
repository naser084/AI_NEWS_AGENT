# formatter.py
def make_caption(title: str, summary: str, hashtags: str, link: str) -> str:
    # build: Hook line, 1-line summary, hashtags, CTA, link
    hook = title
    short = summary.split("\n")[0] if "\n" in summary else (summary[:180] + "...")
    caption = f"{hook}\n\n{short}\n\n{hashtags}\n\nRead more: {link}\n\n#ReadNow"
    return caption
