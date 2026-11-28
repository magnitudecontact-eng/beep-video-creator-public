# All 171 new style tests — reproducible public routes

The gallery contains 150 full-duration native Shotcraft recipe renders and 21 Stickman references (nine principal A model directions, four explicit A variants, eight B code directions). Stable IDs are unchanged. Their exact kind, dimensions, duration, media SHA-256, source route, requirements and preview URL are in style-tests.json.

- Shotcraft: tuned native source components, supporting fixtures and textures; flash-cut has an explicit scene-pair wrapper around the native FlashCut component.
- Stickman A: new model-generated references with style-specific drawing/character contracts and a shared eight-second causal story. Generation parameters are supplied; a new generation requires the recipient's own connected provider account. A rendered reference is not a guarantee that every future generation follows every character constraint.
- B1: native source example with additional story-led illustration reveals, actual measured/pixel motion checks and encoded review evidence.
- B2–B4: new scene art plus coded contact/acting and the native compositor API. These are diagnostic style studies, not full-production approval through the native new-story gate. B3 uses the actual television finishing; B4 preserves white gloves and its illustrated scene grammar.
- B5: silent stage-only mechanism example, without presenter/narration. B6: a 7.5-second native example replay. B7: a new pixel story using native drawing/type primitives and authored action. B8: native painted-cel replay of source time 4.65–12.65. Replays and stage tests are labelled and are not passed off as new original films.

All 171 outputs passed complete-file decode and stream checks. Four proof frames from every output were inspected for the test-gallery review. Those sampled frames do not establish full normal-speed creative review, narration listening or a new client's production acceptance. Apply the original production-quality guide and the selected native style's story, art, audio and review gates to each new film.

## Use from a fresh installation

Python 3 and Docker are host prerequisites for the portable route. Use a new project directory; existing destinations are preserved. In Windows, py -3 can replace python. The commands do not need the owner's private repository or installed Mac tools.

```
python scripts/style-test.py show shotcraft:blur-slide
python scripts/style-test.py render shotcraft:blur-slide --project NEW_PROJECT --docker
python scripts/style-test.py render stickman:B7 --project NEW_PIXEL_PROJECT --docker
python scripts/style-test.py prepare stickman:A4 --project NEW_MODEL_BRIEF
```

The helper verifies and caches the 11 MB editable-source payload. It obtains only selected heavy native assets from pinned anonymous public URLs, restores deduplicated files, installs native dependencies in an isolated cache and exports the editable project. The Docker path copies files into the Linux container rather than relying on host-folder sharing; this also works with Docker contexts that cannot mount the Mac's workspace. Supply --docker-context NAME when needed.

Without --docker, the chosen route needs a supported Node/npm, Python 3.10+ and FFmpeg/FFprobe 6.1+ on PATH. Shotcraft retains its exact package-lock.json and Remotion 4.0.484. B routes install their own native package lock and a separate Python environment with Pillow 11.3.0, NumPy 2.0.2, SciPy 1.13.1 and OpenCV headless 4.11.0.86. Selected dependencies are reused rather than reinstalling existing engines or copying the complete studio into each project.

The B6 adapter ignores only nonexistent CPython bytecode-cache read probes, which supply no input data; it retains checks on actual files and undeclared source/art. Its original/adapted hashes and reason are retained in the editable test payload. This fixes a false dependency-audit failure without creating an artistic approval or ignoring unknown input assets.

Model A prepare writes the exact generation request and account requirements. The helper does not embed API keys or silently submit paid jobs. Use your own connected provider to create new footage. Public gallery previews are viewable without that account.
