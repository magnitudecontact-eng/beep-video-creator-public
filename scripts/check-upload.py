#!/usr/bin/env python3
"""Check the actual upload limits, including extracted ZIP member bytes."""
from pathlib import Path
import argparse,json,zipfile
p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--skill',type=Path);g.add_argument('--archive',type=Path);a=p.parse_args()
if a.archive:
 with zipfile.ZipFile(a.archive) as z:
  assert z.testzip() is None;items=z.infolist();expanded=sum(x.file_size for x in items);assert all(not Path(x.filename).is_absolute() and '..' not in Path(x.filename).parts for x in items);assert not any(x.filename.endswith(('.zip','.skill')) for x in items)
 compressed=a.archive.stat().st_size;assert compressed<20000000
else:
 items=[x for x in a.skill.rglob('*') if x.is_file() and not {'__pycache__','.DS_Store','node_modules'}.intersection(x.relative_to(a.skill).parts)];expanded=sum(x.stat().st_size for x in items);compressed=None;assert (a.skill/'SKILL.md').is_file();assert not (a.skill/'assets/upstream').exists(),'Production sources belong in the deferred runtime'
assert len(items)<=180,len(items)
assert expanded<25000000,expanded
print(json.dumps({'passed':True,'compressed_bytes':compressed,'file_count':len(items),'file_limit':200,'uncompressed_bytes':expanded,'platform_limit_bytes':30000000,'safety_budget_bytes':25000000},indent=2))
