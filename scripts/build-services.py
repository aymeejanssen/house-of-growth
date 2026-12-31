"""Generate ordinary HTML service routes from the shared homepage shell."""
from pathlib import Path
from html import escape
import hashlib
import json
import re
from urllib.parse import quote
from client_cases import case_card, case_detail, case_gallery
from cms_content import load_content, apply_home_content, render_approach
from instagram_feed import instagram_feed
from typography import typography_styles, apply_typography
from service_visuals import sea_visual, web_projects, funnel_timeline, funnel_tree, branding_columns, web_timeline, PROJECTS, portal_screen

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SERVICES = load_content("services.json")
BOOKING = load_content("content/booking.json")
SITE = load_content("content/site.json")
TYPOGRAPHY = typography_styles(load_content("content/typography.json"))
CONFIG = {key + "Url": "assets/" + SITE[key] for key in ["videoDesktop", "videoMobile", "posterDesktop", "posterMobile"]}
CONFIG.update(contactEmail=BOOKING["email"], introDuration=SITE["introDuration"])
(DIST / "site-config.js").write_text("window.HOUSE_OF_GROWTH = " + json.dumps(CONFIG, ensure_ascii=False, indent=2) + ";\n")
home_path = DIST / "index.html"
home = home_path.read_text()
css_version = hashlib.sha256((DIST / "styles.css").read_bytes()).hexdigest()[:12]
js_version = hashlib.sha256((DIST / "app.js").read_bytes()).hexdigest()[:12]
config_version = hashlib.sha256((DIST / "site-config.js").read_bytes()).hexdigest()[:12]
visuals_css_version = hashlib.sha256((DIST / "service-visuals.css").read_bytes()).hexdigest()[:12]
visuals_js_version = hashlib.sha256((DIST / "service-interactions.js").read_bytes()).hexdigest()[:12]
CONTACT_EMAIL = BOOKING["email"]
CONTACT_HREF = "mailto:" + CONTACT_EMAIL if CONTACT_EMAIL else "/contact/"
BOOKING_URL = BOOKING.get('url')
if BOOKING_URL and not BOOKING_URL.startswith('https://'):
    raise ValueError('The confirmed booking URL must use HTTPS.')
BOOKING_HREF = BOOKING_URL or 'mailto:' + BOOKING['email'] + '?subject=' + quote(BOOKING['fallback_subject'])
BOOKING_LABEL = BOOKING['label'] if BOOKING_URL else BOOKING['fallback_label']

INSTAGRAM_LINK = '<!-- footer-instagram --><a class="footer-instagram" href="https://www.instagram.com/houseofgrowth.amsterdam/" target="_blank" rel="noopener noreferrer" aria-label="Volg House of Growth op Instagram, opent in een nieuw tabblad">Instagram <span>@houseofgrowth.amsterdam</span></a><!-- /footer-instagram -->'



def sentence(current=None):
    pieces = []
    for service in SERVICES:
        active = ' aria-current="page"' if service["slug"] == current else ""
        pieces.append(f'<a href="/services/{service["slug"]}/"{active}>{escape(service["title"])}</a>')
    return '<p class="services-sentence">' + '<span class="service-comma">, </span>\n'.join(pieces) + '</p>'


home = re.sub(r'\s*<section class="services-home services-section".*?</section>\s*', '\n\n', home, flags=re.S)
if 'href="/team/"' not in home:
    home = home.replace('<a href="/services/">Diensten</a>', '<a href="/services/">Diensten</a>\n      <a href="/team/">Team</a>')


def services_navigation(mode):
    links = '<li><a href="/services/">Alle diensten</a></li>' + ''.join(
        f'<li><a href="/services/{service["slug"]}/">{escape(service["title"])}</a></li>' for service in SERVICES
    )
    return f'''<!-- services-nav:{mode} --><div class="nav-services nav-services-{mode}"><div class="nav-services-top"><a class="nav-services-link" href="/services/">Diensten</a><button type="button" class="services-toggle" aria-label="Toon diensten" aria-expanded="false" aria-controls="services-dropdown-{mode}"><span class="nav-chevron" aria-hidden="true"></span></button></div><ul id="services-dropdown-{mode}" class="services-dropdown" hidden>{links}</ul></div><!-- /services-nav -->'''


if '<!-- services-nav:' in home:
    home = re.sub(r'<!-- services-nav:(desktop|mobile) -->.*?<!-- /services-nav -->', lambda match: services_navigation(match.group(1)), home, flags=re.S)
else:
    home = home.replace('<a href="/services/">Diensten</a>', services_navigation('desktop'), 1)
    home = home.replace('<a href="/services/">Diensten</a>', services_navigation('mobile'), 1)
home = home.replace('href="#approach"', 'href="/onze-aanpak/"').replace('href="/#approach"', 'href="/onze-aanpak/"')
def update_navigation(match):
    nav = match.group(0)
    if 'href="/klantcases/"' not in nav:
        nav = nav.replace('<a href="/contact/">Contact</a>', '<a href="/klantcases/">Klantcases</a>\n      <a href="/contact/">Contact</a>')
    return nav
home = re.sub(r'<nav[^>]*>.*?</nav>', update_navigation, home, flags=re.S)
home = re.sub(r'<div class="word-ribbon">.*?</div>', '<div class="word-ribbon"><span>Your co-founder in <em>growth</em>.</span></div>', home, count=1, flags=re.S)
home = re.sub(r'(<p class="eyebrow hero-eyebrow">).*?(</p>)', r'\1YOUR CO-FOUNDER IN <em>GROWTH</em>.\2', home, count=1, flags=re.S)
home = re.sub(r'href="styles\.css[^\"]*"', f'href="styles.css?v={css_version}"', home)
home = re.sub(r'src="app\.js[^\"]*"', f'src="app.js?v={js_version}"', home)
home = re.sub(r'src="site-config\.js[^\"]*"', f'src="site-config.js?v={config_version}"', home)
home_copy = load_content("content/homepage-copy.json")
home = apply_home_content(home, home_copy)
home = re.sub(r'(<a id="contact-link"[^>]*href=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + escape(BOOKING_HREF, quote=True) + m.group(2) + escape(BOOKING_LABEL) + m.group(3), home, count=1)
home = re.sub(r'(<a class="button button-outline" href=")[^"]*(">Let’s talk growth</a>)', lambda m: m.group(1) + escape(BOOKING_HREF, quote=True) + m.group(2), home, count=1)
home = re.sub(r'(<source media="\(max-width: 760px\)" srcset=")[^"]*', lambda m: m.group(1) + "assets/" + escape(SITE["posterMobile"], quote=True), home, count=1)
home = re.sub(r'(<img class="hero-poster" src=")[^"]*', lambda m: m.group(1) + "assets/" + escape(SITE["posterDesktop"], quote=True), home, count=1)
home = re.sub(r'(<video id="brand-film"[^>]*poster=")[^"]*', lambda m: m.group(1) + "assets/" + escape(SITE["posterDesktop"], quote=True), home, count=1)
home = re.sub(r'(<p class="contact-details" id="contact-details">).*?(</p>)', lambda m: m.group(1) + '<a href="mailto:' + escape(CONTACT_EMAIL, quote=True) + '">' + escape(CONTACT_EMAIL) + "</a>" + m.group(2), home, count=1, flags=re.S)
home_services = f'''<!-- home-services --><section class="home-services-sentence services-section" aria-labelledby="home-services-title"><h2 id="home-services-title" class="home-services-title">{escape(home_copy["home_services"]["title"])}</h2>{sentence()}</section><!-- /home-services -->'''
home = re.sub(r'\s*<!-- home-services -->.*?<!-- /home-services -->\s*', '\n\n', home, flags=re.S)
home = home.replace('<section class="client-introduction"', home_services + '\n\n    <section class="client-introduction"', 1)
home = re.sub(r'<!-- footer-instagram -->.*?<!-- /footer-instagram -->', '', home, flags=re.S)
home = home.replace('<small>©', INSTAGRAM_LINK + '<small>©', 1)
home = re.sub(r'\s*<!-- home-instagram -->.*?<!-- /home-instagram -->\s*', '\n\n', home, flags=re.S)
instagram = instagram_feed(load_content("content/instagram.json"))
home = home.replace('<section class="connect-section"', '<!-- home-instagram -->' + instagram + '<!-- /home-instagram -->\n\n    <section class="connect-section"', 1)
home_path.write_text(apply_typography(home, TYPOGRAPHY, "home"))

header = re.search(r'  <header.*?</header>\s*<div class="mobile-menu".*?</nav>\s*<img[^>]*>\s*</div>', home, re.S).group(0)
header = header.replace('href="#', 'href="/#').replace('src="assets/', 'src="/assets/')
header = header.replace('class="header"', 'class="header is-solid"')
# The fixed header is already solid before the shared script runs.
header = header.replace('src="/assets/logo-cream.png" width="2354"', 'src="/assets/logo-burgundy.png" width="2354"', 1)


def shell(title, description, main, page_class):
    active_path = {'contact-page': '/contact/', 'team-page': '/team/', 'approach-page': '/onze-aanpak/', 'cases-page': '/klantcases/'}.get(page_class, '/services/')
    if page_class.startswith("service-page service-"):
        active_path = "/services/" + page_class.removeprefix("service-page service-") + "/"
    if page_class.startswith("case-detail-page"):
        active_path = "/klantcases/"
    page_header = header.replace(f'href="{active_path}"', f'href="{active_path}" aria-current="location"')
    enhanced_assets = f'<link rel="stylesheet" href="/service-visuals.css?v={visuals_css_version}">\n  <script src="/service-interactions.js?v={visuals_js_version}" defer></script>' if page_class in {"service-page service-sea", "service-page service-web-development", "service-page service-sales-funnel", "cases-page"} or page_class.startswith("case-detail-page") else ""
    document = f'''<!doctype html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | House of Growth</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#39131b">
  <meta name="robots" content="noindex, nofollow">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/made-mirage-regular.otf" as="font" type="font/otf" crossorigin>
  <link rel="preload" href="/assets/outfit-regular.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="/styles.css?v={css_version}">
  <script src="/site-config.js?v={config_version}" defer></script>
  <script src="/app.js?v={js_version}" defer></script>
  {enhanced_assets}
</head>
<body class="internal-page {page_class}">
  <a class="skip-link" href="#main">Direct naar de inhoud</a>
{page_header}
  <main id="main">
{main}
    <section class="service-contact" aria-labelledby="service-contact-title">
      <div><p class="eyebrow">De deur staat open</p><h2 id="service-contact-title">Samen maken<br><em>we groei mogelijk.</em></h2></div>
      <div class="service-contact-actions"><a class="button button-green" href="{escape(BOOKING_HREF, quote=True)}">{escape(BOOKING_LABEL)}</a><a class="service-email" href="{escape(CONTACT_HREF, quote=True)}">{escape(CONTACT_EMAIL)}</a><a href="/services/" class="service-back-link">Alle diensten</a></div>
    </section>
  </main>
  <footer class="service-footer"><a href="/" class="footer-brand"><img src="/assets/logo-cream.png" width="2354" height="850" alt="House of Growth, startpagina"></a><span>{escape(home_copy["footer"])}</span><a href="/">Terug naar de startpagina</a>{INSTAGRAM_LINK}<small>© <span id="year">2026</span> House of Growth</small></footer>
  <noscript><style>.reveal{{opacity:1!important;transform:none!important}}</style></noscript>
</body>
</html>
'''
    return apply_typography(document, TYPOGRAPHY, page_class.split()[-1])


overview = f'''    <section class="services-overview services-section" aria-labelledby="services-title">
      <h1 class="sr-only" id="services-title">Diensten</h1>
      {sentence()}
    </section>'''
(DIST / "services").mkdir(exist_ok=True)
(DIST / "services/index.html").write_text(shell("Diensten", "Ontdek marketingstrategie, consultancy, branding, social media management, Meta advertising, SEA/SEO, AI-vindbaarheid, salesfunnels, content en webdevelopment bij House of Growth.", overview, "services-index"))

for index, service in enumerate(SERVICES):
    image = service["image"]
    if service["slug"] == "branding":
        visual = ""
    elif service["slug"] == "sea":
        visual = sea_visual(image)
    elif service["slug"] == "sales-funnel":
        visual = ""
    elif service["slug"] == "web-development":
        visual = ""
    elif service.get("gallery"):
        cards = []
        for number, item in enumerate(service["gallery"]):
            priority = 'fetchpriority="high"' if number == 0 else 'loading="lazy"'
            card_class = "brandboard-card brandboard-card-wide" if item.get("wide") else "brandboard-card"
            cards.append(f'''<figure class="{card_class}"><a href="/assets/{escape(item['src'], quote=True)}" target="_blank" rel="noopener" aria-label="Bekijk merkpresentatie {number + 1} op volledig formaat, in een nieuw tabblad"><img src="/assets/{escape(item['src'], quote=True)}" width="{item['width']}" height="{item['height']}" alt="{escape(item['alt'], quote=True)}" {priority}></a></figure>''')
        visual = '<div class="brandboard-gallery" aria-label="Merkpresentaties">' + ''.join(cards) + '</div>'
    else:
        transparent_class = " service-photo-cutout" if image.get("transparent") else ""
        visual = f'''<figure class="service-photo{transparent_class}"><img src="/assets/{escape(image['src'], quote=True)}" width="{image['width']}" height="{image['height']}" alt="{escape(image['alt'], quote=True)}" style="object-position:{escape(image['position'], quote=True)}" fetchpriority="high"></figure>'''
    paragraphs = '\n'.join(f'<p>{escape(p)}</p>' for p in service["paragraphs"])
    focus = '\n'.join(f'<li>{escape(item)}</li>' for item in service["focus"])
    following = SERVICES[(index + 1) % len(SERVICES)]
    story_class = "service-story web-development-story" if service["slug"] == "web-development" else "service-story funnel-story" if service["slug"] == "sales-funnel" else "service-story"
    extra_visuals = web_projects() if service["slug"] == "web-development" else funnel_tree() if service["slug"] == "sales-funnel" else ""
    content = f'''    <section class="service-detail" aria-labelledby="service-title">
      <div class="service-title-block"><a class="service-back-link" href="/services/">Alle diensten</a><h1 id="service-title">{escape(service["title"])}</h1></div>
      <div class="{story_class}">
        {visual}
        <div class="service-story-copy"><h2>{escape(service["lead"])}</h2><div class="service-description">{paragraphs}</div><div class="service-focus"><h3 class="eyebrow">Waar we aan werken</h3><ul>{focus}</ul></div><a class="text-link" href="/contact/">Meer weten over {escape(service["title"].lower())}</a></div>
      </div>
      {extra_visuals}
    </section>
    <section class="services-related services-section" aria-labelledby="related-services-title">
      <div class="services-section-heading"><h2 class="eyebrow" id="related-services-title">Ontdek onze diensten</h2></div>
      {sentence(service["slug"])}
      <a class="next-service" href="/services/{following["slug"]}/"><span class="eyebrow">Ontdek ook</span><span>{escape(following["title"])}</span></a>
    </section>'''
    if service["slug"] == "marketing-strategy-and-consulting":
        # Reuse the consultancy title, photo and copy layout, with topics below.
        topics = ''.join(f'''<details class="strategy-topic"><summary>{escape(topic['title'])}<span aria-hidden="true"></span></summary><div class="strategy-topic-copy"><p>{escape(topic['text'])}</p></div></details>''' for topic in service['topics'])
        supporting = f'''<section class="strategy-topics" aria-labelledby="strategy-topics-title"><h2 id="strategy-topics-title">Jouw marketinglandschap</h2><div class="strategy-topic-list">{topics}</div></section>'''
        focus_block = f'''<div class="service-focus"><h3 class="eyebrow">Waar we aan werken</h3><ul>{focus}</ul></div>'''
        content = content.replace(focus_block, '')
        content = content.replace('    </section>\n    <section class="services-related', f'      {supporting}\n    </section>\n    <section class="services-related', 1)
    if service["slug"] == "content-creation":
        related = content[content.index('    <section class="services-related'):]
        reels = ''.join(f'''<figure class="content-reel content-reel-{reel['orientation']}"><video controls playsinline preload="none" poster="/assets/{escape(reel['poster'],quote=True)}" aria-label="{escape(reel['label'],quote=True)}"><source src="/assets/{escape(reel['src'],quote=True)}" type="video/mp4"><a href="/assets/{escape(reel['src'],quote=True)}">{escape(reel['label'])}</a></video></figure>''' for reel in service['showreels'])
        supporting = f'''<section class="content-capabilities" aria-labelledby="content-capabilities-title"><h2 id="content-capabilities-title">Van idee tot laatste edit</h2><ul>{focus}</ul></section><section class="content-examples" aria-labelledby="content-examples-title"><h2 id="content-examples-title">Ons werk in beweging</h2><div class="content-reels">{reels}</div></section>'''
        content = f'''    <section class="service-detail service-editorial-detail" aria-labelledby="service-title">
      <div class="service-title-block"><a class="service-back-link" href="/services/">Alle diensten</a><h1 id="service-title">{escape(service['title'])}</h1></div>
      <div class="service-story">{visual}<div class="service-story-copy"><h2>{escape(service['lead'])}</h2><div class="service-description">{paragraphs}</div></div></div>
      {supporting}
      <a class="text-link service-editorial-contact" href="/contact/">Meer weten over {escape(service['title'].lower())}</a>
    </section>
''' + related
    if service["slug"] in {"social-media-advertising", "seo-geo"}:
        related = content[content.index('    <section class="services-related'):]
        device_title = escape(service["title"])
        content = f'''    <section class="service-detail service-device-detail" aria-labelledby="service-title">
      <div class="service-device-hero">
        <div class="service-title-block"><a class="service-back-link" href="/services/">Alle diensten</a><h1 id="service-title">{device_title}</h1></div>
        {visual}
      </div>
      <div class="service-wide-copy"><h2>{escape(service["lead"])}</h2><div class="service-description">{paragraphs}</div><div class="service-focus"><h3 class="eyebrow">Waar we aan werken</h3><ul>{focus}</ul></div><a class="text-link" href="/contact/">Meer weten over {escape(service["title"].lower())}</a></div>
    </section>
''' + related
    if service["slug"] == "web-development":
        related = content[content.index('    <section class="services-related'):]
        content = f'''    <section class="service-detail" aria-labelledby="service-title">
      <div class="service-title-block"><a class="service-back-link" href="/services/">Alle diensten</a><h1 id="service-title">{escape(service["title"])}</h1></div>
      <div class="web-development-story"><div class="service-story-copy"><h2>{escape(service["lead"])}</h2><div class="service-description">{paragraphs}</div></div></div>
      {web_projects()}
      {web_timeline(service["timeline"])}
      <a class="text-link web-contact-link" href="/contact/">Meer weten over webontwikkeling</a>
    </section>
''' + related
    if service["slug"] == "branding":
        examples = ''.join(f'''<figure class="branding-example"><a href="/assets/{escape(item['src'], quote=True)}" target="_blank" rel="noopener" aria-label="Bekijk de brandbookpagina’s op volledig formaat"><img src="/assets/{escape(item['src'], quote=True)}" width="{item['width']}" height="{item['height']}" alt="{escape(item['alt'], quote=True)}" loading="lazy"></a></figure>''' for item in service.get('gallery', []))
        examples = '<div class="branding-examples" aria-label="Voorbeelden van merkidentiteit">' + examples + '</div>' if examples else ''
        categories = ''.join(f'''<article class="branding-category"><h3>{escape(category['title'])}</h3><ul>{''.join(f"<li>{escape(item)}</li>" for item in category['items'])}</ul></article>''' for category in service['categories'])
        content = f'''    <section class="service-detail branding-detail" aria-labelledby="service-title">
      <div class="service-title-block"><a class="service-back-link" href="/services/">Alle diensten</a><h1 id="service-title">Branding</h1></div>
      <div class="branding-text-intro"><h2>{escape(service['lead'])}</h2><div class="service-description">{paragraphs}</div></div>
      {examples}
      <section class="branding-capabilities" aria-labelledby="branding-capabilities-title"><h2 id="branding-capabilities-title">Wat we voor je ontwerpen</h2><div class="branding-category-grid">{categories}</div></section>
    </section>'''
    folder = DIST / "services" / service["slug"]
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(shell(service["title"], service["description"], content, "service-page service-" + service["slug"]).replace("\n        \n", "\n"))

team_copy = load_content("content/team.json")
team_members = []
for member in team_copy['members']:
    bio = ''.join('<p>'+escape(paragraph)+'</p>' for paragraph in member['paragraphs'])
    team_members.append(f'''<article class="team-member" aria-labelledby="{member['key']}-name"><img class="team-portrait" src="/assets/{member['portrait']}" width="1024" height="1536" alt="{escape(member['alt'],quote=True)}" loading="lazy"><h2 id="{member['key']}-name">{escape(member['name'])}</h2><p class="team-role">{escape(member['role'])}</p><div class="team-bio"><p class="team-bio-lead">{escape(member['lead'])}</p>{bio}</div></article>''')
team_intro = ''.join('<p>'+escape(paragraph)+'</p>' for paragraph in team_copy['paragraphs'])
team_booking = f'''<p class="team-booking">Benieuwd wat we voor jouw bedrijf kunnen betekenen? <a href="{escape(BOOKING_HREF,quote=True)}">{escape(BOOKING_LABEL)} <span aria-hidden="true">↗</span></a></p>'''
team = f'''<section class="team-section" data-team-slider aria-labelledby="team-title"><div class="team-title-block"><p class="eyebrow">{escape(team_copy['eyebrow'])}</p><h1 id="team-title">{escape(team_copy['title'])}</h1></div><div class="team-shared-intro"><h2><em class="brand-italic">{escape(team_copy['intro_title'])}</em></h2><div>{team_intro}</div></div>{team_booking}<div class="team-slider-controls" hidden><span class="team-slider-count" aria-live="polite" aria-atomic="true">1 / {len(team_members)}</span><button type="button" class="team-slider-prev" aria-label="Vorig teamlid" aria-controls="team-slider-track" disabled><span aria-hidden="true">←</span></button><button type="button" class="team-slider-next team-slider-browse" aria-label="Zie alle teamleden, volgend teamlid" aria-controls="team-slider-track"><span>Zie alle teamleden</span><span aria-hidden="true">→</span></button></div><div class="team-grid" id="team-slider-track" tabindex="0" role="region" aria-label="Teamleden. Veeg of gebruik de pijltjestoetsen om een collega te bekijken.">{''.join(team_members)}</div></section>'''
(DIST / "team").mkdir(exist_ok=True)
(DIST / "team/index.html").write_text(shell("Team", "Maak kennis met het team van House of Growth: Esmée Makker, Founder & Creative Growth Partner; Aymee Janssen en Semita de Lang.", team, "team-page"))

approach_copy = load_content("content/approach.json")
approach_hero = render_approach({**approach_copy["hero"], "image": approach_copy["image"]})
approach_hero = approach_hero.replace('class="approach-section"', 'class="approach-section approach-page-hero"').replace('src="assets/', 'src="/assets/')
if approach_copy.get('image'):
    image = approach_copy['image']
    approach_image = f'<img src="/assets/{escape(image["src"],quote=True)}" loading="lazy" width="{image["width"]}" height="{image["height"]}" alt="{escape(image["alt"],quote=True)}">'
    approach_hero = re.sub(r'<img\b[^>]*>', lambda match: approach_image, approach_hero, count=1)

approach_hero = re.sub(r'<p class="eyebrow">.*?</p>', '<p class="eyebrow">Onze aanpak</p>', approach_hero, count=1, flags=re.S)
approach_hero = re.sub(r'<h2 class="reveal" id="approach-title">(.*?)</h2>', lambda m: '<h1 class="reveal" id="approach-title">' + m.group(1) + "</h1>", approach_hero, count=1, flags=re.S)
approach_steps = ''.join(f'''<li class="approach-step reveal"><h3>{escape(step['title'])}</h3><p>{escape(step['text'])}</p></li>''' for step in approach_copy['steps'])
approach_main = approach_hero + f'''<section class="approach-process" aria-labelledby="approach-process-title"><div class="approach-process-heading"><h2 id="approach-process-title">{escape(approach_copy['intro_title'])}</h2><p>{escape(approach_copy['intro'])}</p></div><ol>{approach_steps}</ol></section><section class="approach-partnership" aria-labelledby="approach-partnership-title"><h2 id="approach-partnership-title">{escape(approach_copy['closing_title'])}</h2><p>{escape(approach_copy['closing'])}</p><a class="button button-green" href="/team/">Maak kennis met het team</a></section>'''
(DIST / 'onze-aanpak').mkdir(exist_ok=True)
(DIST / 'onze-aanpak/index.html').write_text(shell('Onze aanpak', 'Persoonlijk samenwerken aan groei. Ontdek hoe House of Growth strategie, creativiteit en commercie verbindt, van kennismaking tot doorontwikkeling.', approach_main, 'approach-page'))

cases_copy = load_content("content/cases.json")
case_cards = []
for case in cases_copy["cases"]:
    case["key"] = case.get("key") or case["slug"]
    for list_key in ["paragraphs", "work", "faq"]:
        case.setdefault(list_key, [])
    case_cards.append(case_card(case))
    folder = DIST / "klantcases" / case["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(shell(case["client"], case["description"], case_detail(case), "case-detail-page case-detail-" + case["key"]))

cases_body = '<div class="client-cases-grid">' + ''.join(case_cards) + '</div>' if case_cards else f'''<div class="cases-coming-soon"><h2>{escape(cases_copy['empty_title'])}</h2><p>{escape(cases_copy['empty_text'])}</p></div>'''
cases_main = f'''<section class="cases-section" aria-labelledby="cases-title"><div class="cases-heading"><p class="eyebrow">Samen gemaakt</p><h1 id="cases-title">{escape(cases_copy['title'])}</h1><p>{escape(cases_copy['intro'])}</p></div>{cases_body}</section>'''
(DIST / 'klantcases').mkdir(exist_ok=True)
(DIST / 'klantcases/index.html').write_text(shell('Klantcases', 'Bekijk het werk van House of Growth voor Colmar International, The Core We Care, We Are Beyond en Hoeksche Chips.', cases_main, 'cases-page'))

contact_intro = ''.join('<p>'+escape(paragraph)+'</p>' for paragraph in home_copy['contact']['paragraphs'])
contact = f'''<section class="contact-page-section" aria-labelledby="contact-page-title"><div class="contact-page-heading"><p class="eyebrow">De deur staat open</p><h1 id="contact-page-title">Zullen we ons eens met jouw bedrijf bemoeien?</h1></div><div class="contact-page-copy">{contact_intro}<a class="button button-green" href="{escape(BOOKING_HREF,quote=True)}">{escape(BOOKING_LABEL)}</a><a class="contact-page-email" href="{escape(CONTACT_HREF,quote=True)}">{escape(CONTACT_EMAIL)}</a><p class="contact-page-note">Plan 30 minuten voor een persoonlijke kennismaking met Esmée. Je kunt je bedrijfsnaam, website en hulpvraag alvast invullen. Je telefoonnummer is optioneel.</p></div></section>'''
(DIST / "contact").mkdir(exist_ok=True)
contact_html = shell("Contact", "Bespreek jouw marketingplannen met House of Growth. Neem contact op via esmee@houseofgrowth.amsterdam.", contact, "contact-page")
contact_html = re.sub(r'    <section class="service-contact".*?</section>', '',contact_html,flags=re.S)
(DIST / "contact/index.html").write_text(contact_html)

for old_slug, destination, title in (("seo", "sea", "SEA/SEO"), ("geo", "seo-geo", "AI vindbaarheid")):
    folder = DIST / "services" / old_slug
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(f'''<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta http-equiv="refresh" content="0;url=/services/{destination}/"><title>{escape(title)} | House of Growth</title></head><body><p><a href="/services/{destination}/">{escape(title)}</a></p><script>window.location.replace('/services/{destination}/' + window.location.hash);</script></body></html>''')

print(f"Generated Dutch services overview, {len(SERVICES)} service pages, Team, Contact, Onze aanpak, Klantcases, client case detail pages and legacy redirects.")

