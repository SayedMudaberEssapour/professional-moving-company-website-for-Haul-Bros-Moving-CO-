"""Apply owner-supplied case studies; no job dates, invoices or ratings invented."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re,html,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];BASE='https://www.haulbrosmoving.com/';DATE='2026-12-11'
CASES=[{'slug':'stafford-to-dale-city-house-move','cities':['Stafford','Dale City'],'headline':'Full-Service 5-Bedroom House Move from Stafford to Dale City, VA','title':'5-Bedroom Move: Stafford to Dale City | Haul Bros','description':'See how Haul Bros moved a five-bedroom home from Stafford to Dale City with five movers, two 26-ft trucks, full packing and PODS unloading.','short':'Stafford to Dale City: five-bedroom move','summary':'Haul Bros Moving Co LLC completed a full-service five-bedroom residential relocation from Stafford to Dale City, Virginia, using five professional movers and two 26-foot moving trucks. The project also included unloading two 16-foot PODS containers. The customer left a five-star Google review praising our attention to detail, careful handling, packing skills, professionalism and fair pricing.','details':[('Pickup','Stafford, VA'),('Destination','Dale City, VA'),('Home size','Five bedrooms'),('Crew','Five professional movers'),('Equipment','Two 26-foot moving trucks'),('Service','Full-service packing, loading, transportation, unloading and unpacking'),('Additional service','Unloading two 16-foot PODS containers'),('Customer feedback','Five-star Google review'),('Hourly package','$795 for first two hours; $295 each additional hour')],'sections':[
('The challenge: a large home and two portable storage containers',['A five-bedroom move calls for careful coordination across packing, furniture handling, truck loading, transportation and delivery. Unloading two additional containers makes it especially important to organize the work and allocate sufficient crew and truck capacity.']),
('The Haul Bros approach',['We assigned five movers and two 26-foot trucks to support the relocation. Our full-service approach covered packing, loading, transportation, unloading and unpacking, alongside the PODS unloading.','We take particular pride in bringing professional care to complex residential moves. This project’s combination of substantial truck capacity, full-service packing and container unloading demonstrates the flexibility of our local moving team.']),
('How much did the five-mover package cost?',['The hourly package for this particular project was $795 for the first two hours and $295 for each additional hour. The table below illustrates that package; it does not show the customer’s final invoice.']),
('The result: five-star customer feedback',['The customer awarded Haul Bros five stars on Google, highlighting attention to detail, careful handling, professional packing, professionalism and fair pricing. This is a paraphrase of customer feedback rather than a verbatim quotation.','For our team, this feedback reinforces what matters most: treating belongings with care, communicating professionally and making large moves easier to manage.'])],
'faq':[('Can Haul Bros move a five-bedroom house from Stafford to Dale City?','Yes. We tailor crew size, truck capacity, packing and unloading to the inventory and access requirements. This project used five movers and two 26-foot trucks.'),('Does Haul Bros unload PODS containers?','Yes. Our team can assist with loading and unloading portable storage containers, including multiple containers, based on the requested scope.'),('Can I book full-service packing and unpacking?','Yes. Explore our <a href="/packing-services/">professional packing services</a> and confirm the packing and unpacking scope in your written estimate.')],
'pricing':{'minimum':795,'hourly':295,'hours':[2,4,6,8,10]}},
{'slug':'arlington-to-springfield-storage-move','cities':['Arlington','Springfield'],'headline':'20×30 Storage Unit Move from Arlington to Springfield, VA','title':'20×30 Storage Move: Arlington to Springfield | Haul Bros','description':'Haul Bros relocated a 20×30 storage unit from Arlington to Springfield, VA, with four professional movers and two 26-foot moving trucks.','short':'Arlington to Springfield: 20×30 storage move','summary':'Haul Bros Moving Co LLC completed a large 20-by-30-foot storage unit relocation from Arlington to Springfield, Virginia, using four professional movers and two 26-foot moving trucks. The project highlights our ability to support substantial storage relocations across Northern Virginia.','details':[('Origin','Arlington, VA'),('Destination','Springfield, VA'),('Storage unit size','20 × 30 feet (600 square feet)'),('Crew','Four professional movers'),('Equipment','Two 26-foot moving trucks'),('Service','Storage unit relocation'),('Pricing','Customized written hourly estimate')],'sections':[
('The challenge: relocating a large storage unit',['A 600-square-foot storage unit can contain a substantial volume of belongings. Successful relocation depends on inventory, efficient truck loading, careful handling and coordination around facility access.']),
('The Haul Bros approach',['For this project, we assigned four professional movers and two 26-foot trucks. The crew provided moving assistance and transportation between Arlington and Springfield.','We take pride in matching our equipment and team to each customer’s needs. The two-truck setup demonstrates our ability to accommodate larger-scale storage moving projects rather than treating every storage unit as a small move. Our focus is on careful handling, professional service and clear communication.']),
('How much does a 20×30 storage unit move cost?',['Haul Bros generally prices local moves by crew size and time, with truck requirements and any additional services confirmed in a written estimate. Our published four-mover, one-truck package starts at $695 for the first two hours and $249 per additional hour. That is a reference rate only, not the confirmed price for this two-truck project.','The final estimate depends on inventory, facility access, walking distance, truck requirements and moving time. See our <a href="/pricing/">current moving rates</a>.']),
('Why choose Haul Bros for large storage moves?',['As a Woodbridge-based company serving Northern Virginia, we can provide moving assistance between storage facilities, residential properties and other delivery locations. This completed Arlington-to-Springfield project demonstrates the practical value of matching crew size and truck capacity to the scope of a move.'])],
'faq':[('How large is a 20×30 storage unit?','A 20-by-30-foot unit has 600 square feet of floor area. Actual usable volume depends on ceiling height, layout and how belongings are stored.'),('How many movers are needed for a 20×30 unit?','This project used four movers and two 26-foot trucks. Other moves may require a different setup depending on inventory and access.'),('Can Haul Bros relocate belongings between storage facilities?','Yes. Learn more about our <a href="/storage-solutions/">storage moving and coordination services</a>. Storage rental itself should be confirmed separately with the facility.')]}]
for c in CASES:c['url']='/case-studies/'+c['slug']+'/'
lookup={c['url']:c for c in CASES};rows=json.loads((R/'scripts/priority-city-clusters.json').read_text());changed=set()
def file(url):return R/url.strip('/')/'index.html'
def e(s):return html.escape(s,quote=True)
def a(url,t):return '<a href="'+e(url)+'">'+e(t)+'</a>'
def p(t):return '<p>'+t+'</p>'
def table(caption,heads,rows):return '<div class="table-scroll" tabindex="0" role="region" aria-label="'+e(caption)+'"><table><caption>'+e(caption)+'</caption><thead><tr>'+''.join('<th scope="col">'+e(h)+'</th>' for h in heads)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(('<th scope="row">' if i==0 else '<td>')+e(v)+('</th>' if i==0 else '</td>') for i,v in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
def meta(s,c):
 s=re.sub(r'<title>.*?</title>','<title>'+e(c['title'])+'</title>',s,count=1,flags=re.S)
 for k,v in {'description':c['description'],'og:title':c['title'],'og:description':c['description'],'og:url':BASE+c['url'].lstrip('/'),'twitter:title':c['title'],'twitter:description':c['description']}.items():s=re.sub(r'(<meta\b[^>]*(?:name|property)="'+re.escape(k)+r'"[^>]*content=")[^"]*',lambda m:m[1]+e(v),s,count=1)
 s=re.sub(r'(<link\b[^>]*rel="canonical"[^>]*href=")[^"]*',lambda m:m[1]+BASE+c['url'].lstrip('/'),s,count=1);return s
# Read the original editorial shell before replacing either case study.
template=file(CASES[0]['url']).read_text();soup=BeautifulSoup(template,'html.parser');oldurl=BASE+CASES[0]['url'].lstrip('/')
for c in CASES:
 body='<div class="guide-quick-answer">'+p(e(c['summary']))+'</div>'+p('Company fleet photography shown above is illustrative; it is not presented as an original photo of this project.')
 toc=[]
 def section(h,b):
  id=re.sub('[^a-z0-9]+','-',h.lower()).strip('-');toc.append((id,h));return '<section><h2 id="'+id+'">'+e(h)+'</h2>'+b+'</section>'
 body+=section('Project at a glance',table('Project information',['Detail','Project information'],c['details']))
 for h,paras in c['sections']:
  text=''.join(p(t) for t in paras)
  if c.get('pricing') and h.startswith('How much'):
   q=c['pricing'];data=[(str(t)+' hours',f'${q["minimum"]+(t-2)*q["hourly"]:,}') for t in q['hours']];text+=table('Illustrative five-mover two-truck package charges',['Billable time','Estimated package charge'],data)+p('These are illustrative package calculations, not the customer’s final invoice. Confirm materials, extra services, applicable charges and current rates in a written estimate. This project-specific package does not replace the published one-truck packages.')
  body+=section(h,text)
 body+=section('Frequently asked questions',''.join('<h3>'+e(q)+'</h3>'+p(ans) for q,ans in c['faq']))
 related=[]
 for city in c['cities']:
  r=next(r for r in rows if r['city']==city)
  related.extend((r[k],city+' '+label) for k,label in [('service','moving services'),('cost','moving costs'),('relocation','relocation planning')])
 body+=section('Plan your Northern Virginia relocation',p('Explore '+', '.join(a(u,t) for u,t in related)+', '+a('/services/','complete moving services')+' and '+a('/pricing/','current moving rates')+'.')+p(a('#blog-quote','Request a free written estimate')+' or '+a('tel:+15718991919','call (571) 899-1919')+'. Haul Bros Moving Co LLC is based in Woodbridge, Virginia. USDOT #4497497.'))
 hero=str(soup.select_one('.blog-photo-hero'));hero=hero.replace(soup.h1.get_text(),e(c['headline'])).replace(oldurl,BASE+c['url'].lstrip('/'));hero=re.sub(r'<p class="hero-description">.*?</p>','<p class="hero-description">'+e(c['description'])+'</p>',hero,count=1);hero=re.sub(r'<p class="byline">.*?</p>','<p class="byline">By Sayed E, Founder of Haul Bros Moving Co LLC · <time datetime="'+DATE+'">December 11, 2026</time></p>',hero,count=1)
 side='<aside class="unified-guide-sidebar"><nav class="guide-toc" aria-label="In this case study"><h2>In this case study</h2><ol>'+''.join('<li>'+a('#'+i,t)+'</li>' for i,t in toc)+'</ol></nav><div class="guide-quote-card"><h2>Plan your move</h2>'+p('Share your actual inventory, addresses and access needs for a written estimate.')+a('#blog-quote','Request an estimate')+'</div></aside>'
 main='<main id="main" class="unified-blog"><nav class="crumbs" aria-label="Breadcrumb">'+a('/','Home')+' / '+a('/case-studies/','Case Studies')+' / '+e(c['short'])+'</nav>'+hero+'<div class="unified-blog-grid"><article class="prose-guide">'+body+'</article>'+side+'</div></main>'
 s=re.sub(r'<main\b.*?</main>',lambda m:main,template,count=1,flags=re.S);s=meta(s,c)
 full=BASE+c['url'].lstrip('/');graph={'@context':'https://schema.org','@graph':[{'@type':'WebPage','@id':full+'#webpage','url':full,'name':c['headline'],'description':c['description'],'dateModified':DATE,'inLanguage':'en-US','isPartOf':{'@id':BASE+'#website'},'mainEntity':{'@id':full+'#article'}},{'@type':'Article','@id':full+'#article','url':full,'headline':c['headline'],'description':c['description'],'mainEntityOfPage':{'@id':full+'#webpage'},'datePublished':DATE,'dateModified':DATE,'author':{'@type':'Person','name':'Sayed E','jobTitle':'Founder','worksFor':{'@id':BASE+'#organization'}},'publisher':{'@id':BASE+'#organization'},'image':BASE+'blog/moving-cost-dumfries-va/assets/haul-bros-fleet-team-sunset.webp','inLanguage':'en-US'},{'@type':'BreadcrumbList','@id':full+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':BASE},{'@type':'ListItem','position':2,'name':'Case Studies','item':BASE+'case-studies/'},{'@type':'ListItem','position':3,'name':c['headline'],'item':full}]}]}
 s=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(graph,indent=2,ensure_ascii=False)+'</script>',s,count=1,flags=re.S);dest=file(c['url']);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s);changed.add(c['url'])
# Case-study directory reuses the styled local-guide directory shell.
s=(R/'moving-guides/index.html').read_text();main='<main id="main" class="unified-blog city-guide-directory"><article class="prose-guide"><h1>Haul Bros moving case studies</h1>'+p('Explore completed residential and storage relocations described by Sayed E, Founder of Haul Bros Moving Co LLC. Crew and equipment reflect each project; estimates for a new move depend on its own scope.')+'<section><h2>Completed moving projects</h2>'+''.join('<div class="city-guide-card"><h3>'+a(c['url'],c['headline'])+'</h3>'+p(e(c['description']))+'</div>' for c in CASES)+'</section>'+p(a('/moving-guides/','Find moving guides for your city')+' · '+a('/contact/','Request a written estimate'))+'</article></main>';s=re.sub(r'<main\b.*?</main>',lambda m:main,s,count=1,flags=re.S);s=meta(s,{'title':'Moving Case Studies | Haul Bros Moving Co LLC','description':'Explore Haul Bros residential and storage moving projects, including Stafford to Dale City and Arlington to Springfield.','url':'/case-studies/'})
graph={'@context':'https://schema.org','@graph':[{'@type':'WebPage','@id':BASE+'case-studies/#webpage','url':BASE+'case-studies/','name':'Haul Bros moving case studies','description':'Completed residential and storage relocations.','inLanguage':'en-US','dateModified':DATE,'isPartOf':{'@id':BASE+'#website'}},{'@type':'BreadcrumbList','@id':BASE+'case-studies/#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':BASE},{'@type':'ListItem','position':2,'name':'Case Studies','item':BASE+'case-studies/'}]}]};s=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(graph,indent=2)+'</script>',s,count=1,flags=re.S);file('/case-studies/').write_text(s);changed.add('/case-studies/')
# City clusters: use the correct project label for each endpoint.
for r in rows:
 relevant=[c for c in CASES if r['city'] in c['cities']]
 if not relevant:continue
 r['case_studies']=[c['url'] for c in relevant];r['case_study_status']='owner-supplied completed move with crew and truck details'
 for key in ['service','cost','relocation']:
  dest=file(r[key]);s=dest.read_text();bs=BeautifulSoup(s,'html.parser');panel=bs.select_one('.priority-city-cluster');assert panel
  for link in panel.find_all('a'):
   if link.get('href','').startswith('/case-studies/'):link.find_parent('li').decompose()
  for c in relevant:
   li=bs.new_tag('li');link=bs.new_tag('a',href=c['url']);link.string=c['short'];li.append(link);panel.ul.append(li)
  s=re.sub(r'<!-- priority-city-cluster:start -->.*?<!-- priority-city-cluster:end -->',lambda m:'<!-- priority-city-cluster:start -->'+str(panel)+'<!-- priority-city-cluster:end -->',s,count=1,flags=re.S);dest.write_text(s);changed.add(r[key])
(R/'scripts/priority-city-clusters.json').write_text(json.dumps(rows,indent=2)+'\n')
# Add both projects to the main guide directory and correct project links per city.
dest=R/'moving-guides/index.html';s=dest.read_text();bs=BeautifulSoup(s,'html.parser')
for card in bs.select('.city-guide-card'):
 r=next((r for r in rows if card.h3 and card.h3.get_text()==r['city']),None)
 if not r:continue
 for link in list(card.find_all('a')):
  if link.get('href','').startswith('/case-studies/'):link.find_parent('li').decompose()
 for u in r['case_studies']:
  li=bs.new_tag('li');link=bs.new_tag('a',href=u);link.string=lookup[u]['short'];li.append(link);card.ul.append(li)
# Replace only the main to avoid reformatting the shared shell.
main=str(bs.select_one('main'));s=re.sub(r'<main\b.*?</main>',lambda m:main,s,count=1,flags=re.S);s=s.replace('</article>',p(a('/case-studies/','Browse all moving case studies'))+'</article>',1) if 'Browse all moving case studies' not in s else s;dest.write_text(s);changed.add('/moving-guides/')
# Blog discovery: update the existing house-move card and add the storage card.
dest=R/'blog/index.html';s=dest.read_text();sample=next(re.finditer(r'<article\b.*?</article>',s,re.S))[0];cards=[]
for c in CASES:
 found=[m for m in re.finditer(r'<article\b.*?</article>',s,re.S) if 'href="'+c['url']+'"' in m[0]];bs=BeautifulSoup(found[0][0] if found else sample,'html.parser');card=bs.article;card.h3.string=c['title'];card.p.string=c['description'];card['data-search-title']=c['title'];card['data-search-excerpt']=c['description'];card['data-search']=c['title']+' '+c['description'];card.time['datetime']=DATE;card.time.string='December 11, 2026'
 for link in card.find_all('a'):
  if link.get('href','').startswith(('/blog/','/case-studies/')):link['href']=c['url']
 cards.append(str(card))
 for m in reversed(found):s=s[:m.start()]+s[m.end():]
at=re.search(r'<article\b',s).start();s=s[:at]+'\n'.join(cards)+'\n'+s[at:];dest.write_text(s);changed.add('/blog/')
# Inventory and sitemap include the actual canonical pages and Article schema.
inv=R/'docs/schema-inventory.json';d=json.loads(inv.read_text());known={r['file']:r for r in d['pages']}
for u in changed:
 rel=str(file(u).relative_to(R));bs=BeautifulSoup(file(u).read_text(),'html.parser');nodes=json.loads(bs.find('script',type='application/ld+json').string)['@graph'];entry={'file':rel,'url':BASE+u.lstrip('/'),'types':[n['@type'] for n in nodes]}
 if rel in known:known[rel].update(entry)
 else:d['pages'].append(entry)
d['pages'].sort(key=lambda x:x['file']);inv.write_text(json.dumps(d,indent=2)+'\n')
ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);tree=ET.parse(R/'sitemap.xml');known={n.findtext('{'+ns+'}loc'):n for n in tree.getroot()}
for u in changed:
 full=BASE+u.lstrip('/');n=known.get(full)
 if n is None:n=ET.SubElement(tree.getroot(),'{'+ns+'}url');ET.SubElement(n,'{'+ns+'}loc').text=full
 dt=n.find('{'+ns+'}lastmod')
 if dt is None:dt=ET.SubElement(n,'{'+ns+'}lastmod')
 dt.text=DATE
ET.indent(tree,space='  ');tree.write(R/'sitemap.xml',encoding='UTF-8',xml_declaration=True)
statusfile=R/'docs/priority-city-cluster-status.json';status=json.loads(statusfile.read_text());status['clusters']=rows;status['case_studies']=2;status['case_study_cities']=4;statusfile.write_text(json.dumps(status,indent=2)+'\n')
(R/'docs/moving-case-study-records-2026-12-11.json').write_text(json.dumps({'source':'Owner-supplied project descriptions in this chat on December 11, 2026','project_dates':'not supplied','original_project_photos':'not supplied','direct_review_link':'not supplied','review_markup':False,'cases':CASES},indent=2,ensure_ascii=False)+'\n')
print('Updated two case studies, case-study directory, four city clusters, blog discovery, schema inventory and sitemap.')
