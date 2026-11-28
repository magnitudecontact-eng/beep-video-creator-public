# Beep Video Creator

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

Includes all 124 Shotcraft recipe cards/150 variants, Stickman A1–A9 and B1–B8 plus four explicit variants, all 42 FFmpeg tools, and all 564 Awesome community listings across ten categories. Community listings are discovery references, not installed or tested engines. Every instruction/script/schema/font is embedded in skill/; heavy source media is available through pinned anonymous public downloads with archive and per-file verification. All 4,374 tracked files are accounted for, with 2,131 core files embedded. Changed files from the supplied FFmpeg archive are also preserved. Original component notices remain intact.

Story, direction, camera/action, visual continuity, sound timelines, real-product capture and final encoded-film review are connected through [the production guide](references/directing-and-story.md). Setup is documented in [the source guide](references/public-source-extensions.md). The Dockerfile in skill/assets/public-runtime supplies the public runtime prerequisites. Route-specific native packages and provider accounts are described explicitly. Existing legacy engines and projects are preserved.

```
python skill/scripts/upstream.py list
python skill/scripts/upstream.py search --query camera
python skill/scripts/upstream.py fetch video-shotcraft
python skill/scripts/prepare-public.py video-shotcraft NEW_PROJECT --full
```

No private GitHub access is required for these four extensions. Complete legacy production payloads retain their existing installation/archive route. The public downloader never activates imported account settings, hooks or MCP configuration.
