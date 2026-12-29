"""Render up to nine real Instagram posts above the homepage contact section."""
from html import escape
from urllib.parse import urlsplit
import re


def instagram_feed(settings):
    if not settings.get("enabled", True):
        return ""
    username = settings.get("username", "houseofgrowth.amsterdam").strip().lstrip("@")
    cards, seen = [], set()
    for post in settings.get("posts", []):
        link = post.get("url", "").strip()
        parsed = urlsplit(link)
        src = post.get("src", "").strip()
        if (parsed.scheme != "https" or parsed.hostname not in {"instagram.com", "www.instagram.com"}
                or not re.fullmatch(r"/(?:[A-Za-z0-9._]+/)?(?:p|reel)/[A-Za-z0-9_-]+/?", parsed.path) or link in seen or not src):
            continue
        src = "/assets/" + src.removeprefix("/assets/").removeprefix("assets/")
        alt = post.get("alt") or f"Instagram-post van {username}"
        cards.append(f'<a class="instagram-post" href="{escape(link, quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="{escape(alt, quote=True)}, bekijk op Instagram"><img src="{escape(src, quote=True)}" alt="{escape(alt, quote=True)}" loading="lazy" decoding="async" width="540" height="675"></a>')
        seen.add(link)
        if len(cards) == 9:
            break
    if not cards:
        return ""
    return f'''<section class="instagram-section" id="instagram" aria-labelledby="instagram-title">
      <div class="instagram-heading"><h2 id="instagram-title">{escape(settings.get("title", "Volg ons en kijk mee"))}</h2><a href="https://www.instagram.com/{escape(username, quote=True)}/" target="_blank" rel="noopener noreferrer">@{escape(username)}</a></div>
      <div class="instagram-grid">{"".join(cards)}</div>
    </section>'''
