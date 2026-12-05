# Automatic updates and asset preparation

When the skill is invoked, `python scripts/beep.py prepare` checks the latest stable public release at https://api.github.com/repos/magnitudecontact-eng/beep-video-creator-public/releases/latest . Metadata is reused for five minutes; `--force-check` checks immediately. This is invocation-time updating, not a background service while the app is closed. If a newer version is found, download its small .skill into a writable cache, verify its release SHA-256 (and GitHub asset digest when supplied), archive bounds, paths, every manifested file and declared version. Only then activate it atomically.

The result names the active version and folder. Read the active folder’s SKILL.md when it changes. For normal commands, `beep.py` delegates to that folder automatically:

```
python scripts/beep.py gallery --ids segment-zero/story
python scripts/beep.py segment-zero catalog --query railway
python scripts/beep.py segment-zero setup --project /path/to/channel --font --dependencies
python scripts/beep.py runtime prepare
python scripts/beep.py style-test show shotcraft:blur-slide
```

Selection links need no large asset download. Segment Zero catalog/API/setup/render commands automatically fetch the publicly hosted companion only when a verified local copy is absent. All 462 source files are checked; existing complete Claude/Codex companion installations and the versioned cache are reused. Other public production sources retain their verified lazy runtime downloader. Dependencies and optional provider accounts remain specific to the selected engine; no one inherits the owner’s credentials.

Updates live under ~/.cache/beep-video-creator/skill-updates/versions/; BEEP_UPDATE_CACHE selects another writable location. Installed skill folders, project source, existing models and engine files are not overwritten. Old cached versions remain available. Releases are selected only when newer; a lower public tag cannot downgrade a newer installed/cached copy. Existing episodes keep their own frozen native engine. Record the skill/engine version in the production handoff.

`python scripts/update.py check` reports availability without downloading a newer skill. `python scripts/update.py prepare --offline` uses verified local instructions only. `beep.py --no-update ...` or BEEP_AUTO_UPDATE=0 suppresses update checks; this does not suppress asset downloads explicitly needed by the chosen command. If GitHub is offline/rate-limited or an update fails validation, the verified current version is retained and a warning is reported. Missing uncached production assets still need an internet connection. A damaged active cache fails verification instead of executing altered code. Never label an offline fallback as a fresh latest-version check.

The checksum protects integrity relative to the trusted public GitHub release; it is not a separate cryptographic publisher signature. Automatic checks do not run imported hooks or change accounts, provider permissions, or system settings.

If the host has no Python, use the public Docker setup route: its image installs Python and checks/downloads the latest skill inside Linux. That route requires Docker on the host, not a separate host Python installation.

## Full-quality Docker evidence
Use the public Segment Zero guide and its verification report for the actual tested quality. Full quality is `s=2&mb=6&mbmax=32&sh=.7`, with a 2160×3840 internal scene and 1080×1920 delivery. A reduced diagnostic preset is not full-quality evidence. The full-quality runner preserves per-frame metadata and can resume its 900-frame sequence. Only call that route verified after the complete native sequence and encoded-file checks pass; setup/proof frames alone do not establish that result.
