"""Resume an already prepared public-image capture; does not rent or upload."""
import argparse
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import time
import urllib.request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--udocker', required=True)
    parser.add_argument('--repository', type=Path, required=True)
    parser.add_argument('--container', required=True)
    parser.add_argument('--seconds', type=int, default=600)
    args = parser.parse_args()
    if not re.fullmatch(r'[a-f0-9-]{36}', args.container) or not 30 <= args.seconds <= 1800:
        parser.error('Use a container UUID and a 30–1800 second process limit.')
    root = args.repository / 'containers' / args.container / 'ROOT'
    channel = root / 'work/channel'
    frames = channel / 'full-frames'
    capture = channel / 'tools/render-connected.mjs'
    if not capture.is_file() or not frames.is_dir():
        parser.error('Requires the prepared native capture and checkpoint folder.')
    code = capture.read_text()
    if "Hardware GPU required:" not in code or "2160" not in code or "3840" not in code:
        parser.error('The capture must retain the native hardware and resolution checks.')
    quality = 's=2&mb=6&mbmax=32&sh=.7'
    completed = set()
    for path in frames.glob('*.jpg.json'):
        row = json.loads(path.read_text())
        assert row['quality'] == quality and row['internal'] == [2160, 3840]
        assert row['samples'] >= 6 and 'NVIDIA' in row['renderer']
        assert path.with_suffix('').is_file()
        index = round(row['t'] * 30)
        assert 0 <= index < 900 and abs(row['t'] - index / 30) < 1e-7
        completed.add(index)
    pending = [format(i / 30, '.9f') for i in range(900) if i not in completed]
    if not pending:
        print(json.dumps({'native_capture_complete': True, 'frames': 900}))
        return
    env = dict(os.environ, UDOCKER_DIR=str(args.repository))
    prefix = [args.udocker, '--allow-root', 'run', '--entrypoint=', '--user=beep',
              '--workdir=/work/channel', '--env=PATH=/usr/local/bin:/usr/bin:/bin',
              '--env=CHROME_PATH=/usr/local/bin/beep-chromium',
              '--env=VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json', args.container]
    chrome_args = ['/usr/lib/chromium/chromium', '--headless=new', '--no-sandbox',
                   '--no-zygote', '--single-process', '--in-process-gpu',
                   '--disable-crash-reporter', '--disable-breakpad', '--enable-gpu',
                   '--ignore-gpu-blocklist', '--use-gl=angle', '--use-angle=vulkan',
                   '--enable-features=Vulkan', '--disable-vulkan-surface',
                   '--disable-software-rasterizer', '--disable-dev-shm-usage',
                   '--user-data-dir=/work/chrome-resume-' + str(time.time_ns()),
                   '--remote-debugging-port=9222', 'about:blank']
    deadline = time.monotonic() + args.seconds
    readiness_deadline = min(deadline, time.monotonic() + 90)
    processes = []
    with (channel / 'resume-browser.log').open('w') as log:
        browser = subprocess.Popen(prefix + chrome_args, env=env, stdout=log,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        processes.append(browser)
        try:
            ready = False
            while time.monotonic() < readiness_deadline:
                if browser.poll() is not None:
                    raise RuntimeError('Browser exited; inspect resume-browser.log.')
                try:
                    with urllib.request.urlopen('http://127.0.0.1:9222/json/version', timeout=1) as response:
                        ready = 'webSocketDebuggerUrl' in json.load(response)
                    if ready:
                        break
                except OSError:
                    time.sleep(1)
            if not ready:
                raise RuntimeError('Browser readiness timed out.')
            command = prefix + ['/usr/local/bin/node', '/work/channel/tools/render-connected.mjs',
                                'episodes/beep-clear-signal/index.html', '--q', quality,
                                '--stills', ','.join(pending), '--dir', '/work/channel/full-frames']
            process = subprocess.Popen(command, env=env, start_new_session=True)
            processes.append(process)
            if process.wait(timeout=max(1, deadline - time.monotonic())):
                raise RuntimeError('Capture failed; completed frames remain available.')
        finally:
            for process in processes:
                if process.poll() is None:
                    os.killpg(process.pid, signal.SIGTERM)
    count = len(list(frames.glob('*.jpg.json')))
    if count != 900:
        raise RuntimeError(f'Incomplete native capture: {count}/900 frames.')
    print(json.dumps({'native_capture_complete': True, 'frames': count,
                      'encoded_film_verified': False, 'runtime': 'udocker P2'}))


if __name__ == '__main__':
    main()
