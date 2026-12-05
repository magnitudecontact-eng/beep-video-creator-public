# Native full-quality NVIDIA Docker route

Requires a Linux NVIDIA GPU host, working driver and NVIDIA Container Toolkit. This is a hardware route to validate on the selected machine, not a promise that every cloud rental supports nested Docker or graphics-driver exposure. It uses the same native full-quality capture as segment-zero-full, with Vulkan instead of forced SwiftShader. It must report an actual NVIDIA renderer before a complete render is accepted. Reference: https://chromium.googlesource.com/chromium/src/+/HEAD/docs/gpu/using-gpu-hardware-in-headless-chrome.md .

```
docker build -t beep-segment-zero-gpu containers/segment-zero-gpu
docker run --gpus all --shm-size=3g -e NVIDIA_DRIVER_CAPABILITIES=graphics,utility,compute -e BEEP_RENDER_WORKERS=1 -e BEEP_FULL_FRAME_LIMIT=1 --name beep-gpu-benchmark beep-segment-zero-gpu
```

Check renderer identity, resolution, samples and frame time before the complete run. The one-frame benchmark is not a completed video. Repeat in a fresh container without BEEP_FULL_FRAME_LIMIT for all 900 frames. Public assets download automatically; no separately supplied original ZIP or private repository is required. A rental consumes the recipient’s own credits and needs their cost approval. Stop conditions and any spending cap are agreed for that run; the skill does not rent hardware automatically.
