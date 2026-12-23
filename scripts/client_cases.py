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
    return f'''<article class="client-case client-case-{key}" aria-labelledby="case-{key}">{case_visual(case)}<p class="eyebrow">{escape(case["category"])}</p><h2 id="case-{key}"><a href="{href}">{escape(case["client"])}</a></h2><p class="case-description">{escape(case["description"])}</p><a class="case-link" href="{href}">Bekijk de klantcase <span aria-hidden="true">↗</span><span class="visually-hidden"> van {escape(case["client"])}</span></a></article>'''


def case_detail(case):
    paragraphs = ''.join(f"<p>{escape(text)}</p>" for text in case["paragraphs"])
    work = ''.join(f'<li><h3>{escape(item["title"])}</h3><p>{escape(item["body"])}</p></li>' for item in case["work"])
    faq = ''.join(f'<details><summary>{escape(item["question"])}<span aria-hidden="true"></span></summary><p>{escape(item["answer"])}</p></details>' for item in case["faq"])
    website = f'<a class="case-link" href="{escape(case["url"],quote=True)}" target="_blank" rel="noopener noreferrer">Bekijk de website <span aria-hidden="true">↗</span><span class="visually-hidden"> van {escape(case["client"])}, opent in een nieuw tabblad</span></a>' if case.get("url") else ""
    return f'''<article class="case-detail client-case-{escape(case["key"],quote=True)}">
  <header class="case-detail-heading"><a class="case-back" href="/klantcases/"><span aria-hidden="true">←</span> Alle klantcases</a><p class="eyebrow">{escape(case["category"])}</p><h1>{escape(case["client"])}</h1><p class="case-detail-description">{escape(case["description"])}</p></header>
  <section class="case-detail-intro" aria-labelledby="case-story-title"><div class="case-detail-visual">{case_visual(case)}</div><div class="case-detail-copy"><h2 id="case-story-title">{escape(case["lead"])}</h2>{paragraphs}{website}</div></section>
  <section class="case-detail-work" aria-labelledby="case-work-title"><h2 id="case-work-title">Wat we doen</h2><ul>{work}</ul></section>
  <section class="case-detail-faq" aria-labelledby="case-faq-title"><div><p class="eyebrow">Meer over deze samenwerking</p><h2 id="case-faq-title">Veelgestelde vragen</h2></div><div class="accordion">{faq}</div></section>
  <a class="case-back" href="/klantcases/"><span aria-hidden="true">←</span> Bekijk alle klantcases</a>
</article>'''
