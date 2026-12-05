# Reproduce the full-quality Segment Zero demo

The verified result used a public AMD64 Docker image through udocker P2 on NVIDIA L40S, then a fresh Linux Docker Engine container for encoding. The native 900-frame film passed all recorded quality/hash/decode checks. No original ZIP from the owner or private GitHub account was needed. See GPU-VERIFICATION.md for measured results and limits.

## Re-encode the verified full capture on any Docker machine

Download the public Beep-Segment-Zero-Full-Quality-Editable.zip and its checksum from release v4.9.2. The archive is optional reference/test media, not part of the small skill. It contains all 900 original JPG frames and hashes, the selected editable source, included narration/sound, branding and font notice. The complete native 462-file pack remains a separate public installer download for authoring new scenes.

Build the supplied GPU directory as a regular CPU Docker image, then create a fresh container with the encoder entrypoint. This step needs no NVIDIA card because the frames were already rendered.

```
docker build -t beep-segment-encode containers/segment-zero-gpu
docker create --name beep-encode --entrypoint python3 beep-segment-encode /work/encode.py
docker cp Beep-Segment-Zero-Full-Quality-Editable.zip beep-encode:/work/gpu-evidence.zip
docker cp containers/segment-zero-gpu/encode.py beep-encode:/work/encode.py
docker start -a beep-encode
docker cp beep-encode:/out ./verified-output
```

The encoder verifies all 900 native timestamps, quality records and JPG hashes; adds sound and branding; checks 30 seconds / 1080×1920 / 30 fps / 900 decoded frames; measures audio; and exports encoded proof frames. Its manual review field remains pending until someone inspects the result. Do not treat re-encoding an existing capture as rendering a new film.

## New native GPU capture

On a Linux NVIDIA Docker Engine host, use the Dockerfile, run.py and chromium-wrapper in containers/segment-zero-gpu. The image installs its own public tools. run.py downloads the latest stable skill and checksum, the complete hash-verified source pack and the public editable project, then sets up and renders the native demo. The hardware guard rejects software WebGL. The Docker GPU recipe is for a compatible host; nested Docker was unavailable on the rental used in our verification.

For restricted user-space hosts, the tested configuration and library/ICD requirements are documented in skill/references/segment-zero-gpu.md in the public repository. Load the published AMD64 v4.9.1 image with udocker and use P2. Access matching host NVIDIA graphics libraries, including the shader and GPU compiler dependencies; the tested headless ICD used libEGL_nvidia.so.0. Direct program entrypoints avoided the host's unreliable nested child-process environment. The original project and native capture code are included in the public editable assets; no privately supplied source is required.

resume-user-space.py is a demo-specific checkpoint helper for an already prepared udocker container with /work/channel/tools/render-connected.mjs and full-frames/. It checks existing frame contracts, starts the directly connected browser and captures missing native timestamps. It requires the actual udocker repository and container UUID; it never rents hardware or uploads data. Allow enough process time for browser readiness and GPU compilation: the default is 600 seconds. Its process timeout does not stop the account's paid rental; stop that through the provider when work and transfer finish.

pack-capture.py validates and packages a complete channel. It hashes and stores each JPG in one read, uses an atomic final archive, preserves source/font notices, and never uploads. The native query, renderer and sample checks stay enabled. Real rerenders use the original native engine and authored film; these reproduction helpers do not replace the skill's story, style-choice or production-review steps for new work.
