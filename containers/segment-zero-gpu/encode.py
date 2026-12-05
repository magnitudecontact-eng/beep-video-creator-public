from pathlib import Path, PurePosixPath
import hashlib
import json
import shutil
import subprocess
import zipfile

W = Path('/work')
O = Path('/out')
O.mkdir(exist_ok=True)
with zipfile.ZipFile(W / 'gpu-evidence.zip') as archive:
    for info in archive.infolist():
        path = PurePosixPath(info.filename)
        assert not path.is_absolute() and '..' not in path.parts and '\\' not in info.filename
        assert (info.external_attr >> 16) & 0o170000 != 0o120000
    archive.extractall(W / 'input')
I = W / 'input'
report = json.loads((I / 'capture-report.json').read_text())
assert report['native_capture_complete'] and report['frames'] == 900
rows = sorted(report['frame_records'], key=lambda row: row['t'])
assert len(rows) == 900
frames = W / 'ordered'
frames.mkdir(exist_ok=True)
for i, row in enumerate(rows):
    assert abs(row['t'] - i / 30) < 1e-7
    assert row['quality'] == 's=2&mb=6&mbmax=32&sh=.7'
    assert row['internal'] == [2160, 3840] and row['samples'] >= 6
    assert 'NVIDIA' in row['renderer'] and not any(x in row['renderer'] for x in ['SwiftShader', 'llvmpipe'])
    assert row['file'] == f'frames/t{i/30:.2f}.jpg'
    f = I / row['file']
    assert hashlib.sha256(f.read_bytes()).hexdigest() == row['sha256']
    shutil.copy2(f, frames / f'frame-{i:04d}.jpg')

def run(args):
    subprocess.run(list(map(str, args)), check=True)

video = O / 'Beep-Segment-Zero-GPU-Full-Quality-30s.mp4'
run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', frames / 'frame-%04d.jpg',
     '-i', I / 'audio/mix.wav', '-loop', '1', '-framerate', '30', '-i', I / 'out/brand-mark.png',
     '-loop', '1', '-framerate', '30', '-i', I / 'out/end-card.png', '-filter_complex',
     "[0:v][2:v]overlay=0:0:enable='between(t,3,29.45)':shortest=1[w];[w][3:v]overlay=0:0:enable='gte(t,29.45)':shortest=1[v]",
     '-map', '[v]', '-map', '1:a:0', '-af', 'alimiter=limit=0.72:level=false:latency=true',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p',
     '-c:a', 'aac', '-b:a', '192k', '-frames:v', '900', '-t', '30', '-movflags', '+faststart', video])
probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', video]))
v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
audio = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert (v['width'], v['height'], v['r_frame_rate'], v['nb_read_frames']) == (1080, 1920, '30/1', '900')
assert abs(float(probe['format']['duration']) - 30) < .05 and int(audio['sample_rate']) >= 44100
run(['ffmpeg', '-v', 'error', '-xerror', '-i', video, '-f', 'null', '-'])
loudness = subprocess.run(['ffmpeg', '-hide_banner', '-i', video, '-af', 'loudnorm=I=-14:TP=-2:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
metrics = json.loads(loudness[loudness.rfind('{'):])
assert -16 <= float(metrics['input_i']) <= -12
assert float(metrics['input_tp']) <= -2
for t in [.5, 5, 10, 15, 20, 25, 29.8]:
    run(['ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', video, '-frames:v', '1', O / f'encoded-{t}.jpg'])
result = {k: value for k, value in report.items() if k != 'frame_records'}
result.update({'passed': True, 'encoded_film_verified': True, 'full_quality_render_passed': True,
               'duration': 30, 'width': 1080, 'height': 1920, 'fps': 30, 'frames': 900,
               'native_internal_resolution': [2160, 3840], 'minimum_native_blur_samples': min(r['samples'] for r in rows),
               'renderers': sorted({r['renderer'] for r in rows}), 'transport_frame_hashes_verified': 900,
               'encoding_runtime': 'Fresh Linux Docker Engine container; transferred GPU frames, included audio and branding only',
               'mac_tools_used_for_render_or_encode': False, 'private_github_required': False,
               'original_zip_required': False, 'full_decode_passed': True, 'branded': True,
               'encoded_audio_lufs': float(metrics['input_i']), 'encoded_audio_true_peak_db': float(metrics['input_tp']),
               'audio_scope': 'Included public demo narration and sound mix reused; no paid voice provider tested',
               'video_sha256': hashlib.sha256(video.read_bytes()).hexdigest(), 'video_bytes': video.stat().st_size,
               'manual_review': 'Pending inspection of encoded proof frames and motion',
               'ffmpeg_version': subprocess.check_output(['ffmpeg', '-version'], text=True).splitlines()[0]})
(O / 'gpu-verification.json').write_text(json.dumps(result, indent=2) + '\n')
(O / 'ffprobe.json').write_text(json.dumps(probe, indent=2) + '\n')
(O / 'encoded-audio.json').write_text(json.dumps(metrics, indent=2) + '\n')
(O / 'full-frame-evidence.json').write_text(json.dumps(rows, indent=2) + '\n')
print(json.dumps(result, indent=2), flush=True)
