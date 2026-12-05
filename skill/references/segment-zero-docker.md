# Segment Zero in clean Linux Docker

Docker is the only host prerequisite. The image installs Node 22, Python 3, Chromium and FFmpeg from public sources. The container starts with an empty home, downloads the released skill, then downloads and verifies all 462 Segment Zero files using `segment-zero.py install`. It installs fresh npm dependencies and the caption font, downloads the editable demo source/audio, and renders all 900 frames at 1080×1920, 30 fps using the native final settings. No host tools, credentials, existing Beep folders or private repositories are mounted.

Download Dockerfile, chromium-wrapper and run.py from the repository’s containers/segment-zero folder (or clone the public repository), then:

```
docker build --no-cache -t beep-segment-zero:4.8.2 containers/segment-zero
docker run --name beep-segment-zero-test --shm-size=2g beep-segment-zero:4.8.2
docker cp beep-segment-zero-test:/out ./segment-zero-result
```

Software WebGL (Chromium SwiftShader) is used for portability and may take much longer than GPU rendering. The browser sandbox switch is scoped to this unprivileged disposable container; do not use the wrapper as a normal desktop browser. No paid generation providers are tested. The public demo reuses its included narration and sound mix rather than regenerating a voice. Exact results are in the release’s Docker verification report; do not infer success solely from these instructions.
