# Segment Zero native final-quality Docker test

This separate route preserves all 900 full-quality frames and their evidence before encoding. Native query: `s=2&mb=6&mbmax=32&sh=.7`. Each frame must report a 2160×3840 internal target and at least six native motion-blur samples. Original engine files are unchanged; capture orchestration gains longer software-rendering timeouts, frame checkpoints and metadata. Final delivery remains 1080×1920, 30 fps, H.264/AAC with sound and Beep marks.

The Dockerfile installs public tools. The runner anonymously downloads the latest stable small skill with its checksum, the public original pack (all 462 file hashes), and pinned editable demo source. It mounts no host assets or private GitHub credentials. Required Node/Python packages and the native doctor run before capture.

```
docker build -t beep-segment-zero-full containers/segment-zero-full
docker run --name beep-native-full --shm-size=3g -e BEEP_RENDER_WORKERS=3 beep-segment-zero-full
docker cp beep-native-full:/out ./full-quality-result
```

Software rendering can take many hours. Use 16 GB or more container RAM for three workers. Completed frame JPEGs and sidecar JSON live in /work/channel/full-frames; restarting the same container resumes those checkpoints. This test folder is disposable and separate from production projects. `BEEP_FULL_FRAME_LIMIT=1` captures a benchmark only and never marks a complete film passed. Only a complete 900-frame evidence set and successful output decode establishes a full-film result. Setup success, benchmark frames and the older reduced-quality Docker film are separate evidence.

A GPU-capable Linux Docker host can use containers/segment-zero-gpu after its hardware preflight; it is not the software wrapper here. Public verification reports and the live gallery state the actual tested backend and completion status.
