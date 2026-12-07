"""Generate deduplicated WebP assets and responsive variants; retain legacy image URLs.
Run with the packages in scripts/requirements-seo.txt. Existing originals are preserved.
"""
from pathlib import Path
from PIL import Image,ImageOps
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit,urljoin,unquote
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/optimized';OUT.mkdir(exist_ok=True)
files=[p for p in ROOT.rglob('*') if p.suffix.lower() in ('.png','.jpg','.jpeg','.webp') and 'optimized' not in p.parts and '.git' not in p.parts and 'node_modules' not in p.parts]
groups={}
for p in files:groups.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(),[]).append(p)
def make(pair):
 digest,paths=pair;p=paths[0]
 name=re.sub(r'[^a-z0-9]+','-',p.stem.lower()).strip('-')+'-'+digest[:8]
 im=ImageOps.exif_transpose(Image.open(p));im=im.convert('RGBA' if 'A' in im.getbands() else 'RGB')
 im.thumbnail((1920,1920),Image.Resampling.LANCZOS)
 dest=OUT/(name+'.webp');im.save(dest,'WEBP',quality=82,method=6)
 variants=[]
 for w in (480,960):
  if im.width>w*1.15:
   small=im.copy();small.thumbnail((w,1920),Image.Resampling.LANCZOS);f=OUT/(name+'-'+str(w)+'.webp');small.save(f,'WEBP',quality=80,method=6);variants.append([str(f.relative_to(ROOT)),small.width])
 variants.append([str(dest.relative_to(ROOT)),im.width])
 return paths,{'optimized':str(dest.relative_to(ROOT)),'width':im.width,'height':im.height,'variants':variants,'bytes':dest.stat().st_size,'original_bytes':p.stat().st_size}
manifest={}
for paths,info in ThreadPoolExecutor(max_workers=4).map(make,groups.items()):
 for p in paths:manifest[str(p.relative_to(ROOT))]=info
(ROOT/'docs/image-optimization.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'original_files':len(files),'unique_images':len(groups),'original_bytes':sum(p.stat().st_size for p in files),'optimized_unique_bytes':sum(v['bytes'] for _,v in {v['optimized']:v for v in manifest.values()}.items())}))
