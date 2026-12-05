#!/usr/bin/env python3
"""Verify public companion download and every native catalogue path."""
from pathlib import Path
import subprocess,sys,json
helper=Path(__file__).resolve().parents[1]/'skill/scripts/segment-zero.py'
def call(*args):return subprocess.check_output([sys.executable,"-X","utf8",str(helper),*args],text=True,encoding='utf-8')
call('install');status=json.loads(call('status'));assert status['passed'] and status['verified_files']==462
visual=Path(status['pack_root'])/'plugin/skills/sz-visual';rows=json.loads(call('catalog'));assert len(rows)==309
for row in rows:
 assert (visual/'engine'/row['module']).is_file(),row['id']
 if row.get('preview'):assert Path(row['preview']).is_file(),row['id']
assert len(json.loads(call('api')))==232
assert json.loads(call('select'))['asset_status']=='verified'
print(json.dumps({'passed':True,'anonymous_pack_download':True,'verified_files':462,'catalogue_paths':309,'native_modules':232,'separately_supplied_archive_required':False}))
