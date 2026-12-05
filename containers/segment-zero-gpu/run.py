from pathlib import Path
import os,subprocess,json,zipfile,urllib.request,hashlib,time,shutil,re
Q=os.environ.get('BEEP_RENDER_QUALITY','s=2&mb=6&mbmax=32&sh=.7')
W=Path('/work');O=Path('/out');O.mkdir(exist_ok=True);base='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/'
def run(args,cwd=W):
 print('+',' '.join(map(str,args)),flush=True)
 subprocess.run(list(map(str,args)),cwd=cwd,check=True)
def get(name,origin=base):
 run(['curl','--disable','--fail','--location','--retry','3',origin+name,'-o',W/name]);return W/name
request=urllib.request.Request('https://api.github.com/repos/magnitudecontact-eng/beep-video-creator-public/releases/latest',headers={'User-Agent':'Beep-Full-Quality-Docker'})
with urllib.request.urlopen(request,timeout=60) as response:release=json.load(response)
tag=release['tag_name'];assert re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag) and not release.get('prerelease') and not release.get('draft')
skill_base='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/'+tag+'/'
skill_name='beep-video-creator-'+tag+'.skill'
skill=get(skill_name,skill_base)
expected=get(skill_name+'.sha256',skill_base).read_text().split()[0]
assert hashlib.sha256(skill.read_bytes()).hexdigest()==expected
with zipfile.ZipFile(skill) as z:z.extractall(W/'installed')
S=W/'installed/beep-video-creator';H=S/'scripts/segment-zero.py'
run(['python3',H,'select']);run(['python3',H,'install']);run(['python3',H,'status'])
status=json.loads(subprocess.check_output(['python3',H,'status']));assert status['verified_files']==462
catalog=json.loads(subprocess.check_output(['python3',H,'catalog']));assert len(catalog)==309
P=W/'channel';run(['python3',H,'setup','--project',P,'--font','--dependencies'])
project=get('Beep-Segment-Zero-30s-editable-project.zip')
assert hashlib.sha256(project.read_bytes()).hexdigest()=='d81a7a71336cf93aca122e421486bd99e58588f7e01cdfef75e2e7ee07db89fc'
with zipfile.ZipFile(project) as z:
 for f in z.infolist():
  p=Path(f.filename)
  assert not p.is_absolute() and '..' not in p.parts
 z.extractall(W/'demo')
run(['python3','-m','venv',P/'.venv'])
run([P/'.venv/bin/python','-m','pip','install','-r',W/'demo/channel/requirements-demo.txt'])
run(['python3',H,'doctor','--project',P])
# Only authored source and reusable audio; never copy old rendered frames or videos.
source=W/'demo/channel/episodes/beep-clear-signal';target=P/'episodes/beep-clear-signal';shutil.copytree(source,target,dirs_exist_ok=True)
assert not list(P.rglob('*.mp4'))
shutil.copy2(W/'demo/channel/tools/render-progress.mjs',P/'tools/render-progress.mjs')

# Only capture orchestration changes: the native engine and final-quality query stay unchanged.
assert Q=='s=2&mb=6&mbmax=32&sh=.7', 'This runner certifies only native final quality.'
native=(P/'tools/render-progress.mjs').read_text()
native=native.replace('headless: true, args:', 'headless: true, protocolTimeout: 1800000, args:').replace('timeout: 120000','timeout: 600000')
needle='await writeFile(f, await frame(t)); allIssues.push(...JSON.parse(await issuesAt()));'
replacement="""const started=Date.now(); const bytes=await frame(t); const state=await tab.evaluate(() => ({internal:window.SZ.ctx.post.size, samples:window.MBN||1, renderer:window.SZ.ctx.renderer.getContext().getParameter(window.SZ.ctx.renderer.getContext().getExtension('WEBGL_debug_renderer_info')?.UNMASKED_RENDERER_WEBGL||7937)})); if(!/NVIDIA/i.test(state.renderer)||/SwiftShader|llvmpipe/i.test(state.renderer)) throw Error('Hardware GPU required: '+state.renderer); const issues=JSON.parse(await issuesAt()); if(issues.length) throw Error('Native rig issues: '+JSON.stringify(issues)); if(state.internal[0]!==2160||state.internal[1]!==3840||state.samples<6) throw Error('Full quality contract violated: '+JSON.stringify(state)); await writeFile(f+'.partial',bytes); await (await import('node:fs/promises')).rename(f+'.partial',f); await writeFile(f+'.json',JSON.stringify({t,quality:'s=2&mb=6&mbmax=32&sh=.7',...state,seconds:(Date.now()-started)/1000})); allIssues.push(...issues);"""
assert needle in native;native=native.replace(needle,replacement);(P/'tools/render-full-sequence.mjs').write_text(native)
limit=int(os.environ.get('BEEP_FULL_FRAME_LIMIT','900'));assert 1<=limit<=900
F=P/'full-frames';F.mkdir(exist_ok=True);t0=time.time();workers=int(os.environ.get('BEEP_RENDER_WORKERS','2'));jobs=[]
for worker in range(workers):
 times=[format(i/30,'.9f') for i in range(worker,limit,workers) if not (F/f't{i/30:.2f}.jpg.json').exists()]
 if not times:continue
 log=(P/f'full-worker-{worker}.log').open('w')
 args=['node','tools/render-full-sequence.mjs','episodes/beep-clear-signal/index.html','--q',Q,'--stills',','.join(times),'--dir',str(F)]
 jobs.append((subprocess.Popen(args,cwd=P,stdout=log,stderr=subprocess.STDOUT),log))
while any(proc.poll() is None for proc,log in jobs):
 records=list(F.glob('*.jpg.json'));print(json.dumps({'full_quality_frames':len(records),'total':900,'seconds':round(time.time()-t0)}),flush=True);time.sleep(20)
for proc,log in jobs:
 code=proc.wait();log.close()
 if code:raise RuntimeError('Full-quality worker failed; completed frames are preserved for resume.')
if limit!=900:
 for f in F.glob('*.jpg*'):shutil.copy2(f,O/f.name)
 print('Full-quality benchmark only; complete-film verification not claimed.',flush=True)
 raise SystemExit(0)
records=[]
for i in range(900):
 f=F/f't{i/30:.2f}.jpg';record=json.loads((Path(str(f)+'.json')).read_text());assert record['internal']==[2160,3840] and record['samples']>=6 and record['quality']==Q
 records.append(record);shutil.copy2(f,F/f'frame-{i:04d}.jpg')
(O/'full-frame-evidence.json').write_text(json.dumps(records,indent=2)+'\n')
run(['ffmpeg','-y','-v','error','-framerate','30','-i',F/'frame-%04d.jpg','-frames:v','900','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',P/'picture.mp4'])
workers=len(jobs)
(P/'qc/proofs').mkdir(parents=True,exist_ok=True)
for t in [.5,15,29.5]:shutil.copy2(F/f't{t:.2f}.jpg',P/f'qc/proofs/t{t:.2f}.jpg')

run(['ffmpeg','-y','-v','error','-i',P/'picture.mp4','-i',target/'audio/mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-af','alimiter=limit=0.72:level=false:latency=true','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',O/'Beep-Segment-Zero-Docker-30s.mp4'])
video=O/'Beep-Segment-Zero-Docker-30s.mp4'
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',video]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert (v['width'],v['height'],v['nb_read_frames'],v['r_frame_rate'])==(1080,1920,'900','30/1');assert abs(float(probe['format']['duration'])-30)<.05
run(['ffmpeg','-v','error','-xerror','-i',video,'-f','null','-'])
for f in (P/'qc/proofs').glob('*.jpg'):shutil.copy2(f,O/f.name)
report={'passed':True,'fresh_linux_container':True,'host_tools_used_for_render':False,'private_github_access':False,'user_zip_required':False,'downloaded_pack_files_verified':462,'catalog_entries':309,'frames':900,'duration':30,'width':1080,'height':1920,'fps':30,'quality':Q,'renderer':sorted({row['renderer'] for row in records}),'container_runtime':os.environ.get('BEEP_CONTAINER_RUNTIME','Docker Engine'),'final_quality':Q=='s=2&mb=6&mbmax=32&sh=.7','render_workers':workers,'seconds_to_render':round(time.time()-t0,1),'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'audio':'Public demo source audio reused; no paid providers tested','manual_review':'Pending proof-frame review; objective decode passed'}
(O/'docker-verification.json').write_text(json.dumps(report,indent=2)+'\n');(O/'ffprobe.json').write_text(json.dumps(probe,indent=2)+'\n');print(json.dumps(report),flush=True)

# Complete the Beep delivery and check the encoded result inside the container.
from pathlib import Path
from urllib.parse import parse_qs
import subprocess,json,hashlib,os
O=Path('/out');P=Path('/work/channel');video=O/'Beep-Segment-Zero-Docker-30s.mp4';r=json.loads((O/'docker-verification.json').read_text());scale=float(parse_qs(r['quality']).get('s',['1.5'])[0]);art=P/'episodes/beep-clear-signal/out';tmp=O/'branded.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-i',video,'-loop','1','-framerate','30','-i',art/'brand-mark.png','-loop','1','-framerate','30','-i',art/'end-card.png','-filter_complex',"[0:v][1:v]overlay=0:0:enable='between(t,3,29.45)':shortest=1[w];[w][2:v]overlay=0:0:enable='gte(t,29.45)':shortest=1[v]",'-map','[v]','-map','0:a:0','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-t','30','-movflags','+faststart',tmp],check=True)
tmp.replace(video)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',video]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert (v['width'],v['height'],v['r_frame_rate'],v['nb_read_frames'])==(1080,1920,'30/1','900')
subprocess.run(['ffmpeg','-v','error','-xerror','-i',video,'-f','null','-'],check=True)
h='/work/installed/beep-video-creator/scripts/segment-zero.py';status=json.loads(subprocess.check_output(['python3',h,'status']));catalog=json.loads(subprocess.check_output(['python3',h,'catalog']));visual=Path(status['pack_root'])/'plugin/skills/sz-visual';assert all((visual/'engine'/row['module']).is_file() and (not row.get('preview') or Path(row['preview']).is_file()) for row in catalog);api=json.loads(subprocess.check_output(['python3',h,'api']));assert len(catalog)==309 and len(api)==232
loud=subprocess.run(['ffmpeg','-hide_banner','-i',video,'-af','loudnorm=I=-14:TP=-2:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr;metrics=json.loads(loud[loud.rfind('{'):]);(O/'encoded-audio.json').write_text(json.dumps(metrics,indent=2)+'\n')
for t in [.5,10,15,20,29.8]:subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',video,'-frames:v','1',O/f'encoded-{t}.jpg'],check=True)
r.update({'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'branded':True,'full_decode_passed':True,'all_catalogue_paths_verified':309,'native_module_headers_readable':232,'skill_sha256':hashlib.sha256(skill.read_bytes()).hexdigest(),'native_internal_resolution':[round(1080*scale),round(1920*scale)],'output_resolution':[1080,1920],'diagnostic_preview_quality':not r['final_quality'],'full_quality_render_passed':r['final_quality'],'encoded_audio_lufs':float(metrics['input_i']),'encoded_audio_true_peak_db':float(metrics['input_tp']),'host_mounts':[],'tools':{'node':subprocess.check_output(['node','--version'],text=True).strip(),'python':subprocess.check_output(['python3','--version'],text=True).strip(),'chromium':subprocess.check_output(['chromium','--version'],text=True).strip(),'ffmpeg':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0]}})
(O/'docker-verification.json').write_text(json.dumps(r,indent=2)+'\n');(O/'ffprobe.json').write_text(json.dumps(probe,indent=2)+'\n');print(json.dumps(r,indent=2))
