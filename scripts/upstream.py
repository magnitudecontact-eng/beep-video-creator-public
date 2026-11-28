#!/usr/bin/env python3
"""Verified public source downloads; no GitHub account or git client required."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, shutil, stat, sys, tempfile, urllib.request, urllib.parse, zipfile
ROOT=Path(__file__).resolve().parents[1]/'skill'
def digest(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def safe_extract(archive,dest):
 links=[]
 with zipfile.ZipFile(archive) as z:
  for x in z.infolist():
   n=PurePosixPath(x.filename)
   if n.is_absolute() or '..' in n.parts or '\\' in x.filename:raise ValueError('Unsafe ZIP path')
   if x.is_dir():continue
   rel=Path(*n.parts[1:]);p=dest/rel;p.parent.mkdir(parents=True,exist_ok=True)
   if stat.S_ISLNK(x.external_attr>>16):
    target=z.read(x).decode('utf-8');resolved=(p.parent/target).resolve()
    if Path(target).is_absolute() or dest.resolve() not in resolved.parents:raise ValueError('Unsafe ZIP link')
    links.append((p,target));continue
   with z.open(x) as src,p.open('wb') as dst:shutil.copyfileobj(src,dst)
   mode=(x.external_attr>>16)&0o777
   if mode:p.chmod(mode)
  # Materialize internal directory links for Windows portability, after regular files.
  for p,target in links:
   src=(p.parent/target).resolve()
   if not src.exists():raise ValueError('Missing ZIP link target')
   if src.is_dir():shutil.copytree(src,p)
   else:shutil.copy2(src,p)
def verify(dest,record):
 for r in record['files']:
  p=dest/r['path']
  if 'symlink' in r:
   target=(p.parent/r['symlink']).resolve()
   if not p.exists() or not target.exists():return False
   # Links are portable copies; verify every target file against the copy.
   if target.is_dir():
    for f in target.rglob('*'):
     if f.is_file() and (not (p/f.relative_to(target)).is_file() or digest(f)!=digest(p/f.relative_to(target))):return False
   elif digest(p)!=digest(target):return False
  elif not p.is_file() or p.stat().st_size!=r['bytes'] or digest(p)!=r['sha256']:return False
 return True
def fetch(record,cache,archive=None):
 dest=cache/record['id']/record['commit']
 if dest.exists():
  if verify(dest,record):return dest
  raise RuntimeError('Cached source changed; preserving it. Choose a separate --cache directory.')
 dest.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='.beep-fetch-',dir=dest.parent) as td:
  td=Path(td);a=Path(archive) if archive else td/'source.zip'
  if not archive:
   req=urllib.request.Request(record['url'],headers={'User-Agent':'BeepVideoCreator/4.6'})
   with urllib.request.urlopen(req,timeout=90) as response,a.open('wb') as out:shutil.copyfileobj(response,out)
  if a.stat().st_size!=record['bytes'] or digest(a)!=record['sha256']:raise ValueError('Source archive checksum mismatch')
  stage=td/'source';stage.mkdir();safe_extract(a,stage)
  if not verify(stage,record):raise ValueError('Source file verification failed')
  stage.rename(dest)
 return dest
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('command',choices=['list','status','fetch','asset','path','search']);ap.add_argument('id',nargs='?');ap.add_argument('--cache',type=Path,default=Path(os.environ.get('BEEP_UPSTREAM_CACHE',str(Path.home()/'.cache/beep-video-creator/upstream'))));ap.add_argument('--archive',type=Path);ap.add_argument('--file');ap.add_argument('--output',type=Path);ap.add_argument('--include-archived',action='store_true');ap.add_argument('--query',default='');a=ap.parse_args()
 index=json.loads((ROOT/'references/public-upstream-sources.json').read_text(encoding='utf-8'));records={r['id']:r for r in index['sources']}
 if a.command=='search':
  catalogue=json.loads((ROOT/'references/integrated-catalogue.json').read_text(encoding='utf-8'));rows=catalogue['entries']+(catalogue.get('archived_entries',[]) if a.include_archived else []);q=(a.query or a.id or '').casefold();print(json.dumps([r for r in rows if q in json.dumps(r,ensure_ascii=False).casefold()],ensure_ascii=False,indent=2));return
 if a.command=='list':print(json.dumps([{k:r[k] for k in ['id','repository','commit','bytes','sha256']} for r in records.values()],indent=2));return
 if a.id not in records:ap.error('Choose a source ID from list')
 r=records[a.id];record=json.loads((ROOT/'references/upstream-manifests'/(a.id+'.json')).read_text(encoding='utf-8'));dest=a.cache/a.id/r['commit']
 if a.command=='asset':
  row=next((r for r in record['files'] if r['path']==a.file and 'symlink' not in r),None)
  if not row:ap.error('Choose an exact tracked --file from the source manifest')
  output=a.output or a.cache/'partial'/a.id/record['commit']/a.file
  if output.exists():
   if digest(output)==row['sha256']:print(output);return
   raise RuntimeError('Output changed; preserving it. Choose a different --output.')
  url='https://raw.githubusercontent.com/'+record['repository']+'/'+record['commit']+'/'+urllib.parse.quote(a.file,safe='/')
  output.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.TemporaryDirectory(prefix='.beep-asset-',dir=output.parent) as td:
   part=Path(td)/'asset'
   # Retry transport failures through a public mirror of the same pinned commit.
   # Content must still match the original per-file size and SHA-256.
   urls=[url,'https://cdn.jsdelivr.net/gh/'+record['repository']+'@'+record['commit']+'/'+urllib.parse.quote(a.file,safe='/')]
   for index,candidate in enumerate(urls):
    try:
     with urllib.request.urlopen(candidate,timeout=30) as response,part.open('wb') as out:shutil.copyfileobj(response,out)
     break
    except OSError:
     if index==len(urls)-1:raise
   if part.stat().st_size!=row['bytes'] or digest(part)!=row['sha256']:raise ValueError('Asset checksum mismatch')
   part.rename(output)
  print(output);return
 if a.command=='fetch':print(fetch(record,a.cache,a.archive));return
 if a.command=='path' and not (ROOT/'assets/upstream'/a.id).exists():
  from beep_runtime import resolve_runtime
  complete=resolve_runtime(ROOT)
  print(complete/'assets/upstream'/a.id);return
 if a.command=='path':
  print(dest if dest.exists() and verify(dest,record) else ROOT/'assets/upstream'/a.id);return
 print(json.dumps({'source':a.id,'bundled_core':str(ROOT/'assets/upstream'/a.id),'complete_cache':str(dest),'verified_complete':dest.exists() and verify(dest,record)},indent=2))
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,RuntimeError,zipfile.BadZipFile) as e:print(str(e),file=sys.stderr);sys.exit(1)
