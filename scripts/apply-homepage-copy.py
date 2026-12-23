"""Apply approved client homepage copy without displaying handoff annotations."""
from pathlib import Path
from html import escape
import json,re
ROOT=Path(__file__).resolve().parents[1]
c=json.loads((ROOT/'content/homepage-copy.json').read_text())
p=ROOT/'dist/index.html';s=p.read_text()
s=re.sub(r'<title>.*?</title>', '<title>'+escape(c['title'])+'</title>',s,count=1)
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+escape(c['description'],quote=True)+'">',s,count=1)
hero=f'''<div class="hero-content">
        <p class="eyebrow hero-eyebrow">{escape(c['hero']['eyebrow']).replace('GROWTH', '<em>GROWTH</em>')}</p>
        <h1 id="hero-title">Jouw bedrijf.<br>Ook een beetje ons bedrijf.</h1>
        <p class="hero-script">{escape(c['hero']['subtitle'])}</p>
        <div class="hero-actions"><a class="button button-cream" href="/services/">Ontdek wat we doen</a><a class="button button-outline" href="/contact/">Let’s talk growth</a></div>
      </div>'''
s=re.sub(r'<div class="hero-content">.*?</div>\s*</div>\s*</section>',hero+'\n    </section>',s,count=1,flags=re.S)
s=re.sub(r'\s*<section class="client-introduction".*?</section>\s*','\n',s,flags=re.S)
intro='<section class="client-introduction" id="introduction" aria-labelledby="introduction-title"><h2 class="reveal" id="introduction-title">'+escape(c['intro']['title'])+'</h2><div class="client-introduction-copy reveal">'+''.join('<p>'+escape(t)+'</p>' for t in c['intro']['paragraphs'])+'</div></section>\n\n'
s=s.replace('<section class="approach-section"',intro+'    <section class="approach-section"',1)
start=s.index('<section class="approach-section"');end=s.index('</section>',start)+len('</section>')
approach=s[start:end]
approach=re.sub(r'<span class="visual-script">.*?</span>','<span class="visual-script">'+escape(c['approach']['photo_text'])+'</span>',approach,count=1,flags=re.S)
approach=re.sub(r'<p class="eyebrow">.*?</p>','<p class="eyebrow">'+escape(c['approach']['eyebrow'])+'</p>',approach,count=1,flags=re.S)
approach=re.sub(r'<h2 class="reveal" id="approach-title">.*?</h2>','<h2 class="reveal" id="approach-title">'+escape(c['approach']['title'])+'</h2>',approach,count=1,flags=re.S)
items=''.join('<details'+(' open' if i==0 else '')+'><summary>'+escape(a['title'])+'<span aria-hidden="true"></span></summary><p>'+escape(a['body'])+'</p></details>' for i,a in enumerate(c['approach']['items']))
approach=re.sub(r'<div class="accordion">.*?</div>','<div class="accordion">'+items+'</div>',approach,count=1,flags=re.S)
s=s[:start]+approach+s[end:]
s=re.sub(r'\s*<section class="founder-section".*?</section>\s*','\n',s,flags=re.S)
# The homepage now introduces the full team through its services, rather than a founder profile.
s=re.sub(r'\s*<!-- home-services -->.*?<!-- /home-services -->\s*','\n',s,flags=re.S)
s=s.replace('<section class="client-introduction"','<!-- home-services --><!-- /home-services -->\n\n    <section class="client-introduction"',1)
s=re.sub(r'<h2 class="reveal" id="connect-title">.*?</h2>','<h2 class="reveal" id="connect-title">'+escape(c['contact']['title'])+'</h2>',s,count=1,flags=re.S)
s=re.sub(r'<p class="connect-intro reveal">.*?</p>','<div class="connect-intro reveal">'+''.join('<p>'+escape(t)+'</p>' for t in c['contact']['paragraphs'])+'</div>',s,count=1,flags=re.S)
s=re.sub(r'<a id="contact-link"[^>]*>.*?</a>','<a id="contact-link" class="button button-green reveal" href="/contact/">Laten we kennismaken</a>',s,count=1,flags=re.S)
s=s.replace('Maak ruimte voor de volgende stap.',escape(c['footer']))
s=s.replace('href="#connect"','href="/contact/"')
p.write_text(s)
