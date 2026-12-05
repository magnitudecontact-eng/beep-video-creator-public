#!/usr/bin/env python3
"""Resolve the complete public production runtime outside the upload-limited skill folder."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,importlib.util,json,os,shutil,tempfile,time
ROOT=Path(__file__).resolve().parents[1]
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def checked(base,rows):
 for row in rows:
  rel=PurePosixPath(row['path'])
  if rel.is_absolute() or '..' in rel.parts or '\\' in row['path']:raise ValueError('Unsafe runtime manifest path')
 return all((base/r['path']).is_file() and (base/r['path']).stat().st_size==r['bytes'] and digest(base/r['path'])==r['sha256'] for r in rows)
def resolve_runtime(root=ROOT,cache=None,archive=None):
 root=Path(root).resolve()
 if os.environ.get('BEEP_UPDATE_MANAGED')!='1' and (root/'scripts/update.py').is_file():
  spec=importlib.util.spec_from_file_location('beep_skill_update',root/'scripts/update.py');up=importlib.util.module_from_spec(spec);spec.loader.exec_module(up)
  state=up.prepare(root=root)
  if state.get('warning'):print(state['warning'],file=__import__('sys').stderr)
  root=Path(state['active_skill_root'])
 record=load(root/'references/runtime-payload.json')
 # Existing complete installations keep their native location and every installed engine.
 if checked(root,record['files']):return root
 cache=Path(cache or os.environ.get('BEEP_RUNTIME_CACHE',str(Path.home()/'.cache/beep-video-creator/runtime'))).resolve();cache.mkdir(parents=True,exist_ok=True)
 corefile=root/'references/install-files.json';core=load(corefile)['files'];identity=digest(corefile)[:20];target=cache/'assembled'/('4.7.2-'+identity);allrows=core+record['files']
 if target.exists():
  if checked(target,allrows):return target
  raise RuntimeError('Runtime cache changed; preserving it. Choose a new BEEP_RUNTIME_CACHE directory.')
 lock=cache/('prepare-'+identity+'.lock');started=time.monotonic()
 while True:
  try:
   fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.close(fd);break
  except FileExistsError:
   if time.monotonic()-started>120:raise RuntimeError('Another runtime preparation holds '+str(lock)+'. Wait for it to finish or inspect that lock.')
   time.sleep(.2)
 try:
  if target.exists():
   if checked(target,allrows):return target
   raise RuntimeError('Runtime cache changed; preserving '+str(target))
  if not checked(root,core):raise RuntimeError('Installed skill files changed or are incomplete; preserving them. Reinstall the original skill or choose a separate installation.')
  spec=importlib.util.spec_from_file_location('beep_public_upstream',root/'scripts/upstream.py');u=importlib.util.module_from_spec(spec);spec.loader.exec_module(u)
  payload=u.fetch(record,cache/'payloads',Path(archive).resolve() if archive else None)
  target.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.TemporaryDirectory(prefix='.beep-assemble-',dir=target.parent) as td:
   stage=Path(td)/'runtime';stage.mkdir()
   for row in core:
    rel=Path(row['path']);dest=stage/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/rel,dest)
   # Keep the install manifest for future maintenance; it does not hash itself.
   shutil.copy2(corefile,stage/'references/install-files.json')
   for row in record['files']:
    rel=Path(row['path']);dest=stage/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(payload/rel,dest)
   if not checked(stage,allrows):raise RuntimeError('Runtime assembly did not pass its file checks')
   stage.rename(target)
  return target
 finally:lock.unlink(missing_ok=True)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['prepare','verify','status'],nargs='?',default='prepare');p.add_argument('--cache',type=Path);p.add_argument('--payload-archive',type=Path);a=p.parse_args();record=load(ROOT/'references/runtime-payload.json')
 if a.command=='status':print(json.dumps({'version':'4.7.2','complete_here':checked(ROOT,record['files']),'runtime_download_bytes':record['bytes'],'runtime_url':record['url'],'gallery':'https://magnitudecontact-eng.github.io/beep-video-styles/'},indent=2));return
 resolved=resolve_runtime(ROOT,a.cache,a.payload_archive)
 if a.command=='verify':print(json.dumps({'passed':checked(resolved,record['files']),'runtime':str(resolved),'runtime_files':len(record['files']),'private_GitHub_access_required':False},indent=2))
 else:print(resolved)
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,RuntimeError) as e:raise SystemExit(str(e))
