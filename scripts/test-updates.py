#!/usr/bin/env python3
"""Exercise verified upgrades, delegation and hostile/failing update downloads."""
from pathlib import Path
import hashlib,importlib.util,io,json,os,subprocess,sys,tempfile,unittest,zipfile
BASE=Path(__file__).resolve().parents[1];spec=importlib.util.spec_from_file_location('beep_update',BASE/'skill/scripts/update.py');u=importlib.util.module_from_spec(spec);spec.loader.exec_module(u)
def make_skill(root,v,marker):
 (root/'scripts').mkdir(parents=True);(root/'references').mkdir()
 (root/'SKILL.md').write_text('---\nname: beep-video-creator\ndescription: fixture\nmetadata:\n  version: "'+v+'"\n---\n',encoding='utf-8')
 (root/'scripts/gallery.py').write_text('print('+repr(marker)+')\n',encoding='utf-8')
 for name in ['update.py','beep.py']:(root/'scripts'/name).write_bytes((BASE/'skill/scripts'/name).read_bytes())
 rows=[{'path':f.relative_to(root).as_posix(),'bytes':f.stat().st_size,'sha256':u.sha(f)} for f in sorted(root.rglob('*')) if f.is_file()]
 (root/'references/install-files.json').write_text(json.dumps({'version':v,'files':rows}),encoding='utf-8')
def archive(root,extra=None):
 b=io.BytesIO()
 with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
  for f in root.rglob('*'):
   if f.is_file():z.write(f,'beep-video-creator/'+f.relative_to(root).as_posix())
  if extra:z.writestr(*extra)
 return b.getvalue()
class Updates(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name);self.old=self.p/'old';self.new=self.p/'new';self.cache=self.p/'cache';make_skill(self.old,'1.0.0','old');make_skill(self.new,'1.1.0','latest');self.data=archive(self.new);self.calls=[]
 def release(self,data=None,tag='v1.1.0',bad_hash=False,evil_url=False):
  data=self.data if data is None else data;name='beep-video-creator-'+tag+'.skill';digest=hashlib.sha256(data).hexdigest();checksum=('0'*64 if bad_hash else digest);self.payload={}
  assets=[]
  for filename,body in [(name,data),(name+'.sha256',(checksum+'  '+name+'\n').encode())]:
   url=u.PREFIX+tag+'/'+filename
   assets.append({'name':filename,'browser_download_url':('https://example.org/stolen.skill' if evil_url else url),'digest':'sha256:'+checksum if filename==name else None});self.payload[url]=body
  self.payload[u.API]=json.dumps({'tag_name':tag,'draft':False,'prerelease':False,'assets':assets}).encode()
 def fetch(self,url,limit):self.calls.append(url);return self.payload[url]
 def test_upgrade_is_isolated_cached_and_delegated(self):
  before={f.relative_to(self.old).as_posix():u.sha(f) for f in self.old.rglob('*') if f.is_file()};self.release();r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertEqual(r['active_version'],'1.1.0');self.assertEqual(u.validate(Path(r['active_skill_root']),strict=True),'1.1.0');self.assertEqual(before,{f.relative_to(self.old).as_posix():u.sha(f) for f in self.old.rglob('*') if f.is_file()});count=len(self.calls);u.prepare(self.old,self.cache,fetch=self.fetch);self.assertEqual(len(self.calls),count)
  env=dict(os.environ,BEEP_UPDATE_CACHE=str(self.cache));out=subprocess.check_output([sys.executable,'-B',str(self.old/'scripts/beep.py'),'--no-update','gallery'],env=env,text=True);self.assertEqual(out.strip(),'latest')
 def test_lazy_install_keeps_catalogue_stdout_valid_json(self):
  helper=self.new/'scripts/segment-zero.py';helper.write_text("import os,sys,json\nfrom pathlib import Path\np=Path(os.environ['BEEP_TEST_ASSET_CACHE'])\ncmd=sys.argv[1]\nif cmd=='status':raise SystemExit(0 if p.exists() else 1)\nif cmd=='install':p.write_text('ready');print(str(p))\nelif cmd=='select':print(json.dumps({'ready':p.exists()}))\nelif cmd=='catalog':print(json.dumps([{'id':'native-test'}]))\n",encoding='utf-8')
  rows=[{'path':f.relative_to(self.new).as_posix(),'bytes':f.stat().st_size,'sha256':u.sha(f)} for f in self.new.rglob('*') if f.is_file() and f.name!='install-files.json'];(self.new/'references/install-files.json').write_text(json.dumps({'version':'1.1.0','files':rows}),encoding='utf-8')
  self.data=archive(self.new);self.release();u.prepare(self.old,self.cache,fetch=self.fetch);env=dict(os.environ,BEEP_UPDATE_CACHE=str(self.cache),BEEP_TEST_ASSET_CACHE=str(self.p/'asset-ready'))
  cmd=[sys.executable,'-B',str(self.old/'scripts/beep.py'),'--no-update','segment-zero']
  before=subprocess.run([*cmd,'select'],env=env,text=True,capture_output=True,check=True);self.assertFalse(json.loads(before.stdout)['ready']);self.assertFalse((self.p/'asset-ready').exists())
  after=subprocess.run([*cmd,'catalog'],env=env,text=True,capture_output=True,check=True);self.assertEqual(json.loads(after.stdout),[{'id':'native-test'}]);self.assertTrue((self.p/'asset-ready').exists())
 def test_check_only_does_not_install(self):
  self.release();r=u.prepare(self.old,self.cache,check_only=True,fetch=self.fetch);self.assertTrue(r['newer_release_available']);self.assertFalse((self.cache/'active.json').exists());self.assertEqual(self.calls,[u.API])
 def test_bad_checksum_preserves_current(self):
  self.release(bad_hash=True);r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertIn('checksum mismatch',r['warning']);self.assertEqual(r['active_version'],'1.0.0');self.assertFalse((self.cache/'active.json').exists())
 def test_traversal_rejected_even_with_matching_archive_hash(self):
  self.release(archive(self.new,('beep-video-creator/../../escaped.txt','bad')));r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertIn('Unsafe',r['warning']);self.assertFalse((self.p/'escaped.txt').exists());self.assertEqual(r['active_version'],'1.0.0')
 def test_unmanifested_code_rejected(self):
  self.release(archive(self.new,('beep-video-creator/scripts/surprise.py','bad')));r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertIn('Unmanifested',r['warning']);self.assertEqual(r['active_version'],'1.0.0')
 def test_external_update_url_rejected(self):
  self.release(evil_url=True);r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertIn('Unexpected update download location',r['warning']);self.assertEqual(self.calls,[u.API])
 def test_network_failure_and_offline_reuse(self):
  self.release();u.prepare(self.old,self.cache,fetch=self.fetch)
  def fail(url,limit):raise OSError('offline')
  r=u.prepare(self.old,self.cache,force=True,fetch=fail);self.assertEqual(r['active_version'],'1.1.0');self.assertIn('offline',r['warning']);r=u.prepare(self.old,self.cache,offline=True,fetch=fail);self.assertEqual(r['active_version'],'1.1.0')
 def test_no_downgrade(self):
  self.release();u.prepare(self.old,self.cache,fetch=self.fetch);self.release(tag='v1.0.0');r=u.prepare(self.old,self.cache,force=True,fetch=self.fetch);self.assertEqual(r['active_version'],'1.1.0')
 def test_changed_cached_code_never_runs(self):
  self.release();r=u.prepare(self.old,self.cache,fetch=self.fetch);(Path(r['active_skill_root'])/'scripts/gallery.py').write_text('raise RuntimeError("changed")')
  with self.assertRaises(u.IntegrityError):u.prepare(self.old,self.cache,offline=True)
 def test_stale_update_lock_recovers(self):
  self.release();self.cache.mkdir();lock=self.cache/'update.lock';lock.write_text('{}');os.utime(lock,(0,0));r=u.prepare(self.old,self.cache,fetch=self.fetch);self.assertEqual(r['active_version'],'1.1.0');self.assertFalse(lock.exists())
if __name__=='__main__':unittest.main()
