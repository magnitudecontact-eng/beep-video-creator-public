"""Validate and package completed native GPU frames locally; never uploads."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--channel', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--runtime', default='Native GPU capture; inspect per-frame renderer evidence')
    args = parser.parse_args()
    frames = args.channel / 'full-frames'
    episode = args.channel / 'episodes/beep-clear-signal'
    partial = args.output.with_suffix(args.output.suffix + '.partial')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    records = []
    with zipfile.ZipFile(partial, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        for i in range(900):
            file = frames / f't{i/30:.2f}.jpg'
            row = json.loads(Path(str(file) + '.json').read_text())
            assert abs(row['t'] - i / 30) < 1e-7
            assert row['quality'] == 's=2&mb=6&mbmax=32&sh=.7'
            assert row['internal'] == [2160, 3840] and row['samples'] >= 6
            assert 'NVIDIA' in row['renderer'] and not any(x in row['renderer'] for x in ['SwiftShader', 'llvmpipe'])
            data = file.read_bytes()
            assert data.startswith(b'\xff\xd8') and data.endswith(b'\xff\xd9')
            digest = hashlib.sha256(data).hexdigest()
            if row.get('sha256'):
                assert row['sha256'] == digest
            row.update(file='frames/' + file.name, sha256=digest)
            records.append(row)
            # JPG is already compressed. Hash and store the same bytes in one read.
            archive.writestr(row['file'], data, compress_type=zipfile.ZIP_STORED)
        report = {'native_capture_complete': True, 'frames': 900, 'duration': 30, 'fps': 30,
                  'frame_records': records, 'private_github_required': False,
                  'original_zip_required': False, 'encoded_film_verified': False,
                  'runtime': args.runtime}
        archive.writestr('capture-report.json', json.dumps(report, indent=2))
        for relative in ['audio/mix.wav', 'out/brand-mark.png', 'out/end-card.png']:
            archive.write(episode / relative, relative)
        for file in sorted(episode.rglob('*')):
            if file.is_file() and file.suffix in ['.js', '.mjs', '.json', '.html', '.css', '.ttf', '.txt', '.md']:
                archive.write(file, 'source/' + file.relative_to(episode).as_posix())
    partial.replace(args.output)
    with args.output.open('rb') as file:
        digest = hashlib.file_digest(file, 'sha256').hexdigest()
    print(json.dumps({'native_capture_complete': True, 'frames': 900,
                      'bytes': args.output.stat().st_size, 'sha256': digest}), flush=True)


if __name__ == '__main__':
    main()
