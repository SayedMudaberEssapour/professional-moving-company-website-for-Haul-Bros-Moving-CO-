"""Improve local service language without keyword lists, new offices or URL migrations.
Local-only authoring helper. Does not submit indexing requests, commit or publish.
"""
from pathlib import Path
from urllib.parse import urlsplit
import re,json,html,csv,xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1];DATE='2026-12-09';BASE='https://www.haulbrosmoving.com/'
entries=[r for r in json.loads((ROOT/'docs/schema-inventory.json').read_text())['pages'] if r['file'].startswith('Locations/')]
facts={r['stem']:r for r in json.loads((ROOT/'scripts/location-facts.json').read_text())}
overrides=json.loads((ROOT/'scripts/local-search-overrides.json').read_text())
facts.update(overrides)
report=[]
def esc(s):return html.escape(s,quote=True)
def tag_text(s,tag,id,text):
 pattern=rf'(<{tag}\b[^>]*id="{re.escape(id)}"[^>]*>).*?(</{tag}>)'
 return re.sub(pattern,lambda m:m[1]+text+m[2],s,count=1,flags=re.S)
for entry in entries:
 p=ROOT/entry['file'];s=p.read_text();before=s;soup=BeautifulSoup(s,'html.parser');stem=p.parent.name
 row=facts.get(stem,{'name':'Stafford','state':'VA'})
 city='Washington, DC' if row['state']=='DC' else row['name'];state=row['state'];label=city if state=='DC' else city+', '+state
 h1='Local Movers in '+label;title=h1+' | Haul Bros Moving Company'
 description=f'Moving within {label}? Plan local movers, packing and storage with Haul Bros. Request a written estimate for your inventory, date and property access.'
 s=re.sub(r'<title>.*?</title>','<title>'+esc(title)+'</title>',s,count=1,flags=re.S)
 s=re.sub(r'(<h1\b[^>]*>).*?(</h1>)',lambda m:m[1]+esc(h1)+m[2],s,count=1,flags=re.S)
 for kind,name,value in [('name','description',description),('property','og:title',title),('property','og:description',description),('name','twitter:title',title),('name','twitter:description',description)]:
  pattern=rf'(<meta\b[^>]*{kind}="{re.escape(name)}"[^>]*content=")[^"]*'
  s,n=re.subn(pattern,lambda m:m[1]+esc(value),s,count=1);assert n==1,(p,name)
 oldhero=soup.h1.find_next('p')
 hero=f'Moving within {city}, to the area or away? Plan your local move, packing and property access with Haul Bros. Share both addresses for a written moving estimate.'
 # This is the existing hero paragraph; preserve its styling and position.
 oldtag=str(oldhero)
 # Source formatting may differ from BeautifulSoup; match its exact text instead.
 s=s.replace(esc(oldhero.get_text(' ',strip=True)),esc(hero),1)
 intro=soup.select_one('.location-intro > p')
 introcopy=(f'Looking for a moving company in {label}? Haul Bros Moving Co LLC reviews local home, apartment and business moves based on your inventory, addresses and access requirements. '
            + ('Our business is based in Woodbridge, Virginia.' if stem=='woodbridge-movers' else f'Our business is based in Woodbridge, Virginia, and this page covers moving-service planning for {city}.'))
 s=re.sub(r'(<div class="location-intro">\s*<p>).*?(</p>)',lambda m:m[1]+esc(introcopy)+m[2],s,count=1,flags=re.S)
 # Stafford had no entry in the earlier locality fact file; use its reviewed county GIS reference.
 if stem in overrides:
  area=esc(row['areas'])+' '+esc(row['roads'])
  reference=row['sources'][0]
  area+=' <a href="'+esc(reference[1])+'">'+esc(reference[0])+'</a>.'
  s=re.sub(r'(<section class="location-copy-section"><h2>Moving (?:access and local planning in Stafford|within Stafford: local access and planning)</h2><p>).*?(</p>)',lambda m:m[1]+area+m[2],s,count=1,flags=re.S)
 # Existing local geography and property advice remain intact, with a clearer local-move heading.
 s=s.replace('Moving access and local planning in '+esc(row['name']), 'Moving within '+esc(city)+': local access and planning',1)
 s=re.sub(r'(<section id="services" class="location-copy-section"><h2>).*?(</h2>)',lambda m:m[1]+'Local moving services in '+esc(city)+m[2],s,count=1,flags=re.S)
 # Service links explain the scope instead of inserting a visible keyword directory.
 s=s.replace('Our <a href="/local-movers/">local moving services</a> cover planning for loading, transport, unloading and placement.',
             'Our <a href="/local-movers/">local movers</a> can plan loading, transport, unloading and placement for moves within '+esc(city)+' or between nearby communities.',1)
 s=s.replace('<h3>Home, townhouse and apartment moving</h3>','<h3>House, townhouse and apartment movers</h3>',1)
 s=s.replace('For business moves, provide an inventory and a placement plan, along with building access instructions.',
             'For <a href="/commercial-movers/">office and commercial moving</a>, provide an inventory and a placement plan, along with building access instructions.',1)
 s=s.replace('If you supply the truck or container, ask about loading or unloading help.',
             'If you supply the truck or container, ask about <a href="/services/labor-only-movers/">labor-only loading or unloading help</a>.',1)
 # A short local comparison answer addresses nearby-mover searches with practical selection criteria.
 block=('<h3>How do I compare movers near '+esc(city)+'?</h3><p>When comparing moving companies, ask who will perform the move, what work is included and how the hourly estimate is calculated. Share your inventory and the loading details described above. Confirm crew availability, applicable travel charges and any building requirements in writing before booking.</p>')
 faqmatch=re.search(r'<section id="faq" class="location-copy-section">.*?</section>',s,re.S);assert faqmatch,p
 faq=faqmatch[0]
 if 'How do I compare movers near ' not in faq:faq=faq.replace('</section>',block+'</section>')
 if 'How do I confirm my pickup ZIP code?' not in faq:
  postal=('<h3>How do I confirm my pickup ZIP code?</h3><p>Include the full street address, apartment or unit number, city and ZIP code for both homes. Postal areas do not always match municipal boundaries. Use the <a href="https://tools.usps.com/zip-code-lookup.htm">USPS ZIP Code lookup</a> if needed, then ask Haul Bros to confirm service for the actual addresses and date.</p>')
  faq=faq.replace('</section>',postal+'</section>')
 faq=faq.replace('<h3>Are moves outside Virginia available?</h3>','<h3>Can you help with an interstate move?</h3>')
 s=s[:faqmatch.start()]+faq+s[faqmatch.end():]
 # Correct the old duplicate jurisdiction label; do not imply D.C. is a Virginia locality.
 if state=='DC':s=s.replace('Washington, D.C., DC','Washington, DC').replace('Washington, D.C.','Washington, DC')
 # Keep each form's origin and notification context explicit without changing profile behavior.
 if 'name="source_page"' not in str(soup.find('form',id='quote-form')):
  s=re.sub(r'(<form\b[^>]*id="quote-form"[^>]*>)',lambda m:m[1]+'\n<input type="hidden" name="source_page" value="'+entry['url']+'">',s,count=1)
 s=re.sub(r'(<input\b[^>]*name="_subject"[^>]*value=")[^"]*',lambda m:m[1]+esc(label+' moving estimate'),s,count=1)
 # Schema describes the actual visible service area, not an invented local branch.
 m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',s,re.S);assert m,p
 graph=json.loads(m[2]);nodes=graph.get('@graph',[graph])
 for node in nodes:
  if node.get('@type')=='WebPage':node.update(name=h1,description=description,dateModified=DATE)
  if node.get('@type')=='Service':
   node.update(name='Local moving services in '+label,description=description,serviceType='Local moving services',areaServed={'@type':'Place','name':label})
  if node.get('@type')=='BreadcrumbList':node['itemListElement'][-1]['name']=h1
 s=s[:m.start()]+m[1]+'\n'+json.dumps(graph,indent=2,ensure_ascii=False)+'\n'+m[3]+s[m.end():]
 assert len(BeautifulSoup(s,'html.parser').find_all('h1'))==1,p
 p.write_text(s)
 report.append({'file':entry['file'],'url':entry['url'],'location':label,'title':title,'primary_intent':'local movers in '+label,'supporting_intents':['moving company in '+label,'moving within '+city,'movers near '+city,'apartment movers in '+city,'packing services in '+city],'local_geography_retained':stem in facts,'new_postal_codes_claimed':False,'updated_locally':True})
# These pages received substantive service-content changes; record the real date.
NS='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',NS);tree=ET.parse(ROOT/'sitemap.xml');locurls={r['url'] for r in report}
for node in tree.getroot():
 if node.findtext('{'+NS+'}loc') in locurls:
  modified=node.find('{'+NS+'}lastmod')
  if modified is None:modified=ET.SubElement(node,'{'+NS+'}lastmod')
  modified.text=DATE
ET.indent(tree,space='  ');tree.write(ROOT/'sitemap.xml',encoding='UTF-8',xml_declaration=True)
(ROOT/'docs/location-search-plan-2026-12-09.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print('Updated',len(report),'location pages. Saved locally; no publishing performed.')
