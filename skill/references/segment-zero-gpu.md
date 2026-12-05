# Native Segment Zero GPU capture

Use the public `containers/segment-zero-gpu` recipe for a Linux NVIDIA host. Large images remain external to the small skill. The AMD64 v4.9.1 runtime and its SHA-256 are public release assets; neither a private GitHub account nor an original ZIP supplied by the recipient is required.

## Verified scope

The 5 December 2026 test captured all 900 native frames at 30 fps from a public AMD64 Docker image through udocker on an NVIDIA L40S. Every frame passed the original final-quality query `s=2&mb=6&mbmax=32&sh=.7`, 2160×3840 internal resolution, at least six motion-blur samples, the native rig checks and the actual NVIDIA renderer guard. The test started with public downloads and resumed its own prepared runtime/checkpoints across rentals. No original ZIP supplied by the recipient, Mac production folders or private GitHub credentials were used.

A fresh Linux Docker Engine container verified every transferred frame hash and encoded the branded 30-second 1080×1920 film with sound. All 900 frames decoded successfully. Audio measured −14.16 LUFS / −2.58 dBTP. Encoded proof frames were inspected for captions, framing, branding and the ending. The full-quality GPU result, lighter gallery preview, complete editable capture/source bundle, reproduction tools and verification report are linked from the [English gallery](https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/).

Keep runtime labels precise: the native GPU capture used user-space execution of a Docker image; final encoding and decode checks ran under Docker Engine. The earlier complete reduced Docker diagnostic and Mac reference remain separately labelled. This proves this native demo route, not every source module, provider, machine or film. See the [timestamped verification status](https://github.com/magnitudecontact-eng/beep-video-creator-public/blob/main/reports/segment-zero-full-quality-status.json).

## Docker Engine or user-space runtime

Prefer Docker Engine with NVIDIA Container Toolkit when available. A rented compute box may expose the GPU while blocking nested Docker. Test that capability before attempting a long render.

On the tested restricted host, udocker 1.3.17 loaded the public AMD64 Docker image. P2 mode successfully drove direct entrypoint programs. P1 failed some launches; F3 ran Node but did not reliably resolve its files. Nested child-process checks were unreliable under P2 on this host, so do not suppress a failed native doctor report or describe that installation as having passed it.

The working capture used direct Chromium at `/usr/lib/chromium/chromium`, a separate directly launched Node capture driver, and a localhost debugger connection. Chromium used `--headless=new --no-sandbox --no-zygote --single-process --in-process-gpu --enable-gpu --ignore-gpu-blocklist --use-gl=angle --use-angle=vulkan --enable-features=Vulkan --disable-vulkan-surface --disable-software-rasterizer --disable-dev-shm-usage`. These flags apply to the disposable rendering environment. No native engine, film, quality-query or blur settings were reduced.

Keep the driver’s resolution/sample/renderer/rig-issue checks on every captured frame. The native capture driver can connect with `puppeteer.connect({browserURL:'http://127.0.0.1:9222',protocolTimeout:120000})` instead of launching another browser child. A browser log warning alone did not determine the backend: the recorded WebGL renderer was `ANGLE (NVIDIA, Vulkan 1.4.357 (NVIDIA NVIDIA L40S (0x000026B9)), NVIDIA)`.

The tested driver was 620.70.06. Expose the host's matching graphics libraries in the image, including the GL/EGL, shader compiler and GPU compiler dependencies. For the headless ICD, `libEGL_nvidia.so.0` worked; the `libGLX_nvidia.so.0` entry did not expose `vkCreateInstance` on this host. Verify with `vulkaninfo --summary` and the actual WebGL renderer. See [NVIDIA's component documentation](https://download.nvidia.com/XFree86/Linux-x86_64/620.70.06/README/installedcomponents.html) and [udocker's runtime documentation](https://indigo-dc.github.io/udocker/user_manual.html).

## Resume and certify

Preserve the prepared root filesystem, source, audio, individual JPG frames and per-frame JSON checkpoints. After a rental stops, its persistent workspace remains available; retrieving or resuming it may require another approved rental. Existing public runtime downloads do not imply permission to rent hardware or transfer editable media.

Before encoding, require all 900 unique timestamps at 30 fps, verify every checkpoint, and record frame hashes. Encode the actual sequence, add the included sound and Beep branding, then check 1080×1920, 30 seconds, 900 decoded frames, audio levels and representative encoded frames. Record the exact runtime: user-space execution of a Docker image is not Docker Engine execution. A partial capture or a completed encode without those checks must remain labelled incomplete.
