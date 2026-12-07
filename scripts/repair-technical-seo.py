"""Apply metadata, canonical-link, static CSS and optimized-image improvements.
Run after optimize-site-images.py; build CSS with npm run build:css afterwards.
"""
from pathlib import Path
from urllib.parse import urlsplit,urljoin,unquote
from bs4 import BeautifulSoup
import re,json,html,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];BASE='https://www.haulbrosmoving.com/'
manifest=json.loads((ROOT/'docs/image-optimization.json').read_text());reverse={v['optimized']:v for v in manifest.values()}
urls=[n.text for n in ET.parse(ROOT/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
indexable={unquote(urlsplit(u).path).lstrip('/'):u for u in urls}
def file_url(p):
 rel=str(p.relative_to(ROOT));return BASE+(rel.removesuffix('index.html') if rel.endswith('index.html') else rel)
def local(ref,base):
 u=urlsplit(urljoin(base,html.unescape(ref)))
 return unquote(u.path.lstrip('/')) if u.netloc in ('www.haulbrosmoving.com','haulbrosmoving.com') else None
# Repair nonexistent editorial images with real, relevant existing photography.
fallback={'assets/haul-bros-vs-diy.png':'assets/haul-bros-local-moving-truck.jpg','assets/haul-bros-long-distance-cost-factors.png':'assets/haul-bros-long-distance-truck.jpg','assets/haul-bros-northern-virginia-sign.png':'assets/haul-bros-moving-team.webp'}
# Consolidate obsolete duplicate navigation pages onto their current destinations.
aliases={'Navbars/Blog.html':'/blog/','Navbars/review.html':'/reviews/','Navbars/about.html':'/about-us/','Navbars/contact.html':'/contact/','Navbars/pricing.html':'/pricing/','Navbars/FAQ.html':'/faq/','additional locations/Dumfries_VA.html':'/Locations/Dumfries_VA/'}
for name,target in aliases.items():
 url=BASE.rstrip('/')+target
 (ROOT/name).write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page moved | Haul Bros</title><link rel="canonical" href="'+url+'"><meta http-equiv="refresh" content="0;url='+target+'"><script>location.replace('+json.dumps(target)+'+location.search+location.hash)</script></head><body><p>This page has moved. <a href="'+target+'">Continue to Haul Bros</a>.</p></body></html>\n')
# Existing canonical mapping is the authority; do not migrate established case-sensitive location URLs.
canonical={}
for p in ROOT.rglob('*.html'):
 if '.git' in p.parts or 'node_modules' in p.parts:continue
 m=re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)',p.read_text(),re.I)
 if m:canonical[local(file_url(p),BASE)]=m[1]
for p in ROOT.rglob('*'):
 if not p.is_file() or p.suffix not in ('.html','.css','.js') or any(x in p.parts for x in ('.git','node_modules','optimized')):continue
 if p.name.startswith('lucide-') or p.name=='tailwind.css':continue
 text=p.read_text();original=text;base=file_url(p) if p.suffix=='.html' else BASE+str(p.relative_to(ROOT))
 def image_ref(m):
  quote,ref=m.groups();key=local(ref,base);key=fallback.get(key,key)
  if key in manifest:
   target='/'+manifest[key]['optimized'];target=BASE.rstrip('/')+target if ref.startswith(('https://','http://')) else target
   return quote+target+quote
  return m[0]
 text=re.sub(r'''(["'])([^"'<>\n]+\.(?:png|jpe?g|webp)(?:\?[^"'<>\n]*)?)\1''',image_ref,text,flags=re.I)
 if p.suffix=='.html':
  text=re.sub(r'<script\b[^>]*src=["\']https://cdn\.tailwindcss\.com[^"\']*["\'][^>]*>\s*</script>','<link rel="stylesheet" href="/assets/tailwind.css?v=20261207">',text)
  text=re.sub(r'https://unpkg\.com/lucide@(?:latest|[0-9.]+)(?:/dist/umd/lucide(?:\.min)?\.js)?','/assets/lucide-0.468.0.min.js',text)
  text=text.replace('type="image/png" href="/assets/optimized/','type="image/webp" href="/assets/optimized/')
  if 'data-lucide=' in text and 'lucide-0.468.0.min.js' not in text:
   text=text.replace('</head>','<script src="/assets/lucide-0.468.0.min.js" defer></script><script src="/assets/site-icons.js" defer></script>\n</head>')
  if 'blog-article.css' in text and 'href="https://fonts.googleapis.com/' not in text:
   text=text.replace('</head>','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700&display=swap">\n</head>')
  # All duplicate/internal aliases should link directly to the established canonical URL.
  def anchor(m):
   tag=BeautifulSoup(m[0],'html.parser').a;ref=tag.get('href','');u=urlsplit(urljoin(base,ref));key=local(ref,base)
   if key is not None:
    target=canonical.get(key)
    if not target and key.endswith('index.html'):target=canonical.get(key)
    if target:
     dest=urlsplit(target).path or '/';dest+=('?' + u.query) if u.query else '';dest+=('#'+u.fragment) if u.fragment else ''
     if ref!=dest:return re.sub(r'''(href\s*=\s*)(["']).*?\2''',lambda a:a[1]+'"'+html.escape(dest,quote=True)+'"',m[0],count=1,flags=re.I)
   return m[0]
  text=re.sub(r'<a\b[^>]*>',anchor,text,flags=re.I)
  def image(m):
   im=BeautifulSoup(m[0],'html.parser').img;key=local(im.get('src',''),base);info=reverse.get(key)
   if info:
    im['width']=str(info['width']);im['height']=str(info['height']);im['decoding']='async'
    if not im.has_attr('alt'):im['alt']='Haul Bros moving team and equipment'
    hero=im.get('fetchpriority')=='high' or any(c in ('blog-hero-image','location-fleet-photo','about-hero-image','service-hero-image') for c in im.get('class',[]))
    if hero:im['fetchpriority']='high';im['loading']='eager'
    elif 'logo' not in im.get('alt','').lower():im['loading']='lazy'
    if len(info['variants'])>1:
     im['srcset']=', '.join('/'+f+' '+str(w)+'w' for f,w in info['variants'])
     im['sizes']='(max-width: 767px) 196px, 294px' if 'logo' in im.get('alt','').lower() else ('100vw' if hero else '(max-width: 760px) 100vw, 1200px')
    return str(im)
   return m[0]
  text=re.sub(r'<img\b[^>]*>',image,text,flags=re.I)
  rel=str(p.relative_to(ROOT));url=file_url(p)
  if url in urls:
   soup=BeautifulSoup(text,'html.parser');adds=[]
   title=soup.title.get_text(' ',strip=True);desc=soup.find('meta',attrs={'name':'description'})['content']
   og=soup.find('meta',attrs={'property':'og:image'})
   hero=soup.select_one('img.blog-hero-image,img.location-fleet-photo,img[fetchpriority="high"]')
   image_url=urljoin(BASE,hero['src']) if hero else BASE+manifest['assets/haul-bros-moving-team.webp']['optimized']
   image_alt=hero.get('alt','Haul Bros moving team and trucks') if hero else 'Haul Bros moving team and trucks'
   props={'og:title':title,'og:description':desc,'og:type':'article' if '/blog/' in url and url!=BASE+'blog/' else 'website','og:url':url,'og:image':image_url,'og:image:alt':image_alt,'og:site_name':'Haul Bros Moving Co LLC','og:locale':'en_US'}
   for name,value in props.items():
    if not soup.find('meta',attrs={'property':name}):adds.append('<meta property="'+name+'" content="'+html.escape(value,quote=True)+'">')
   for name,value in {'twitter:card':'summary_large_image','twitter:title':title,'twitter:description':desc,'twitter:image':og['content'] if og else image_url}.items():
    if not soup.find('meta',attrs={'name':name}):adds.append('<meta name="'+name+'" content="'+html.escape(value,quote=True)+'">')
   if not soup.find('meta',attrs={'name':'robots'}):adds.append('<meta name="robots" content="index,follow,max-image-preview:large">')
   if 'fonts.googleapis.com' in text and 'rel="preconnect" href="https://fonts.googleapis.com"' not in text:
    adds+=['<link rel="preconnect" href="https://fonts.googleapis.com">','<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>']
   if 'href="/assets/site-quality.css' not in text:adds.append('<link rel="stylesheet" href="/assets/site-quality.css?v=20261207">')
   if adds:text=text.replace('</head>','\n'+'\n'.join(adds)+'\n</head>')
 if text!=original:p.write_text(text)
# Keep robots crawlable so Google can read redirects and private-page noindex rules.
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: https://www.haulbrosmoving.com/sitemap.xml\n')
# Only canonical public pages are listed; retain honest existing publication/modification dates.
ET.register_namespace('','http://www.sitemaps.org/schemas/sitemap/0.9')
tree=ET.parse(ROOT/'sitemap.xml');ET.indent(tree,space='  ');tree.write(ROOT/'sitemap.xml',encoding='UTF-8',xml_declaration=True)
print('Repaired canonical links, metadata, image delivery and static assets.')
