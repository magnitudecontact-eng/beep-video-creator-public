# Segment Zero clean Docker verification — 5 December 2026

The complete 30-second native film rendered in a fresh Linux ARM64 Docker container on an isolated new Linux VM. There were no mounted Mac folders, owner credentials, private GitHub repositories, preinstalled Beep tools or user-supplied ZIPs. The public skill, full pack and editable scene/audio downloaded anonymously. No pre-rendered MP4 was supplied to the render stage.

## Results

- Native film: **900 rendered frames, 30 seconds, 1080×1920 delivery, 30 fps**, H.264/AAC; complete decode passed.
- Core readiness: **0 missing requirements**, 7 documented warnings.
- Source: **462 native files verified**, **309 catalogue paths**, **232 accessible native modules**.
- Fresh tools: Node/npm, Chromium, Python/venv, Git, FFmpeg/FFprobe, pinned three and Puppeteer packages, caption font, and all nine pinned editable-demo Python requirements.
- Anonymous pack-download and catalogue-path checks passed on fresh macOS, Windows and Linux GitHub runners.
- The final Docker recipe also passed a second empty-container setup and three native proof frames. Its browser wrapper permission is explicitly set, so it does not rely on executable bits surviving Windows extraction.
- Render workers: 3; full-film render/initial validation time: 1520.4 seconds.
- Encoded audio: -14.46 LUFS, -2.58 dBTP. Included sample narration/audio was downloaded, not regenerated using a paid provider.

## Quality and scope

This complete-film execution test used **native diagnostic preview quality**, `s=.25&sm=512&pcss=0&mb=1&mbmax=2&sh=0`. The internal 3D scene target is **270×480**, composited with full-resolution captions into 1080×1920. It is **not a full-quality production render**. It uses the original native scene, character animation, camera, lighting, post chain and all 900 time steps. The full-quality software benchmark was stopped due to speed; default full settings remain available. The previously published full-quality Mac demo is a separate artifact.

The native doctor's warnings cover upstream Linux support status, absent interactive Claude CLI, optional Whisper alignment, optional Remotion, the doctor's separate demo-path convention, an optional guide, and RAM below the upstream 16 GB recommendation. They do not represent missing required rendering dependencies. Neither a GPU container route nor every asset combination/paid provider was certified. Encoded proof-frame review does not establish subjective audio/pronunciation approval. Word timings in this diagnostic source remain estimates.

## Public downloads

- [Skill v4.8.2](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/beep-video-creator-v4.8.2.skill)
- [Complete native pack](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/segment-zero-style-1.2.0.zip)
- [Editable demo source](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/Beep-Segment-Zero-30s-editable-project.zip)
- [Docker setup kit](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/Segment-Zero-Docker-Reproduction.zip)
- [English gallery and selection](https://magnitudecontact-eng.github.io/beep-video-styles/?view=selected&ids=segment-zero%2Fstory)

Skill SHA-256: `44f0c565106cea13485f5ac8b0675e00978218e13f5a0a512c7352e0ebad668c`. Docker video SHA-256: `c95724a740a6e8b27a2e0cd897f70af52748b2d0e9b19b108e81779487ee1311`.
