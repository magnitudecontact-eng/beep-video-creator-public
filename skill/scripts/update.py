#!/usr/bin/env python3
"""Check GitHub and prepare a verified latest skill without overwriting installations."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,os,re,shutil,tempfile,time,urllib.request,zipfile
ROOT=Path(__file__).resolve().parents[1]
REPO='magnitudecontact-eng/beep-video-creator-public'
API='https://api.github.com/repos/'+REPO+'/releases/latest'
PREFIX='https://github.com/'+REPO+'/releases/download/'
MAX_ZIP=20_000_000;MAX_EXPANDED=25_000_000;MAX_FILES=180
class IntegrityError(RuntimeError):pass
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def version(value):
 m=re.fullmatch(r'v?(\d+)\.(\d+)\.(\d+)',value)
 if not m:raise IntegrityError('Invalid stable release version')
 return tuple(map(int,m.groups()))
def version_at(root):
 text=(root/'SKILL.md').read_text(encoding='utf-8');m=re.search(r'^\s*version:\s*[\"\']?(\d+\.\d+\.\d+)',text,re.M)
 if not m:raise IntegrityError('Skill version is missing')
 return m.group(1)
def relative(name):
 p=PurePosixPath(name)
 if p.is_absolute() or not p.parts or '..' in p.parts or '\\' in name or ':' in name:raise IntegrityError('Unsafe package path')
 return p
def validate(root,strict=False):
 root=Path(root);manifest=json.loads((root/'references/install-files.json').read_text(encoding='utf-8'));rows=manifest['files'];seen=set()
 for row in rows:
  p=relative(row['path']);name=p.as_posix()
  if name in seen:raise IntegrityError('Duplicate manifest file')
  seen.add(name);f=root/Path(*p.parts)
  if f.is_symlink() or not f.is_file() or f.stat().st_size!=row['bytes'] or sha(f)!=row['sha256']:raise IntegrityError('File verification failed: '+name)
 if strict:
  actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and not ('__pycache__' in p.relative_to(root).parts and p.suffix=='.pyc') and p.name!='.DS_Store'}
  if actual!=seen|{'references/install-files.json'}:raise IntegrityError('Unmanifested or missing package files')
 if version(version_at(root))!=version(manifest['version']):raise IntegrityError('Manifest version differs')
 return version_at(root)
def read_url(url,limit):
 req=urllib.request.Request(url,headers={'User-Agent':'Beep-Video-Creator-Updater','Accept':'application/vnd.github+json' if url==API else 'application/octet-stream'})
 with urllib.request.urlopen(req,timeout=60) as response:
  data=response.read(limit+1)
 if len(data)>limit:raise IntegrityError('Download exceeds size budget')
 return data
def atomic_json(path,value):
 path.parent.mkdir(parents=True,exist_ok=True)
 fd,name=tempfile.mkstemp(prefix='.update-',dir=path.parent)
 try:
  with os.fdopen(fd,'w',encoding='utf-8') as f:json.dump(value,f,indent=2);f.write('\n')
  os.replace(name,path)
 finally:
  if Path(name).exists():Path(name).unlink()
def unpack(data,destination,expected_version):
 with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
  archive=Path(tmp)/'skill.zip';archive.write_bytes(data)
  with zipfile.ZipFile(archive) as z:
   infos=z.infolist()
   if len(infos)>MAX_FILES or sum(i.file_size for i in infos)>MAX_EXPANDED:raise IntegrityError('Expanded package exceeds upload budget')
   seen=set()
   for info in infos:
    p=relative(info.filename)
    if '__pycache__' in p.parts or p.parts[0]!='beep-video-creator' or info.filename in seen or ((info.external_attr>>16)&0o170000)==0o120000:raise IntegrityError('Unsafe or duplicate archive member')
    seen.add(info.filename)
   z.extractall(Path(tmp)/'expanded')
  stage=Path(tmp)/'expanded/beep-video-creator'
  if validate(stage,strict=True)!=expected_version:raise IntegrityError('Downloaded package has the wrong version')
  if destination.exists():
   validate(destination,strict=True)
  else:stage.rename(destination)
 return destination
def asset(release,name):
 rows=[x for x in release.get('assets',[]) if x.get('name')==name]
 if len(rows)!=1:raise IntegrityError('Release asset missing: '+name)
 row=rows[0];tag=release['tag_name']
 if row.get('browser_download_url')!=PREFIX+tag+'/'+name:raise IntegrityError('Unexpected update download location')
 return row
def prepare(root=ROOT,cache=None,force=False,offline=False,check_only=False,fetch=read_url):
 root=Path(root).resolve();cache=Path(cache or os.environ.get('BEEP_UPDATE_CACHE',str(Path.home()/'.cache/beep-video-creator/skill-updates'))).expanduser().resolve();cache.mkdir(parents=True,exist_ok=True)
 installed=validate(root);chosen=root;current=installed;warning=None;active=cache/'active.json';checked_now=False;remote=None
 if active.exists():
  a=json.loads(active.read_text(encoding='utf-8'));candidate=cache/'versions'/a['version'];relative(a['version']);version(a['version'])
  if validate(candidate,strict=True)!=a['version']:raise IntegrityError('Active update cache has changed')
  if version(a['version'])>version(current):chosen=candidate;current=a['version']
 offline=offline or os.environ.get('BEEP_AUTO_UPDATE')=='0'
 record=cache/'release.json';release=None
 if not offline:
  try:
   saved=json.loads(record.read_text(encoding='utf-8')) if record.exists() else {}
   if force or time.time()-saved.get('checked_at',0)>300:
    release=json.loads(fetch(API,2_000_000));checked_now=True
    if release.get('draft') or release.get('prerelease'):raise IntegrityError('Expected a stable public release')
    version(release['tag_name']);atomic_json(record,{'checked_at':time.time(),'release':release})
   else:release=saved['release']
   remote=release['tag_name'].removeprefix('v');version(remote)
   if version(remote)>version(current) and not check_only:
    name='beep-video-creator-v'+remote+'.skill';binary=asset(release,name);checksum=asset(release,name+'.sha256')
    expected=fetch(checksum['browser_download_url'],1024).decode('ascii').split()[0]
    if not re.fullmatch('[0-9a-f]{64}',expected):raise IntegrityError('Invalid release checksum')
    if binary.get('digest') and binary['digest']!='sha256:'+expected:raise IntegrityError('GitHub asset digest differs from checksum')
    dest=cache/'versions'/remote;dest.parent.mkdir(parents=True,exist_ok=True)
    lock=cache/'update.lock';fd=None;start=time.monotonic()
    while fd is None:
     try:
      fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.write(fd,json.dumps({'pid':os.getpid(),'created_at':time.time()}).encode())
     except FileExistsError:
      if time.time()-lock.stat().st_mtime>900:
       lock.unlink();continue
      if time.monotonic()-start>30:raise RuntimeError('Another update is running; verified current version preserved')
      time.sleep(.1)
    try:
     if not dest.exists():
      data=fetch(binary['browser_download_url'],MAX_ZIP)
      if hashlib.sha256(data).hexdigest()!=expected:raise IntegrityError('Downloaded skill checksum mismatch')
      unpack(data,dest,remote)
     if validate(dest,strict=True)!=remote:raise IntegrityError('Cached version differs')
     latest=json.loads(active.read_text(encoding='utf-8')) if active.exists() else {}
     if latest and version(latest['version'])>version(remote):
      chosen=cache/'versions'/latest['version'];validate(chosen,strict=True);current=latest['version']
     else:
      atomic_json(active,{'version':remote,'archive_sha256':expected,'previous_version':current,'updated_at':time.time()})
      chosen=dest;current=remote
    finally:os.close(fd);lock.unlink(missing_ok=True)
  except (OSError,ValueError,KeyError,RuntimeError,zipfile.BadZipFile) as e:
   warning='Update unavailable; using verified '+current+': '+str(e)
 result={'active_skill_root':str(chosen),'installed_version':installed,'active_version':current,'latest_public_version':remote,'checked_github_now':checked_now,'offline':offline,'newer_release_available':bool(remote and version(remote)>version(current)),'updated':version(current)>version(installed),'private_github_required':False,'existing_installation_modified':False}
 if warning:result['warning']=warning
 return result
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['check','prepare'],nargs='?',default='prepare');p.add_argument('--cache',type=Path);p.add_argument('--force-check',action='store_true');p.add_argument('--offline',action='store_true');a=p.parse_args()
 print(json.dumps(prepare(cache=a.cache,force=a.force_check,offline=a.offline,check_only=a.command=='check'),indent=2))
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,RuntimeError,KeyError) as e:raise SystemExit(str(e))
