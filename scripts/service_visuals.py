"""Native device previews and accessible, illustrative funnel components."""
from html import escape


def macbook(screen):
    return f'''<div class="device-macbook"><div class="macbook-lid"><span class="device-camera" aria-hidden="true"></span>{screen}</div><div class="macbook-deck" aria-hidden="true"><div class="macbook-keys"></div><div class="macbook-trackpad"></div></div><div class="macbook-lip" aria-hidden="true"></div></div>'''


def iphone(screen):
    return f'''<div class="device-iphone"><span class="phone-island" aria-hidden="true"></span>{screen}<span class="phone-home" aria-hidden="true"></span></div>'''


def sea_visual():
    return '''<figure class="sea-render"><img src="/assets/sea-chatgpt-ads-photoreal-v3.png" width="1536" height="1024" alt="Fotorealistische MacBook met een Google-advertentie naast een iPhone met ChatGPT Ads voor House of Growth" fetchpriority="high"></figure>'''


PROJECTS = [
    dict(key="grift", name="Grift en Gracht", domain="griftengracht.nl", url="https://www.griftengracht.nl/", mobile_url="/previews/grift-mobile.html", logo="preview-grift-logo.png", hero="preview-grift-hero.jpg", headline="Utrecht, onze stad, jouw thuis", description="Een persoonlijke uitstraling, op ieder scherm.", theme="grift"),
    dict(key="colmar", name="Colmar International", domain="colmarinternational.com", url="https://colmarinternational.com/", desktop_url="https://colmarinternational.com/#services", mobile_url="https://colmarinternational.com/", logo="preview-colmar-logo.png", hero="preview-colmar-hero.webp", headline="Your global FMCG partner.", description="Een internationale website met ruimte voor het merkverhaal.", theme="colmar"),
    dict(key="beyond", name="BEYOND", domain="wearebeyond.nl", url="https://wearebeyond.nl/", mobile_url="https://wearebeyond.nl/free-intake/", logo="preview-beyond-logo.png", hero="preview-beyond-hero.jpg", headline="Build routine. Live stronger. Perform beyond.", description="Een uitgesproken merkervaring, van desktop tot mobiel.", theme="beyond"),
]


def portal_screen(project, mobile=False):
    width, height = (390, 844) if mobile else (1440, 900)
    label = "mobiele" if mobile else "desktop"
    url = project.get('mobile_url' if mobile else 'desktop_url', project['url'])
    sandbox = "allow-scripts allow-popups" if project['key'] == 'grift' else "allow-scripts allow-same-origin allow-popups allow-forms allow-popups-to-escape-sandbox"
    scroll_positions = {"colmar": (5516, 2940)}
    scrolling = mobile and project["key"] in scroll_positions
    document_height, initial_offset = scroll_positions.get(project["key"], (0, 0))
    document_attrs = f' data-document-height="{document_height}" data-initial-offset="{initial_offset}"' if scrolling else ""
    inner_open = '<div class="portal-document">' if scrolling else ""
    inner_close = "</div>" if scrolling else ""
    return f'''<div class="portal-screen"><div class="device-viewport"{document_attrs} data-viewport-width="{width}" data-viewport-height="{height}">{inner_open}<iframe src="{escape(url, quote=True)}" title="{escape(project['name'])}, {label} websitepreview" width="{width}" height="{height}" loading="lazy" referrerpolicy="no-referrer" sandbox="{sandbox}" credentialless></iframe>{inner_close}</div></div>'''


def web_projects():
    cards = []
    for project in PROJECTS:
        cards.append(f'''<article class="website-project" data-project="{project['key']}" aria-label="{escape(project['name'])}, website op desktop en mobiel"><div class="website-project-devices devices-stage">{macbook(portal_screen(project))}{iphone(portal_screen(project, True))}</div></article>''')
    return '<section class="web-portfolio" tabindex="0" aria-label="Websites op mobiel en desktop">' + ''.join(cards) + '</section>'


def web_timeline(steps):
    items = []
    for i, step in enumerate(steps):
        bullets = ''.join(f'<li>{escape(item)}</li>' for item in step['items'])
        items.append(f'''<li class="web-timeline-step" style="--step-index:{i}"><h3>{escape(step['title'])}</h3><ul>{bullets}</ul></li>''')
    return '<section class="web-timeline" aria-labelledby="web-timeline-title"><div class="web-timeline-heading"><h2 id="web-timeline-title">Waar we aan werken</h2><p>Van eerste structuur tot doorontwikkeling.</p></div><ol>' + ''.join(items) + '</ol></section>'


def branding_columns():
    projects = [
        ("identity", "Merkidentiteit", "Logo’s, kleurpaletten en brandbooks.", "branding-collage-04.png", 1086, 1448, "Merkidentiteit met logo, kleurpalet en verschillende toepassingen"),
        ("packaging", "Verpakkingen & campagnes", "Van verpakking tot een opvallende plek in het schap.", "boerderij-hangdisplay-wide.png", 1536, 1024, "Boerderij Chips verpakkingen en gele campagnedisplay in de winkel"),
        ("events", "Events & beurzen", "Beursstands, banners, signing en drukwerk.", "hoeksche-chips-beursstand-wide.png", 1536, 1024, "Hoeksche Chips beursstand met bedrukte achterwand en proefbalie"),
    ]
    articles = []
    for i, (kind, title, caption, src, width, height, alt) in enumerate(projects):
        articles.append(f'''<article class="branding-work branding-work-{kind}" aria-labelledby="branding-capability-{i}"><a class="branding-work-image" href="/assets/{src}" target="_blank" rel="noopener" aria-label="Bekijk {escape(title.lower())} op volledig formaat"><img src="/assets/{src}" width="{width}" height="{height}" alt="{alt}" loading="lazy"></a><div class="branding-work-caption"><h2 id="branding-capability-{i}">{title}</h2><p>{caption}</p></div></article>''')
    return '<div class="branding-gallery">' + ''.join(articles) + '</div>'


def funnel_timeline():
    steps = [("Aandacht", "Een relevante eerste kennismaking."), ("Landingspagina", "Een verhaal dat aansluit op de vraag."), ("Aanmelding", "Een duidelijke reden om contact te leggen."), ("Persoonlijke opvolging", "Het juiste bericht op het juiste moment."), ("Gesprek", "Van interesse naar een volgende stap.")]
    items = ''.join(f'<li style="--step:{i}"><span class="journey-dot" aria-hidden="true"></span><div><h3>{title}</h3><p>{body}</p></div></li>' for i, (title, body) in enumerate(steps))
    return f'''<div class="funnel-journey" data-motion="journey"><p class="eyebrow">Een route die meebeweegt</p><ol>{items}</ol></div>'''


def funnel_tree():
    return '''<section class="funnel-lab" aria-labelledby="funnel-lab-title">
  <div class="funnel-lab-heading"><div><p class="eyebrow">Persoonlijk op schaal</p><h2 id="funnel-lab-title">Relevante leads.<br>Persoonlijk benaderd.</h2><p>AI vindt leads binnen jouw niche en onderzoekt wie ze zijn en wat hun bedrijf doet. Die informatie vormt de basis voor persoonlijke HTML-e-mails. De workflow kiest een passend vervolg op basis van het openen van de e-mail.</p></div><div class="funnel-stat"><strong aria-hidden="true">+<span data-response-counter="63">63</span>%</strong><span>gemiddeld meer respons</span><small class="funnel-stat-evidence">Bewezen resultaat uit onze outreachcampagnes.</small><span class="visually-hidden">Gemiddeld 63 procent meer respons, bewezen in onze outreachcampagnes.</span></div></div>
  <p class="flow-scroll-hint">Veeg om de volledige e-mailboom te bekijken.</p><div class="flow-scroll" tabindex="0" role="region" aria-label="Interactieve e-mailboom, horizontaal te bekijken op kleine schermen"><div class="email-tree" data-motion="tree">
    <svg class="flow-lines" viewBox="0 0 1000 820" fill="none" aria-hidden="true" preserveAspectRatio="none">
      <path d="M500 112V146H170V182" pathLength="1" data-route="retail" style="--delay:.4s"/><path d="M500 112V182" pathLength="1" data-route="services" style="--delay:.4s"/><path d="M500 112V146H830V182" pathLength="1" data-route="b2b" style="--delay:.4s"/>
      <path d="M170 256V284H500V314" pathLength="1" data-route="retail" style="--delay:1.6s"/><path d="M500 256V314" pathLength="1" data-route="services" style="--delay:1.6s"/><path d="M830 256V284H500V314" pathLength="1" data-route="b2b" style="--delay:1.6s"/>
      <path d="M500 426V472H265V514" pathLength="1" data-interaction="engaged" style="--delay:3.1s"/><path d="M500 426V472H735V514" pathLength="1" data-interaction="quiet" style="--delay:3.1s"/>
      <path d="M265 582V607" pathLength="1" data-interaction="engaged" style="--delay:4.5s"/><path d="M735 582V607" pathLength="1" data-interaction="quiet" style="--delay:4.5s"/>
    </svg>
    <div class="flow-node flow-root" style="--delay:0s"><span class="node-icon" aria-hidden="true">+</span><div><strong>Relevante leads</strong><small>AI-leadresearch &amp; verrijking</small></div></div>
    <div class="flow-industries" role="group" aria-label="Kies een branche"><button class="flow-node industry-node" data-industry="retail" aria-pressed="true" type="button" style="--delay:1s"><strong>Retail</strong><small>Merk en winkelbeleving</small></button><button class="flow-node industry-node" data-industry="services" aria-pressed="false" type="button" style="--delay:1.15s"><strong>Dienstverlening</strong><small>Expertise en vertrouwen</small></button><button class="flow-node industry-node" data-industry="b2b" aria-pressed="false" type="button" style="--delay:1.3s"><strong>B2B</strong><small>Relevantie voor beslissers</small></button></div>
    <div class="flow-node flow-intro-mail" style="--delay:2.4s"><small>E-mail 1 · Persoonlijke HTML-e-mail</small><strong data-intro-subject>Laat jouw merk opvallen in de winkel</strong><span class="mail-context" data-flow-context>Retail</span><p data-intro-body>Hi [voornaam], ik zag dat [bedrijf] [relevante bedrijfsontwikkeling]. Daar sluit onze aanpak voor jouw winkel op aan.</p></div>
    <div class="flow-interactions" role="group" aria-label="Kies een interactie"><button class="flow-node interaction-node" data-choice="engaged" aria-pressed="true" type="button" style="--delay:3.9s"><strong>Opent de e-mail</strong><small>Een inhoudelijk vervolg</small></button><button class="flow-node interaction-node" data-choice="quiet" aria-pressed="false" type="button" style="--delay:4.1s"><strong>Opent de e-mail niet</strong><small>Een andere onderwerpregel en invalshoek</small></button></div>
    <article class="flow-node flow-leaf leaf-engaged" data-leaf="engaged" style="--delay:5.2s"><small>E-mail 2A · Persoonlijk vervolg</small><h3 data-engaged-subject>Van een sterk merk naar een concreet plan</h3><p data-engaged-body>Hallo [voornaam], benieuwd hoe dit voor jouw winkel kan werken? Laten we jouw volgende stap bespreken.</p><span class="mail-action">Plan een kennismaking</span></article>
    <article class="flow-node flow-leaf leaf-quiet" data-leaf="quiet" style="--delay:5.4s"><small>E-mail 2B · Een andere ingang</small><h3 data-quiet-subject>Een retailcase die bij jouw plannen past</h3><p data-quiet-body>Hallo [voornaam], misschien begint jouw vraag bij zichtbaarheid in de winkel. Deze aanpak laat zien waar je kunt beginnen.</p><span class="mail-action">Bekijk een passende aanpak</span></article>
  </div></div>
</section>'''
