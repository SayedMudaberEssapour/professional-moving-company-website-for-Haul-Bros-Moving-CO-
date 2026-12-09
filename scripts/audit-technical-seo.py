"""Check public indexability, headings, images, links, schema and the sitemap.
Install scripts/requirements-seo.txt first. No network access or production submissions.
"""
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from collections import Counter
from bs4 import BeautifulSoup
from PIL import Image
import json,xml.etree.ElementTree as ET
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--report",default="docs/technical-seo-audit-latest.json")
args=parser.parse_args()
ROOT=Path(__file__).resolve().parents[1];BASE='https://www.haulbrosmoving.com/';NS='http://www.sitemaps.org/schemas/sitemap/0.9'
urls=[n.text for n in ET.parse(ROOT/'sitemap.xml').iter('{'+NS+'}loc')];errors=[];soups={};incoming=Counter();titles=Counter();descs=Counter();image_paths=set();report=[]
assert len(urls)==len(set(urls))
def target(url):
 p=ROOT/unquote(urlsplit(url).path.lstrip('/'));return p/'index.html' if p.is_dir() else p
for p in ROOT.rglob('*.html'):
 if not any(x in p.parts for x in ('.git','node_modules')):soups[p]=BeautifulSoup(p.read_text(),'html.parser')
for url in urls:
 p=target(url);s=soups[p];issues=[]
 def error(message):issues.append(message);errors.append(str(p.relative_to(ROOT))+': '+message)
 title=s.title.get_text(' ',strip=True) if s.title else '';description=s.find_all('meta',attrs={'name':'description'});canon=s.find_all('link',rel='canonical');robots=s.find_all('meta',attrs={'name':'robots'})
 if len(canon)!=1 or canon[0].get('href')!=url:error('canonical')
 if not title:error('missing title')
 if len(description)!=1 or not description[0].get('content'):error('description')
 titles[title]+=1;descs[description[0]['content'] if description else '']+=1
 if any('noindex' in r.get('content','').lower() for r in robots):error('public noindex')
 if len(s.find_all('h1'))!=1:error('H1 count')
 if s.find('meta',attrs={'http-equiv':lambda x:x and x.lower()=='refresh'}):error('redirect in sitemap')
 if not s.find('meta',attrs={'name':'viewport'}):error('viewport')
 prev=0
 for h in s.find_all(['h1','h2','h3','h4','h5','h6']):
  level=int(h.name[1])
  if level>prev+1:error('skipped heading level: '+h.get_text(' ',strip=True)[:60])
  prev=level
 og=s.find('meta',attrs={'property':'og:image'})
 if not og or not target(og.get('content','')).is_file():error('social image')
 schema=s.find_all('script',type='application/ld+json')
 if len(schema)!=1:error('schema count')
 else:
  try:json.loads(schema[0].string)
  except Exception:error('invalid schema JSON')
 for im in s.find_all('img'):
  if not im.has_attr('alt'):error('missing image alt')
  if not im.get('width') or not im.get('height'):error('missing image dimensions')
  path=target(urljoin(url,im.get('src','')));image_paths.add(path)
  if im.get('fetchpriority')=='high' and im.get('loading')=='lazy':error('lazy LCP image')
  for part in im.get('srcset','').split(','):
   if part.strip() and not target(urljoin(url,part.split()[0])).is_file():error('missing responsive variant')
 for el in s.find_all(['a','img','script','link']):
  ref=el.get('href') or el.get('src')
  if not ref:continue
  u=urlsplit(urljoin(url,ref))
  if u.netloc not in ('www.haulbrosmoving.com','haulbrosmoving.com'):continue
  t=target(u.geturl())
  if not t.exists():error('broken reference: '+ref);continue
  if el.name=='a' and t in soups:
   dest=soups[t];c=dest.find('link',rel='canonical');d=c.get('href') if c else u.geturl().split('#')[0]
   if d!=url:incoming[d]+=1
   if u.fragment and not dest.find(id=unquote(u.fragment)) and not dest.find('a',attrs={'name':unquote(u.fragment)}):error('broken fragment: '+ref)
   if dest.find('meta',attrs={'http-equiv':lambda x:x and x.lower()=='refresh'}):error('link via redirect: '+ref)
 if 'cdn.tailwindcss.com' in p.read_text():error('runtime CSS dependency')
 report.append({'url':url,'file':str(p.relative_to(ROOT)),'issues':issues})
for kind,values in [('title',titles),('description',descs)]:
 for text,count in values.items():
  if count>1:errors.append('duplicate '+kind+': '+text)
for url in urls:
 if url!=BASE and not incoming[url]:errors.append('orphan: '+url)
for p in image_paths:
 try:
  with Image.open(p) as im:im.verify()
 except Exception:errors.append('invalid image: '+str(p.relative_to(ROOT)))
for name in ('customer-portal/index.html','customer-portal/auth-callback.html'):
 s=soups[ROOT/name]
 if not any('noindex' in m.get('content','') for m in s.find_all('meta',attrs={'name':'robots'})):errors.append('private page must remain noindex: '+name)
summary={'public_pages':len(urls),'unique_images_checked':len(image_paths),'orphan_pages':sum(url!=BASE and not incoming[url] for url in urls),'errors':errors,'pages':report}
(ROOT/args.report).write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='pages'},indent=2));raise SystemExit(bool(errors))
