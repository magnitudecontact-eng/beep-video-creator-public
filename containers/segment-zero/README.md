# Segment Zero in clean Linux Docker

Docker is the only host prerequisite. The image installs Node 22, Python 3, Chromium and FFmpeg from public sources. The container starts with an empty home, downloads the released skill, then downloads and verifies all 462 Segment Zero files using `segment-zero.py install`. It installs fresh npm dependencies and the caption font, downloads the editable demo source/audio, and renders all 900 frames at 1080×1920, 30 fps using the native final settings. No host tools, credentials, existing Beep folders or private repositories are mounted.

Download Dockerfile, chromium-wrapper and run.py from the repository’s containers/segment-zero folder (or clone the public repository), then:

```
docker build --no-cache -t beep-segment-zero:4.8.2 containers/segment-zero
docker run --name beep-segment-zero-test --shm-size=2g beep-segment-zero:4.8.2
docker cp beep-segment-zero-test:/out ./segment-zero-result
```

Software WebGL (Chromium SwiftShader) is used for portability and may take much longer than GPU rendering. For a complete 30-second portability test at native preview quality, pass `-e "BEEP_RENDER_QUALITY=s=1&sm=1024&pcss=0&mb=1&mbmax=8&sh=.35"` to docker run. This keeps the native scene, camera, character animation and captions, while reducing shadow-map size, using PCF shadows and one motion-blur sample. The default retains final settings; do not label a preview-setting test as a full-quality render. The browser sandbox switch is scoped to this unprivileged disposable container; do not use the wrapper as a normal desktop browser. No paid generation providers are tested. The public demo reuses its included narration and sound mix rather than regenerating a voice. Exact results are in the release’s Docker verification report; do not infer success solely from these instructions.

For the diagnostic full-film test used on software-only Linux, run with `-e "BEEP_RENDER_QUALITY=s=.25&sm=512&pcss=0&mb=1&mbmax=2&sh=0" -e BEEP_RENDER_WORKERS=3`. The native internal scene target is 270×480, composited with full-resolution captions into a 1080×1920 output. This is a complete 900-frame execution test, not a full-quality production render. Three independent 10-second native time ranges concatenate into the complete film; no frames are replayed from a pre-rendered video. Each range has its own log in /work/channel/chunk-N.log. Use one worker on low-memory machines.

The setup installs Git and all nine pinned Python requirements from the editable source, then runs the native doctor before rendering. `BEEP_PROOFS_ONLY=1` performs setup and three native proof frames without the full movie. The browser wrapper permissions are set in the Dockerfile, so Windows extraction permissions do not affect execution. The full route adds the Beep marks and verifies encoded frames, duration, decoding, catalogue paths and audio measurements inside Linux. Optional provider/alignment/Remotion features remain separate.
