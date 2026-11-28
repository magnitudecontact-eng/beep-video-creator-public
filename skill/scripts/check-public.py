#!/usr/bin/env python3
"""Portable integrity check for the small public skill; Python standard library only."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
from beep_runtime import resolve_runtime
ROOT=resolve_runtime(ROOT)
rows=json.loads((ROOT/'references/upstream-delivery-inventory.json').read_text(encoding='utf-8'));checked=0
for r in rows:
 if r['delivery'] in ['bundled-core','bundled-alias']:
  p=ROOT/'assets/upstream'/r['source']/r.get('bundled_target',r['path'])
  assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r['path'];checked+=1
catalogue=json.loads((ROOT/'references/integrated-catalogue.json').read_text(encoding='utf-8'));assert len(catalogue['entries'])==777;assert len(catalogue['archived_entries'])==66
for r in catalogue['archived_entries']:assert (ROOT/r['native_source']).is_file(),r['native_source']
assert len(rows)==4374 and checked==2131
print(json.dumps({'passed':True,'all_files_accounted_for':len(rows),'core_paths_verified':checked,'new_active_entries':777,'compatibility_demos':66},indent=2))
