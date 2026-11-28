#!/usr/bin/env python3
"""Check English presentation, complete Motion Prompt coverage and unchanged native sources."""
from pathlib import Path
import json,re,hashlib
R=Path(__file__).resolve().parents[1]
from beep_runtime import resolve_runtime
R=resolve_runtime(R);B=R/'assets/bundles/motion-prompt';catalog=json.loads((B/'api/v1/catalog.json').read_text(encoding='utf-8'));assert catalog['count']==264 and len(catalog['packs'])==11
assert {e['id'] for e in catalog['elements']}=={f'{n:03}' for n in range(1,265)}
main=json.loads((R/'assets/gallery-ui/catalogue.json').read_text(encoding='utf-8'));assert {r['uid'] for r in main if r['source']=='motion-prompt'}=={'move/'+e['id'] for e in catalog['elements']}
assert all(not r.get('media') or r['media'].startswith('https://') for r in main),'Packaged previews must use public media URLs'
translated=json.loads((R/'references/integrated-catalogue.json').read_text(encoding='utf-8'));assert len(translated['entries'])==777 and len(translated['archived_entries'])==66
cjk=re.compile('[\u3400-\u9fff\u3040-\u30ff]')
for row in translated['entries']:
 for k in ['name','summary','use','duration','energy','category','status']:assert not cjk.search(str(row.get(k,''))),(row['id'],k)
for row in main:
 if row['source']=='motion-prompt':
  for k in ['name','look','best_for','needs','preview_note']:assert not cjk.search(str(row.get(k,''))),(row['uid'],k)
manifest=json.loads((R/'references/motion-prompt-source.json').read_text(encoding='utf-8'));checked=0
for f in manifest['files']:
 rel=f['path']
 if rel.split('/')[0] in ['api','packs','skills','assets','tools'] and not (rel.startswith('assets/preview-') and rel.endswith('.gif')):
  p=B/rel;assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],rel;checked+=1
for pack in catalog['packs']:assert (B/'packs'/pack['pack']/'pack.en.js').is_file()
assert len(json.loads((R/'assets/gallery-ui/extensions/implementation.json').read_text()))==150
print(json.dumps({'passed':True,'motion_examples':264,'packs':11,'English_shot_guides':150,'English_catalogue_rows':777,'preserved_original_source_files_verified':checked,'legacy_compatibility_entries':66},indent=2))
