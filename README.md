# Beep Video Creator

## Segment Zero and the new 30-second demo (4.8.1)

[Select Segment Zero](https://magnitudecontact-eng.github.io/beep-video-styles/?view=selected&ids=segment-zero%2Fstory) · [English setup/demo guide](https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/) · [Installable skill](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.1/beep-video-creator-v4.8.1.skill)

The public skill includes the Segment Zero selector, verified public downloader and full local catalog/API readers. Run install without an archive: it anonymously downloads the complete owner-authorized 1.2.0 pack, verifies all 462 files, and exposes all 309 assets. The source ZIP is also stored in bundles/. The editable 30-second demo and Linux Docker reproduction files are public release assets. No separately owned ZIP or private GitHub account is required.

```
python skill/scripts/segment-zero.py select
python skill/scripts/segment-zero.py install
python skill/scripts/segment-zero.py status
python skill/scripts/segment-zero.py catalog --query railway
python skill/scripts/segment-zero.py setup --project /path/to/channel --font --dependencies
```

Selection works before asset setup and reports that requirement honestly. Setup uses a versioned writable companion cache and bundled caption font, with no owner GitHub login. Existing customized channel engines and episodes use the native additive update route. Node 20+, Python 3.11+, Chrome and FFmpeg are prerequisites. The native Mac rendering route was tested; Windows setup documentation is included, and fresh Windows/Linux execution of this new engine is not certified by that Mac result.

The gallery now has 677 main references and 41 fresh render-test entries. Existing product-demo, talking-head, animation and motion routes are retained. All 264 Motion Prompt references remain available through the existing verified public runtime.


Current release: **4.7.2**. The installer is about **1.2 MB compressed / 5.7 MB extracted, 73 files**, below Claude’s 30 MB extracted-upload limit. Production source trees download once as a verified public runtime; every style, guide and source file remains available.

Browse, compare and choose a direction in the [live style gallery](https://magnitudecontact-eng.github.io/beep-video-styles/), then use the small skill to create and review the video.

[Download the latest skill](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/latest) · [Twelve narrated looks](https://magnitudecontact-eng.github.io/beep-video-styles/?collection=explainers)

Version 4.6 adds the four pinned public-source extensions described below. Version 4.5 introduced collections, full-size previews, comparison, durable selections, accessible interaction motion, reusable gallery source and production-quality guidance. The v4.6 skill remains below 20 MB; see the release asset for its exact size.

Existing complete engine installations are reused:
~~~
python scripts/bootstrap.py --deep --doctor
~~~

For a new machine, supply the complete engine bundle:
~~~
python scripts/bootstrap.py DEST --source-archive COMPLETE.skill --deep --install-container --doctor
~~~

Python 3 and running Docker are prerequisites. Public dependency/model downloads need internet; optional external providers use the recipient's own account. The archive route does not need the owner's private GitHub account. The small skill adds its current quality/UI layer to the compatible v4.4 engine payload without reinstalling working models or replacing projects.

The owner describes the Beep wrapper as their own open-source work. Upstream component notices remain with their files. The gallery has no blanket paid/private-pack warning. Full production files use the existing installation or separate complete payload; do not infer an unpublished download URL from this repository.

The gallery/ folder contains the working UI source with hosted preview links and a rebuild helper. The references/ folder explains UI motion, video quality and the objective review helper in scripts/quality-check.py. Preserve canonical style IDs and share-link behavior when adapting it.

## Reproduce the UI checks

Run npm ci, then npx playwright-core install chromium, then npm test. The tests start a local server and cover browsing, comparison, focus return, five viewport sizes, reduced motion, persistent/shareable selections and failed media/storage/clipboard states. Reports and screenshots are written to test-results/. An existing Chromium browser can be selected with BEEP_CHROME; no owner's Mac path is hardcoded.

The same test package is included in the skill's assets/gallery-ui folder. Preview media checks need internet. These checks do not require the private video-production repository.

## Public-source video extensions (4.6)

[Browse and select the new styles](https://magnitudecontact-eng.github.io/beep-video-styles/extensions/) · [Watch the new recipe test](https://magnitudecontact-eng.github.io/beep-video-styles/extensions/examples/)

Includes all 124 Shotcraft recipe cards/150 variants, Stickman A1–A9 and B1–B8 plus four explicit variants, all 42 FFmpeg tools, and all 564 Awesome community listings across ten categories. Community listings are discovery references, not installed or tested engines. The small skill carries the catalogue and installers; complete public production sources are available through the verified runtime and pinned anonymous downloads. All 4,374 tracked files are accounted for, with 2,131 core files embedded. Changed files from the supplied FFmpeg archive are also preserved. Original component notices remain intact.

Story, direction, camera/action, visual continuity, sound timelines, real-product capture and final encoded-film review are connected through [the production guide](references/directing-and-story.md). Setup is documented in [the source guide](references/public-source-extensions.md). The Dockerfile in skill/assets/public-runtime supplies the public runtime prerequisites. Route-specific native packages and provider accounts are described explicitly. Existing legacy engines and projects are preserved.

```
python skill/scripts/upstream.py list
python skill/scripts/upstream.py search --query camera
python skill/scripts/upstream.py fetch video-shotcraft
python skill/scripts/prepare-public.py video-shotcraft NEW_PROJECT --full
```

No private GitHub access is required for these four extensions. Complete legacy production payloads retain their existing installation/archive route. The public downloader never activates imported account settings, hooks or MCP configuration.

## Playable tests and references (4.7)

[Select and watch all 171 new styles](https://magnitudecontact-eng.github.io/beep-video-styles/extensions/) · [264 playable Motion Prompt references](https://magnitudecontact-eng.github.io/beep-video-styles/?collection=motion) · [Download the installable skill](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/latest)

150 full-duration native Shotcraft recipes and 21 Stickman samples now have public previews. Every card retains a stable selection ID and labels model references, native compositor studies and source-example replays. The small skill stays below 20 MB. Editable test sources download separately, anonymously, with ZIP and per-file checksums. Original engines and fonts remain available through their existing routes.

```
python skill/scripts/style-test.py list
python skill/scripts/style-test.py render shotcraft:blur-slide --project NEW_PROJECT --docker
python skill/scripts/style-test.py render stickman:B7 --project ANOTHER_NEW_PROJECT --docker
python skill/scripts/reference-analysis.py SOURCE_DIR NEW_EVIDENCE_DIR --source-path assets/runtime.js --docker
```

Install Docker Desktop on Mac/Windows or Docker Engine on Linux first. The public image installs Python, Node, Chromium, FFmpeg and selected native dependencies without the owner's Mac or GitHub account. Reusable caches stay inside Linux. Existing project destinations are preserved. New model generations need the recipient's own provider account. REA 6.10.1 is optional and tested for static JavaScript reference analysis; native binary engines are separate. See skill/references/style-test-production.md and rea-reference-analysis.md.

## English gallery update (4.7.1)

All 264 current Motion Prompt examples across eleven packs are included, with English gallery names, descriptions, prompts and animated labels. This adds #241–#264 from the third landing-page effects pack. All 150 Shotcraft shots have curated English guides with component paths and reproduction commands. Previously non-English community descriptions are also readable in English; their discovery-only status is unchanged. Original source bytes and notices remain intact. The skill stays below 20 MB; optional original example media is fetched with scripts/motion-source.py and checked against its pinned source manifest.

## Upload-compatible runtime

Run `python skill/scripts/beep_runtime.py prepare` to obtain the complete public production files in a writable cache. Both archive and file hashes are checked; existing complete installations are reused. The repository retains the deferred source trees in runtime-assets/. The uploaded skill contains no nested archives. All 264 Motion Prompt examples and eleven kits are available through automatic verified runtime setup.

When piping Segment Zero catalogue/API JSON on Windows, use `python -X utf8 skill/scripts/segment-zero.py catalog` (or `api`) so both producer and reader use UTF-8. The cross-platform verifier uses that explicit mode. Docker uses its own UTF-8 Linux environment.

The [complete clean-Docker Segment Zero verification](reports/segment-zero-docker.md) records all 900 rendered frames, zero missing required tools, anonymous downloads, full-file decoding and exact diagnostic quality. The [live guide](https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/) plays both the full-quality reference and the separate Docker test.

## Automatic stable updates (4.9.2)

Start with `python skill/scripts/beep.py prepare`. It checks the public GitHub release, validates and caches newer skills without overwriting an installed library or projects, and returns the active instruction folder. The command wrapper automatically delegates to that verified version and fetches the selected engine’s assets only when missing. `--force-check` refreshes GitHub metadata; `--no-update` keeps verified local instructions. Offline/update failures retain the verified version and report a warning. See skill/references/updates.md.

The full-quality Docker test is a separate route under containers/segment-zero-full. Its result is not certified from the existing preview-quality video. See the latest verification report and gallery for actual completion status.

## Full-quality GPU verification

All 900 native NVIDIA frames were captured from public downloads through udocker P2, then hash-verified, encoded and decoded in a fresh Linux Docker Engine container: 30 seconds, 1080×1920, 30 fps, native internal 2160×3840 and at least six blur samples. No original ZIP supplied by the recipient or private GitHub access was needed. See [the verified status](reports/segment-zero-full-quality-status.json), [the report](reports/segment-zero-gpu-verification.md) and [GPU runtime guidance](skill/references/segment-zero-gpu.md). The earlier reduced Docker diagnostic remains separately labelled.
