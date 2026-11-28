# Four fully pinned public extensions — runtime delivery 4.7.2

The verified production runtime contains all source documentation, scripts, recipe cards, schemas, manifests, style definitions, fonts and notices from the four reviewed repositories. The upload-compatible installer downloads that runtime once through scripts/beep_runtime.py; it does not carry those large source trees inside the upload. Heavy images, video, audio and archive/PDF payloads remain downloadable from anonymous public, commit-pinned source URLs. Every file is listed in upstream-delivery-inventory.json as bundled-core, bundled-alias or verified-public-download. The complete manifests retain file hashes and source archive hashes. Source-review coverage also records differences from the supplied ZIPs; changed supplied FFmpeg files are retained in assets/supplied-revisions. No style definition is omitted to reduce size.

## Portable entry points
Invoke Python scripts using Python 3 (on Windows, `py -3` can replace `python`). From the installed skill:

```
python scripts/upstream.py list
python scripts/upstream.py search --query product
python scripts/upstream.py fetch video-shotcraft
python scripts/upstream.py status video-shotcraft
python scripts/upstream.py path video-shotcraft
```

Fetch accepts `--cache DIR` and `--archive DOWNLOADED-PINNED.zip`. BEEP_UPSTREAM_CACHE overrides the default `~/.cache/beep-video-creator/upstream`. Fetch verifies the archive before safe extraction, verifies every tracked file, resolves internal links as portable copies, reuses a verified cache and refuses to overwrite a modified source. Downloads need no git client, private repository or GitHub login. The catalogue can be searched immediately; the core source definitions can be read offline after runtime preparation; full asset retrieval and package installation require internet. Preview MP4s hosted in upstream release assets are separate from tracked repository snapshots; Shotcraft previews use its public gallery rather than pretending those MP4s are in git.

The downloader does not execute imported setup hooks, register MCP servers, install every Awesome project or make paid model calls. Imported .claude configuration remains inert inside assets/upstream. Read it only as source context. Never copy it to an active global configuration merely because it is present.

## Isolated runtime setup
The additional Dockerfile is assets/public-runtime/Dockerfile. Build it with `docker build -t beep-public-v46 assets/public-runtime`, then run it with the skill mounted read-only and a writable project/cache directory. On Mac, Windows and Linux, install and start Docker first. The image supplies Node 22, Python 3.11 and Debian Trixie FFmpeg/FFprobe 7.1+, fonts and build tools. No owner's Mac paths or caches are required. Build needs the public Debian/Node registries. Native npm/Python dependencies remain route-specific:

- FFmpeg: Python 3.10+ standard library, FFmpeg/FFprobe 6.1+. Its contract doctor reports optional filters rather than promising every codec build has them.
- Shotcraft: copy the selected template/demo and supporting source to a project outside the installed skill; preserve its package.json/package-lock.json. Use `npm ci` when the native lock exists, otherwise `npm install`; run its documented Remotion command. Screenshots, fonts and sample assets used by the chosen composition must resolve locally. The template pins Remotion 4.0.484. A test of a single composition is not proof every recipe has been re-rendered.
- Stickman B: resolve/download the complete stickman-video-director snapshot, then copy skills/directing-stickman-videos to a writable project runtime. Run `npm ci` if its lock exists, otherwise `npm install`, then `node scripts/autopilot.mjs doctor` and `workflow --style B1 --ratio 16:9`. Node >=20, native canvas 0.1.100 and sharp 0.35.5 are specified by the source. B6 additionally requires its documented Python painting environment; B8 uses scripts/requirements-b8.txt in its own Python environment. Its exact requirements and native doctor decide readiness. No downloaded native renderer is a substitute for story-specific artwork or artistic acceptance.
- Stickman A: all prompt, story and style contracts are bundled. Actual generation uses the recipient's chosen model provider/account, available durations and separate usage charges. There is no local model weight implicitly bundled by this skill.
- Awesome: all 564 registry rows and ten output categories are indexed. Its upstream grades remain attributed third-party assessments. Choose and review a project before fetching or running it; the registry's links do not mean those 564 independent engines are installed, secure or tested by Beep.

For a writable copy without node_modules or user config, use `python scripts/prepare-public.py SOURCE DEST --full`. It resolves the verified snapshot and copies it to a new destination, refusing to overwrite. Without --full it prepares and copies the verified runtime core (media-heavy routes will need the full snapshot). It never runs package lifecycle scripts automatically. Use native source setup steps above inside that copy or inside Docker.

## Existing installations
This is an additive extension. The original bootstrap still resolves compatible existing Beep engine installations and the separate full legacy payload. The new public sources do not require the owner's private repository. They do not turn unpublished legacy engine payloads into a public download. Keep existing models, credentials and projects in their current runtime locations; the source downloader creates a separate versioned cache. Use current story/quality guides from this small skill alongside native engine docs.

Identical large source files are stored once per repository. upstream-aliases.json records every original path and exact shared file hash. prepare-public.py restores those duplicate paths in the writable runtime; full public downloads already contain them. This saves space without dropping fonts, art, code or style definitions.

The Shotcraft retired-demo manifest is also indexed separately as archived_entries, with exact source paths. Search it using `upstream.py search --include-archived --query WORDS`. Retired demos are preserved for compatibility, not silently recommended as current recipes.

For a selected deferred asset, download just that file with `python scripts/upstream.py asset stickman-video-director --file skills/directing-stickman-videos/assets/b1/approved-2026-10-23.mp4 --output NEW_RUNTIME/skills/directing-stickman-videos/assets/b1/approved-2026-10-23.mp4`. Only exact tracked paths are accepted; the pinned bytes and SHA-256 are checked, and modified outputs are preserved. This supplies the native B1 reference without downloading unrelated media. Other styles use their own manifest-listed resources.
