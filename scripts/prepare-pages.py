"""Prepare the static website for a GitHub Pages project URL."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse, re, shutil

parser = argparse.ArgumentParser()
parser.add_argument('--base-path', default='/house-of-growth')
parser.add_argument('--output', default='_site')
args = parser.parse_args()
base = '/' + args.base_path.strip('/') if args.base_path.strip('/') else ''
root = Path(__file__).resolve().parents[1]
output = root / args.output
if output == root or output == root / 'dist' or root not in output.parents:
    raise SystemExit('Output must be a separate directory inside the project.')
if output.exists():
    shutil.rmtree(output)
shutil.copytree(root / 'dist', output)
for path in output.rglob('*'):
    if path.suffix not in {'.html', '.css', '.js'}:
        continue
    text = path.read_text()
    if path.relative_to(output).as_posix() == "previews/grift-mobile.html":
        text = re.sub(r'href="/(?!/)', 'href="https://www.griftengracht.nl/', text)
    # Prefix origin-relative links and script paths, leaving external URLs alone.
    text = re.sub(r"([\"'])/(?!/)", lambda m: m.group(1) + base + '/', text)
    text = re.sub(r'url\(/(?!/)', lambda m: 'url(' + base + '/', text)
    text = re.sub(r'(;url=)/(?!/)', lambda m: m.group(1) + base + '/', text)
    path.write_text(text)
(output / '.nojekyll').write_text('')

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            if key in {'href', 'src', 'poster'}:
                self.urls.append(value)
            if key == 'srcset' and 'data:' not in value:
                self.urls.extend(item.strip().split()[0] for item in value.split(','))

count = 0
for path in output.rglob('*.html'):
    links = Links(); links.feed(path.read_text()); count += 1
    for url in links.urls:
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        target = unquote(parsed.path)
        if target.startswith('/'):
            if base and not target.startswith(base + '/'):
                raise SystemExit('Missing base path: ' + str(path) + ' ' + url)
            target = output / target[len(base):].lstrip('/')
        else:
            target = path.parent / target
        if target.is_dir():
            target = target / 'index.html'
        if not target.is_file():
            raise SystemExit('Broken local URL: ' + str(path) + ' ' + url)
print(f'GitHub Pages ready: {count} HTML pages, all local links and media checked; base path {base or "/"}.')
