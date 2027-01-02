"""Generate safe, shared typography settings from the Pages CMS."""
import re

FONTS = {
    "mirage": "'MADE Mirage',Georgia,serif",
    "outfit": "Outfit,Arial,sans-serif",
    "script": "'Snell Roundhand','Baskerville',serif",
}
DEFAULTS = {"headings":"mirage","body":"outfit","accents":"script","captions":"outfit","navigation":"original"}
VARIABLES = {
    "headings": "--serif",
    "body": "--sans",
    "accents": "--script",
    "captions": "--type-caption-font",
}
PAGE_KEYS = ["home","services-index","service-marketing-strategy-and-consulting","service-marketing-consultancy","service-branding","service-social-media-management","service-social-media-advertising","service-sea","service-seo-geo","service-sales-funnel","service-content-creation","service-web-development","team-page","approach-page","cases-page","case-detail-the-core","case-detail-colmar","case-detail-beyond","case-detail-hoeksche-chips","contact-page"]


def declarations(values, inherited):
    output = []
    for role, variable in VARIABLES.items():
        font = values.get(role, "inherit")
        if font == "inherit" or font not in FONTS:
            font = inherited[role]
        output.append(variable + ":" + FONTS[font])
        output.append("--type-" + role + "-style:" + ("italic" if font == "script" else "normal"))
    return ";".join(output)


def typography_styles(settings):
    raw_defaults = settings.get("defaults", {})
    defaults = {role: raw_defaults.get(role) if raw_defaults.get(role) in FONTS else value
                for role, value in DEFAULTS.items()}
    rules = [":root{" + declarations(defaults, DEFAULTS) + "}"]
    pages = {}
    for page in settings.get("pages", []):
        key = page.get("page")
        if key in PAGE_KEYS:
            pages[key] = page
    for key, values in pages.items():
        rules.append('body[data-typography-page="' + key + '"]{' + declarations(values, defaults) + "}")
    rules.append("""
body{font-family:var(--sans);font-style:var(--type-body-style)}
h1,h2,h3,h4,h5,h6,.services-sentence{font-style:var(--type-headings-style)}
figcaption,.visual-script{font-family:var(--type-caption-font);font-style:var(--type-captions-style)}
.visual-script{transform:none}
.small-script{font-family:var(--script);font-style:var(--type-accents-style)}
""".strip())
    # Keep the original mix of thin serif mobile links and sans-serif controls
    # until someone explicitly chooses a uniform navigation font in the CMS.
    nav_selectors = ".header,.header a,.header button,.mobile-menu,.mobile-menu a,.mobile-menu button,.button,button,input,textarea,select"
    navigation = [(":root", defaults["navigation"])]
    for key, values in pages.items():
        font = values.get("navigation", "inherit")
        if font == "inherit" or font not in FONTS:
            font = defaults["navigation"]
        navigation.append(('body[data-typography-page="' + key + '"]', font))
    for scope, font in navigation:
        if font in FONTS:
            rules.append(scope + " :is(" + nav_selectors + "){font-family:" + FONTS[font] + "}")
    return '<style id="site-typography">\n' + "\n".join(rules) + '\n</style>'


def apply_typography(document, styles, page):
    document = re.sub(r'<style id="site-typography">.*?</style>\s*', "", document, flags=re.S)
    document = document.replace("</head>", styles + "\n</head>", 1)
    def body(match):
        attributes = re.sub(r'\sdata-typography-page="[^"]*"', "", match.group(1))
        return '<body' + attributes + ' data-typography-page="' + page + '">'
    return re.sub(r"<body([^>]*)>", body, document, count=1)
