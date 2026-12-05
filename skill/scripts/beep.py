#!/usr/bin/env python3
"""Use the latest verified Beep skill and lazily fetch the selected engine's assets."""
from pathlib import Path
import json,subprocess,sys,os
sys.dont_write_bytecode=True
import update
COMMANDS={'gallery':'gallery.py','discover':'discover.py','runtime':'beep_runtime.py','segment-zero':'segment-zero.py','style-test':'style-test.py','upstream':'upstream.py','bootstrap':'bootstrap.py'}
def main():
 args=sys.argv[1:];offline=False;force=False
 for flag in ['--no-update','--force-check']:
  if flag in args:
   args.remove(flag)
   if flag=='--no-update':offline=True
   else:force=True
 result=update.prepare(offline=offline,force=force);root=Path(result['active_skill_root'])
 if not args or args==['prepare']:print(json.dumps(result,indent=2));return
 if result.get('warning'):print(result['warning'],file=sys.stderr)
 if root.resolve()!=update.ROOT.resolve():
  return subprocess.call([sys.executable,'-B','-X','utf8',str(root/'scripts/beep.py'),'--no-update',*args])
 if args[0] not in COMMANDS:raise SystemExit('Choose prepare, gallery, discover, runtime, segment-zero, style-test, upstream or bootstrap.')
 script=root/'scripts'/COMMANDS[args[0]]
 env=dict(os.environ,BEEP_UPDATE_MANAGED='1',PYTHONDONTWRITEBYTECODE='1')
 if args[0]=='segment-zero' and len(args)>1 and args[1] in ['catalog','api','setup','doctor','new','render']:
  status=subprocess.run([sys.executable,'-B','-X','utf8',str(script),'status'],capture_output=True,env=env)
  if status.returncode:subprocess.run([sys.executable,'-B','-X','utf8',str(script),'install'],check=True,env=env,stdout=sys.stderr)
 return subprocess.call([sys.executable,'-B','-X','utf8',str(script),*args[1:]],env=env)
if __name__=='__main__':raise SystemExit(main())
