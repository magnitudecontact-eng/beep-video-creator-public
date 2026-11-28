#!/usr/bin/env python3
from pathlib import Path
import argparse,importlib.util,json,shutil
ROOT=Path(__file__).resolve().parents[1]/'skill'
p=argparse.ArgumentParser(description='Copy a pinned source into a new writable runtime. Does not execute hooks or installers.');p.add_argument('source');p.add_argument('destination',type=Path);p.add_argument('--full',action='store_true');p.add_argument('--cache',type=Path,default=Path.home()/'.cache/beep-video-creator/upstream');a=p.parse_args()
manifest=ROOT/'references/upstream-manifests'/(a.source+'.json')
if not manifest.is_file():p.error('Unknown source; use upstream.py list')
if a.destination.exists():p.error('Destination exists; preserving it')
src=ROOT/'assets/upstream'/a.source
if not a.full:
 from beep_runtime import resolve_runtime
 ROOT=resolve_runtime(ROOT)
 src=ROOT/'assets/upstream'/a.source
if a.full:
 spec=importlib.util.spec_from_file_location('beep_upstream',ROOT/'scripts/upstream.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);src=m.fetch(json.loads(manifest.read_text(encoding='utf-8')),a.cache)
shutil.copytree(src,a.destination)
if not a.full:
 for r in json.loads((ROOT/'references/upstream-aliases.json').read_text(encoding='utf-8')):
  if r['source']==a.source:
   target=a.destination/r['path'];target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src/r['target'],target)
print(a.destination.resolve())
