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


def font_choice(value, default):
    return value if value in {"serif", "sans", "script"} else default


def render_approach(approach):
    image = approach["image"]
    details = "".join('<details' + (" open" if i == 0 else "") + '><summary>' + escape(item["title"]) + '<span aria-hidden="true"></span></summary><p>' + escape(item["body"]) + "</p></details>" for i, item in enumerate(approach["items"]))
    return f'''<section class="approach-section" id="approach" aria-labelledby="approach-title">
      <div class="approach-visual reveal"><div class="arch"><img src="assets/{escape(image["src"],quote=True)}" loading="lazy" width="{image["width"]}" height="{image["height"]}" alt="{escape(image["alt"],quote=True)}"></div><span class="visual-script" data-font="{font_choice(approach.get("photo_text_font"), "script")}">{escape(approach["photo_text"])}</span></div>
      <div class="approach-copy"><p class="eyebrow">{escape(approach["eyebrow"])}</p><h2 class="reveal" id="approach-title">{escape(approach["title"])}</h2>
        <div class="accordion">{details}</div>
      </div>
    </section>'''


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
    replace(r'<section class="client-introduction".*?</section>', '<section class="client-introduction" id="introduction" aria-labelledby="introduction-title"><h2 class="reveal" id="introduction-title" data-font="' + font_choice(intro.get("title_font"), "serif") + '">' + escape(intro["title"]) + '</h2><div class="client-introduction-copy reveal">' + paragraphs + "</div></section>")
    home = re.sub(r'\s*<section class="approach-section".*?</section>\s*', '\n\n    ', home, count=1, flags=re.S)
    contact = copy["contact"]
    replace(r'<h2 class="reveal" id="connect-title">.*?</h2>', '<h2 class="reveal" id="connect-title">' + escape(contact["title"]) + "</h2>")
    text = "".join("<p>" + escape(p) + "</p>" for p in contact["paragraphs"])
    replace(r'<div class="connect-intro reveal">.*?</div>', '<div class="connect-intro reveal">' + text + "</div>")
    home = re.sub(r"(<footer\b.*?<span>).*?(</span>)", lambda m: m.group(1) + escape(copy["footer"]) + m.group(2), home, count=1, flags=re.S)
    return home
