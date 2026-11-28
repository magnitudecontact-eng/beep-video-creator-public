#!/usr/bin/env python3
"""Resolve a compatible Beep library from an installation or verified bundle; Python 3 and Docker are host prerequisites."""
import argparse,hashlib,json,os,shutil,stat,subprocess,sys,tempfile,urllib.request,zipfile
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parents[1]
LAUNCHER_VERSION='4.7.0'
VERSION='4.4.0';BASE='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v'+VERSION
STATE=Path(os.environ.get('BEEP_DATA_HOME',str(Path.home()/'.local/share/beep-video-creator')))
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def download(record,cache):
 cache.mkdir(parents=True,exist_ok=True);p=cache/record['name']
 if not record.get('url'):raise RuntimeError('Provide the complete production bundle using --source-archive PATH. Compatible existing installations are reused.')
 if p.is_file() and p.stat().st_size==record['bytes'] and digest(p)==record['sha256']:return p
 tmp=p.with_suffix(p.suffix+'.part');req=urllib.request.Request(record['url'],headers={'User-Agent':'Beep-Video-Creator/'+VERSION})
 try:
  with urllib.request.urlopen(req,timeout=90) as src,tmp.open('wb') as out:shutil.copyfileobj(src,out,1048576)
  if tmp.stat().st_size!=record['bytes'] or digest(tmp)!=record['sha256']:raise RuntimeError('Download checksum mismatch: '+record['name'])
  tmp.replace(p)
 finally:
  if tmp.exists():tmp.unlink()
 return p
def complete(r):return (r/'MANIFEST.json').is_file() and (r/'kits/keyframes-product-demo/runtime.json').is_file()
def verify(r,deep=True):
 m=json.loads((r/'MANIFEST.json').read_text());bad=[]
 for row in m['files']:
  p=r/row['path']
  if not p.is_file() or p.stat().st_size!=row['bytes'] or deep and digest(p)!=row['sha256']:bad.append(row['path'])
 if bad:raise RuntimeError('Library files missing or changed; your installation was preserved: '+str(bad[:8]))
 for d in m.get('empty_dirs',[]):(r/d).mkdir(parents=True,exist_ok=True)
 return m
def extract(archive,dest,cache=None):
 with zipfile.ZipFile(archive) as z:
  prepared=json.loads(z.read('beep-video-creator/references/prepared-asset-download.json'))
  safe=[]
  for x in z.infolist():
   n=PurePosixPath(x.filename)
   if n.is_absolute() or '..' in n.parts or '\\' in x.filename or any(':' in p for p in n.parts) or not n.parts or n.parts[0]!='beep-video-creator' or stat.S_ISLNK(x.external_attr>>16):raise RuntimeError('Unsafe archive member')
   if not x.is_dir():safe.append((x,Path(*n.parts[1:])))
  for x,rel in safe:
   p=dest/rel;p.parent.mkdir(parents=True,exist_ok=True)
   reuse=cache/prepared['name'] if cache is not None and rel.as_posix()=='private-assets/'+prepared['name'] else None
   if reuse is not None and reuse.is_file() and reuse.stat().st_size==prepared['bytes'] and digest(reuse)==prepared['sha256']:
    try:os.link(reuse,p)
    except OSError:shutil.copy2(reuse,p)
   else:
    with z.open(x) as src,p.open('wb') as out:shutil.copyfileobj(src,out,1048576)
   mode=(x.external_attr>>16)&0o777
   if mode:p.chmod(mode)
def release():
 p=ROOT/'references/public-release.json'
 if p.is_file():return json.loads(p.read_text())
 with urllib.request.urlopen(BASE+'/public-release.json',timeout=45) as src:return json.load(src)
def compatible(r):
 try:
  v=tuple(int(x) for x in json.loads((r/'MANIFEST.json').read_text()).get('version','0').split('.'))
  return v>=(4,4,0) and v<(5,0,0)
 except (OSError,ValueError):return False

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('destination',nargs='?');p.add_argument('--deep',action='store_true');p.add_argument('--update',action='store_true');p.add_argument('--install-container',action='store_true');p.add_argument('--doctor',action='store_true');p.add_argument('--source-archive');p.add_argument('--cache',default=str(STATE/'downloads'));a=p.parse_args()
 target=Path(a.destination).expanduser().resolve() if a.destination else STATE/'libraries'/VERSION
 candidates=[target] if a.destination else [ROOT,STATE/'libraries'/VERSION,Path.home()/'.claude/skills/beep-video-creator']
 root=next((r for r in candidates if complete(r) and compatible(r)),None)
 if root is None:
  if target.exists() and any(target.iterdir()):raise RuntimeError('Destination is not empty. Choose a new destination; existing files were preserved.')
  data=release();record=data['library'];archive=Path(a.source_archive).expanduser().resolve() if a.source_archive else download(record,Path(a.cache).expanduser())
  if digest(archive)!=record['sha256']:raise RuntimeError('Source archive checksum mismatch')
  target.parent.mkdir(parents=True,exist_ok=True)
  staging=Path(tempfile.mkdtemp(prefix='.beep-install-',dir=target.parent))
  try:
   extract(archive,staging,Path(a.cache).expanduser());verify(staging,True)
   if target.exists():target.rmdir()
   staging.replace(target)
  finally:
   if staging.exists():shutil.rmtree(staging)
  root=target
 m=verify(root,a.deep)
 if a.install_container:subprocess.run([sys.executable,str(root/'scripts/container-runtime.py'),'install'],check=True)
 if a.doctor:subprocess.run([sys.executable,str(root/'scripts/container-runtime.py'),'doctor'],check=True)
 STATE.mkdir(parents=True,exist_ok=True);(STATE/'library.json').write_text(json.dumps({'version':m['version'],'root':str(root)},indent=2)+'\n')
 print(json.dumps({'skill_version':LAUNCHER_VERSION,'library_version':m['version'],'files':len(m['files']),'root':str(root),'private_github_access_required':False},indent=2))
if __name__=='__main__':
 try:main()
 except (RuntimeError,OSError,ValueError) as e:raise SystemExit(str(e))
