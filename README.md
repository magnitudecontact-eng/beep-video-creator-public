# Beep Video Creator

Browse, compare and choose a direction in the [live style gallery](https://magnitudecontact-eng.github.io/beep-video-styles/), then use the small skill to create and review the video.

[Download the latest skill](https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/latest) · [Twelve narrated looks](https://magnitudecontact-eng.github.io/beep-video-styles/?collection=explainers)

Version 4.5 includes collections, full-size previews, comparison, durable selections, accessible interaction motion, reusable gallery source and production-quality guidance. The skill is about 4 MB.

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
