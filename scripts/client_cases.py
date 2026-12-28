"""Render the client case overview cards and detail pages."""
from html import escape
from service_visuals import PROJECTS, portal_screen


def case_visual(case):
    if case.get("preview"):
        project = next(project for project in PROJECTS if project["key"] == case["preview"])
        return '<div class="case-website-preview">' + portal_screen(project) + '</div>'
    return f'<img class="case-image" src="/assets/{escape(case["image"],quote=True)}" alt="{escape(case["alt"],quote=True)}" loading="lazy">'


def case_card(case):
    key = escape(case["key"], quote=True)
    href = f'/klantcases/{escape(case["slug"],quote=True)}/'
    if case.get("image"):
        visual = f'<img class="case-image" src="/assets/{escape(case["image"].removeprefix("/assets/").removeprefix("assets/"),quote=True)}" alt="{escape(case.get("alt", case["client"]),quote=True)}" loading="lazy">'
    elif case.get("preview"):
        project = next(project for project in PROJECTS if project["key"] == case["preview"])
        visual = f'<img class="case-image" src="/assets/{escape(project["hero"],quote=True)}" alt="Website van {escape(case["client"],quote=True)}" loading="lazy">'
    else:
        visual = case_visual(case)
    return f'''<article class="client-case client-case-{key}" aria-labelledby="case-{key}"><a class="client-case-card-link" href="{href}" aria-labelledby="case-{key}">{visual}<p class="eyebrow">{escape(case["category"])}</p><h2 id="case-{key}">{escape(case["client"])}</h2><p class="case-description">{escape(case["description"])}</p><span class="case-link">Bekijk de klantcase <span aria-hidden="true">↗</span></span></a></article>'''


def case_gallery(case):
    """Render optional CMS media as a swipeable, non-autoplaying carousel."""
    items = [item for item in (case.get("gallery") or []) if item and item.get("src")]
    if not items:
        return ""
    slides = []
    total = len(items)
    for index, item in enumerate(items, 1):
        src = "/assets/" + item["src"].removeprefix("/assets/").removeprefix("assets/")
        src_attr = escape(src, quote=True)
        alt = escape(item.get("alt") or f'{case["client"]}, werkvoorbeeld {index}', quote=True)
        is_video = src.split("?", 1)[0].lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
        if is_video:
            poster = item.get("poster")
            poster_attr = ' poster="/assets/' + escape(poster.removeprefix("/assets/").removeprefix("assets/"), quote=True) + '"' if poster else ""
            media = f'<video controls playsinline preload="none" aria-label="{alt}"{poster_attr} src="{src_attr}"></video>'
        else:
            media = f'<img src="{src_attr}" alt="{alt}" loading="lazy" decoding="async">'
        caption = f'<figcaption>{escape(item["caption"])}</figcaption>' if item.get("caption") else ""
        slides.append(f'<figure class="case-gallery-slide" role="group" aria-roledescription="dia" aria-label="{index} van {total}">{media}{caption}</figure>')
    return f'''<section class="case-gallery" data-case-gallery data-autoplay="4000" aria-labelledby="case-gallery-title" aria-roledescription="carrousel">
    <div class="case-gallery-heading"><h2 id="case-gallery-title">Een kijkje in ons werk</h2><div class="case-gallery-controls" hidden><span class="case-gallery-count" aria-live="polite" aria-atomic="true">1 / {total}</span><button type="button" class="case-gallery-prev" aria-label="Vorig werkvoorbeeld" aria-controls="case-gallery-track" disabled><span aria-hidden="true">←</span></button><button type="button" class="case-gallery-next" aria-label="Volgend werkvoorbeeld" aria-controls="case-gallery-track"><span aria-hidden="true">→</span></button></div></div>
    <div class="case-gallery-track" id="case-gallery-track" tabindex="0" role="region" aria-label="Werkvoorbeelden van {escape(case["client"], quote=True)}. Scroll of gebruik de pijltjestoetsen.">{"".join(slides)}</div>
  </section>'''


def case_detail(case):
    paragraphs = ''.join(f"<p>{escape(text)}</p>" for text in case["paragraphs"])
    work = ''.join(f'<li><h3>{escape(item["title"])}</h3><p>{escape(item["body"])}</p></li>' for item in case["work"])
    faq = ''.join(f'<details><summary>{escape(item["question"])}<span aria-hidden="true"></span></summary><p>{escape(item["answer"])}</p></details>' for item in case["faq"])
    website = f'<a class="case-link" href="{escape(case["url"],quote=True)}" target="_blank" rel="noopener noreferrer">Bekijk de website <span aria-hidden="true">↗</span><span class="visually-hidden"> van {escape(case["client"])}, opent in een nieuw tabblad</span></a>' if case.get("url") else ""
    return f'''<article class="case-detail client-case-{escape(case["key"],quote=True)}">
  <header class="case-detail-heading"><a class="case-back" href="/klantcases/"><span aria-hidden="true">←</span> Alle klantcases</a><p class="eyebrow">{escape(case["category"])}</p><h1>{escape(case["client"])}</h1><p class="case-detail-description">{escape(case["description"])}</p></header>
  <section class="case-detail-intro" aria-labelledby="case-story-title"><div class="case-detail-visual">{case_visual(case)}</div><div class="case-detail-copy"><h2 id="case-story-title">{escape(case["lead"])}</h2>{paragraphs}{website}</div></section>
  <section class="case-detail-work" aria-labelledby="case-work-title"><h2 id="case-work-title">Wat we doen</h2><ul>{work}</ul></section>
  {case_gallery(case)}
  <section class="case-detail-faq" aria-labelledby="case-faq-title"><div><p class="eyebrow">Meer over deze samenwerking</p><h2 id="case-faq-title">Veelgestelde vragen</h2></div><div class="accordion">{faq}</div></section>
  <a class="case-back" href="/klantcases/"><span aria-hidden="true">←</span> Bekijk alle klantcases</a>
</article>'''
