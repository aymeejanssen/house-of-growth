"""Content loading and homepage rendering shared with the Pages CMS configuration."""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ASSET_KEYS = {"src", "poster", "portrait", "image", "videoDesktop", "videoMobile", "posterDesktop", "posterMobile"}


def load_content(path):
    def normalize(value, key=""):
        if isinstance(value, dict):
            return {k: normalize(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [normalize(v, key) for v in value]
        if isinstance(value, str) and key in ASSET_KEYS:
            if value.startswith("/assets/"):
                return value[len("/assets/"):]
            if value.startswith("assets/"):
                return value[len("assets/"):]
        return value
    return normalize(json.loads((ROOT / path).read_text()))


def apply_home_content(home, copy):
    def replace(pattern, text, count=1):
        nonlocal home
        home, found = re.subn(pattern, lambda m: text, home, count=count, flags=re.S)
        if found != count:
            raise ValueError("Homepage content target not found: " + pattern)
    replace(r"<title>.*?</title>", "<title>" + escape(copy["title"]) + "</title>")
    replace(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + escape(copy["description"], quote=True) + '">')
    heading = "<br>".join(escape(line) for line in copy["hero"]["heading"].splitlines())
    replace(r'<h1 id="hero-title">.*?</h1>', '<h1 id="hero-title">' + heading + "</h1>")
    tagline = escape(copy["hero"]["eyebrow"])
    tagline = re.sub(r"growth", lambda m: "<em>" + m.group(0) + "</em>", tagline, flags=re.I)
    replace(r'<p class="eyebrow hero-eyebrow">.*?</p>', '<p class="eyebrow hero-eyebrow">' + tagline + "</p>")
    ribbon = escape(copy["hero"]["ribbon"])
    ribbon = re.sub(r"growth", lambda m: "<em>" + m.group(0) + "</em>", ribbon, flags=re.I)
    replace(r'<div class="word-ribbon">.*?</div>', '<div class="word-ribbon"><span>' + ribbon + "</span></div>")
    replace(r'<p class="hero-script">.*?</p>', '<p class="hero-script">' + escape(copy["hero"]["subtitle"]) + "</p>")
    intro = copy["intro"]
    paragraphs = "".join("<p>" + escape(p) + "</p>" for p in intro["paragraphs"])
    replace(r'<section class="client-introduction".*?</section>', '<section class="client-introduction" id="introduction" aria-labelledby="introduction-title"><h2 class="reveal" id="introduction-title">' + escape(intro["title"]) + '</h2><div class="client-introduction-copy reveal">' + paragraphs + "</div></section>")
    approach = copy["approach"]
    block = re.search(r'<section class="approach-section".*?</section>', home, re.S).group(0)
    updated = re.sub(r'<p class="eyebrow">.*?</p>', lambda m: '<p class="eyebrow">' + escape(approach["eyebrow"]) + "</p>", block, count=1, flags=re.S)
    updated = re.sub(r'<h2 class="reveal" id="approach-title">.*?</h2>', lambda m: '<h2 class="reveal" id="approach-title">' + escape(approach["title"]) + "</h2>", updated, count=1, flags=re.S)
    updated = re.sub(r'<span class="visual-script">.*?</span>', lambda m: '<span class="visual-script">' + escape(approach["photo_text"]) + "</span>", updated, count=1, flags=re.S)
    image = approach["image"]
    updated = re.sub(r'<img\b[^>]*>', lambda m: f'<img src="assets/{escape(image["src"],quote=True)}" loading="lazy" width="{image["width"]}" height="{image["height"]}" alt="{escape(image["alt"],quote=True)}">', updated, count=1)
    details = "".join('<details' + (" open" if i == 0 else "") + '><summary>' + escape(item["title"]) + '<span aria-hidden="true"></span></summary><p>' + escape(item["body"]) + "</p></details>" for i, item in enumerate(approach["items"]))
    updated = re.sub(r'<div class="accordion">.*?</div>', lambda m: '<div class="accordion">' + details + "</div>", updated, count=1, flags=re.S)
    home = home.replace(block, updated, 1)
    contact = copy["contact"]
    replace(r'<h2 class="reveal" id="connect-title">.*?</h2>', '<h2 class="reveal" id="connect-title">' + escape(contact["title"]) + "</h2>")
    text = "".join("<p>" + escape(p) + "</p>" for p in contact["paragraphs"])
    replace(r'<div class="connect-intro reveal">.*?</div>', '<div class="connect-intro reveal">' + text + "</div>")
    home = re.sub(r"(<footer\b.*?<span>).*?(</span>)", lambda m: m.group(1) + escape(copy["footer"]) + m.group(2), home, count=1, flags=re.S)
    return home
