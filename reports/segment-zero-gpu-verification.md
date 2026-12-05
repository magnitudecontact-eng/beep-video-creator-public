# Segment Zero: full-quality public-image GPU verification

**Passed:** 30 seconds, 1080×1920, 30 fps, 900 decoded frames. All 900 native frame contracts and transport hashes passed. Native rendering used 2160×3840 internal resolution, at least six motion-blur samples and the unchanged `s=2&mb=6&mbmax=32&sh=.7` query.

## What ran

A clean Linux NVIDIA L40S rental downloaded the public AMD64 Docker image, released Beep skill, complete Segment Zero 1.2.0 pack and editable demo. The source pack verified all 462 file hashes; the catalogue exposed 309 assets. The run resumed its own public-source runtime and checkpoints across rentals. No mounted Mac production folders, owner-supplied original ZIP or private GitHub credentials were used.

Nested Docker Engine was unavailable on that host. The actual capture runtime was udocker 1.3.17 P2, with direct single-process Chromium and a connected native capture driver. Each saved frame required an actual NVIDIA renderer, native resolution, blur samples and no reported rig issues. The recorded renderer was `ANGLE (NVIDIA, Vulkan 1.4.357 (NVIDIA NVIDIA L40S (0x000026B9)), NVIDIA)` with matching driver 620.70.06.

The complete frame/source/audio bundle was transferred to Higgsfield CDN with the owner's explicit approval. The rental was stopped. A fresh Linux Docker Engine container verified every frame hash, encoded the actual 900-frame sequence with the included audio and Beep marks, counted all frames, decoded the entire file and measured sound. The Mac hosted Docker but supplied no native rendering or encoding tools, original ZIP or private-repository files.

## Results and scope

- Full film: 30 seconds, 1080×1920, H.264, 30 fps, 900 decoded frames, AAC sound.
- Native frame transport hashes verified: 900/900.
- Internal native target: 2160×3840; minimum recorded blur samples: 6.
- Encoded audio: −14.16 LUFS, −2.58 dBTP.
- Branding and ending are included. Encoded proof frames at 0.5, 5, 10, 15, 20, 25 and 29.8 seconds were inspected for captions, framing and ending. The English live gallery played through the 30-second ending without a media error; style selection and its generated production brief were verified.
- Video SHA-256: `a154f942ba4aee9c8dfb57b12744346b6a5a07af83be9b678a24025d6b042913` (45,146,281 bytes).
- The existing demo narration and synthesized sound were reused; no paid voice or generation provider was tested. Word timing remains estimated.

This is a full-quality user-space Docker-image GPU capture plus Docker Engine encoding/verification. It is not a claim that the restricted rental ran Docker Engine. P1 and F3 modes failed aspects of the runtime; the native doctor did not pass its nested child-process checks on this restricted host. Those failures were retained, not suppressed. Direct component execution and the independently verified full film establish the tested route. This one film does not certify every module, operating system or external provider.

## Public files

[Full-quality 1080p film](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.9.2/Beep-Segment-Zero-GPU-Full-Quality-30s.mp4) · [complete editable capture and source](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.9.2/Beep-Segment-Zero-Full-Quality-Editable.zip) · [Docker/GPU reproduction tools](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.9.2/Segment-Zero-Full-Quality-Reproduction.zip) · [machine-readable verification](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.9.2/gpu-verification.json) · [all per-frame evidence](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.9.2/full-frame-evidence.json).

The [English live gallery](https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/) uses a lighter 720p preview and retains the earlier Mac reference and reduced Docker diagnostic under separate labels. All native source assets remain publicly downloadable through the small auto-updating skill.

## Fresh install and updates

A new empty-home Linux Docker container anonymously downloaded v4.9.1, upgraded through the actual public GitHub updater to v4.9.2, verified the new core, preserved the old installation and fetched the complete public native pack. All 462 source files, 309 catalogue paths and 232 readable native module headers passed. Selection and the English gallery link passed; simulated offline fallback retained the verified version. See [the fresh-install evidence](fresh-install-v4.9.2.json).
