"""Build the sitemap from self-canonical, indexable HTML; exclude redirects/private pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import quote
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];BASE='https://www.haulbrosmoving.com/';NS='http://www.sitemaps.org/schemas/sitemap/0.9'
class Meta(HTMLParser):
 def __init__(self):super().__init__();self.canonical=[];self.noindex=False;self.redirect=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if tag=='meta':
   if a.get('name','').lower()=='robots' and 'noindex' in a.get('content','').lower():self.noindex=True
   if a.get('http-equiv','').lower()=='refresh':self.redirect=True
old=ET.parse(ROOT/'sitemap.xml');dates={x.find('{'+NS+'}loc').text:x.findtext('{'+NS+'}lastmod') for x in old.getroot()}
urls=[]
for p in ROOT.rglob('*.html'):
 if any(x in p.parts for x in ('.git','node_modules')):continue
 s=Meta();s.feed(p.read_text());rel=str(p.relative_to(ROOT));url=BASE+quote(rel.removesuffix('index.html') if rel.endswith('index.html') else rel,safe='/')
 if not s.redirect and not s.noindex and s.canonical==[url]:urls.append(url)
ET.register_namespace('',NS);root=ET.Element('{'+NS+'}urlset')
for url in sorted(urls):
 item=ET.SubElement(root,'{'+NS+'}url');ET.SubElement(item,'{'+NS+'}loc').text=url
 if dates.get(url):ET.SubElement(item,'{'+NS+'}lastmod').text=dates[url]
ET.indent(root,space='  ');ET.ElementTree(root).write(ROOT/'sitemap.xml',encoding='UTF-8',xml_declaration=True)
print('Sitemap:',len(urls),'public canonical URLs')
