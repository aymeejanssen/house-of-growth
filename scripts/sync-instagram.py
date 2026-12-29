"""Import the latest nine posts through Instagram's official API at build time.

The access token is read from GitHub Actions secrets, never sent to the website.
Without a connection, keep the real posts managed in Pages CMS.
"""
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
import json
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "content/instagram.json"
API = "https://graph.facebook.com/v27.0/"


def api_get(path, token, **params):
    request = Request(API + path + "?" + urlencode(params), headers={"Authorization": "Bearer " + token})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def download_image(url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname or not parsed.hostname.endswith((".cdninstagram.com", ".fbcdn.net")):
        raise ValueError("Unexpected Instagram media host")
    with urlopen(Request(url, headers={"User-Agent": "HouseOfGrowthWebsite/1.0"}), timeout=30) as response:
        kind = response.headers.get_content_type()
        extension = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}.get(kind)
        if not extension:
            raise ValueError("Instagram did not return an image")
        content = response.read(12 * 1024 * 1024 + 1)
        if len(content) > 12 * 1024 * 1024:
            raise ValueError("Instagram image exceeds size limit")
        return extension, content


def sync():
    token = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip()
    if not token:
        print("Instagram not connected yet. Keeping the posts from Pages CMS.")
        return
    settings = json.loads(CONFIG.read_text())
    user_id = os.environ.get("INSTAGRAM_ACCOUNT_ID", "").strip()
    if not user_id.isdigit():
        raise ValueError("A valid Instagram account ID is required for Unified Login")
    # Unified Login tokens represent a system user at /me. Verify the actual
    # Instagram account explicitly before importing any public media.
    user = api_get(user_id, token, fields="id,username")
    if str(user.get("id", "")) != user_id or user.get("username", "").lower() != settings["username"].lower():
        raise ValueError("The connected Instagram account does not match the website")
    media = api_get(user_id + "/media", token, limit="9", fields="id,caption,media_type,media_url,thumbnail_url,permalink,timestamp")
    posts, files = [], []
    for post in sorted(media.get("data", []), key=lambda p: p.get("timestamp", ""), reverse=True)[:9]:
        media_id = str(post["id"])
        if not media_id.isdigit():
            raise ValueError("Unexpected Instagram media ID")
        image_url = post.get("thumbnail_url") if post.get("media_type") == "VIDEO" else post.get("media_url")
        if not image_url:
            continue
        extension, content = download_image(image_url)
        name = "instagram-" + media_id + extension
        files.append((ROOT / "dist/assets" / name, content))
        posts.append({"src": "/assets/" + name, "url": post["permalink"], "alt": post.get("caption", "")[:240] or "Instagram-post van House of Growth"})
    # Update only after every requested image has downloaded successfully.
    for path, content in files:
        path.write_bytes(content)
    settings["posts"] = posts
    CONFIG.write_text(json.dumps(settings, ensure_ascii=False, indent=2) + "\n")
    print(f"Instagram updated: {len(posts)} real posts.")


if __name__ == "__main__":
    try:
        sync()
    except Exception:
        # Do not log request URLs or errors that might contain credentials.
        print("::warning::Instagram could not refresh. Keeping the saved posts. Check the Instagram connection.", file=sys.stderr)
