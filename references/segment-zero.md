# Segment Zero 1.2.0 in Beep Video Creator

Use this route for story-led vertical 3D films with the pack's flat inked puppet characters in detailed lit worlds. It complements Keyframes/product demos, Shotcraft, people treatments and the existing Beep library. It does not replace those engines. This is a full local companion integration, not a rewritten approximation of the engine.

## Resolve the files and discover the assets

`python scripts/segment-zero.py status` locates and verifies all 462 original package files. The local full installation stores them under `assets/packs/segment-zero/`; BEEP_SEGMENT_ZERO_ROOT can point to an unchanged unzipped marketplace. Every original file, including notices, is retained byte for byte. `references/segment-zero-manifest.json` records hashes; After the original archive is installed, `segment-zero.py catalog` discovers all 104 preview groups, 87 characters, 76 materials and 42 skies directly from that local pack (309 assets). The public catalogue stores only Beep integration metadata. The inventory includes the seven skills, native engine, tools, setup helpers, templates, reference images and catalog previews. Read CATALOG.md for its visual groups and `segment-zero.py api --query portal` for the local native module headers and APIs. The complete original archive, including native source, is downloadable from the public release.

On another machine, download the verified complete public pack:

```
python scripts/segment-zero.py install
python scripts/segment-zero.py catalog --query railway
python scripts/discover.py "Segment Zero snowy railway story"
```

The installer verifies the archive and every original file, refuses changed destinations and unsafe ZIP paths, and uses a writable versioned companion cache. It needs no private GitHub repository. The small Beep upload contains the route, helper and full inventory; it does not embed the companion's hundreds of files inside an upload subject to Claude's 200-file limit. The owner has authorized public distribution of this supplied archive. Original file bytes and third-party component notices are preserved.

For Claude Code, add the unzipped marketplace with `claude plugin marketplace add ABSOLUTE_PACK_FOLDER`, then `claude plugin install segment-zero-style@segment-zero-style`. The equivalent slash commands work inside Claude Code. Restart the session to discover all seven skills. This is a Claude Code plugin; do not assume Claude web's instruction-only uploads provide local GPU execution.

## Setup that preserves existing devices

```
python scripts/segment-zero.py setup --project ABSOLUTE_CHANNEL_FOLDER --font --dependencies
python scripts/segment-zero.py doctor --project ABSOLUTE_CHANNEL_FOLDER
python scripts/segment-zero.py new --project ABSOLUTE_CHANNEL_FOLDER --slug my-film
```

The helper calls the original installer. An existing engine uses its additive `--extras` route: custom engine files stay, replacements appear as .new when required, and existing episodes keep their frozen engine copies. The wrapper never requests a full engine swap. Node 20+, Chrome, FFmpeg/FFprobe and Python 3.11+ are prerequisites. three is exactly 0.170.0 and this integration pins puppeteer-core to 24.37.2; npm writes a lockfile. Montserrat and its OFL notice are included in the small integration, so setup --font can install captions offline without replacing an existing caption font. Optional Remotion post processing, voice/image providers and music accounts remain optional and use the recipient's own access. Run the native doctor and GPU test before claiming a machine ready. Supplied upstream support targets macOS and Windows; Linux execution is not certified by this integration.

## The full production workflow

1. **Start and niche:** read sz-start, then sz-setup or sz-niche as appropriate. Preserve the user's established Beep identity. Use the catalog to pick ready worlds, character packs, props, materials and skies; record exact module IDs. Avoid spending a session inventing a new channel when the user only requested a sample.
2. **Story:** read sz-story and its design/script/timeline references. Build a drawable hook, a physical plant and payoff, and 1–2 visible actions per sentence. Real claims need verified sources; label fiction and example replays accurately. Record design, script, line IDs, budget and story approval. Do not invent approval records.
3. **Voice and clock:** approved voice or the documented picture-only route; timeline words with t0/t1/line, dur and optional film_dur. Drive animation/camera/sound via T(i), TL_(n), etc. Estimated word times must remain labelled until aligned to real voice. Local diagnostic narration is not an ElevenLabs provider test.
4. **Look targets:** read sz-visual/references/look-targets.md. Character references first, then scene anchors, cast/asset sheets and key frames. Use the documented pack-only option when no generation is commissioned, stating that project-specific image targets and paint-overs were skipped. Review characters against char_01_hero. Keep normal user anchor, look-frame, animatic and final stops; a diagnostic render cannot mark these approved.
5. **Build:** use the original engine, figure rig, costume/acting libraries, real metre scale, materials, light states and post chain. Copy the engine per episode with new-episode.mjs and add modules through its import graph. Never replace it with generic 3D capsules or flat slides. Read the chosen modules' headers. Use deterministic updates and set the complete scene state on every frame.
6. **Camera and polish:** one continuous camera by default, explicit reasons for cuts, focus tracks, readable foreground/middle/background, phone-safe characters/captions and a clear payoff. Native preview s=1; final s=2&mb=6&mbmax=32&sh=.7. Do not advertise a reduced render as full-quality native output.
7. **Sound:** read sz-sound and its music/SFX/mix guides. Four layers: score, ambience, character sounds and synchronous event hits. Use approved recordings or clearly identify synthesized diagnostic audio. Native target −14 LUFS, ≤−2 dBTP; log cues and inspect the first five seconds. No implicit paid voice/image/music calls.
8. **Review and delivery:** native framecheck, camcheck, lookcheck, grid/hole checks and a caption-free strip, plus the Beep encoded-file checker. Measure contacts and foot slide when relevant; inspect first/last/transition frames and actual encoded film. Preserve findings and open items rather than treating an exit code as creative approval. Deliver H.264/AAC 1080×1920 30fps, project source, timeline, cue sheet, mix/quality reports and thumbnail. sz-publish supplies packaging and optional upload; a request to render does not authorize posting.

## Commands and guide locations

Every native path below is relative to PACK_ROOT/plugin/skills/:

| Capability | Entrypoint |
|---|---|
| Routing, workspace state, model guidance | sz-start/SKILL.md and references/ |
| Installation, doctor, additive updates, connectors | sz-setup/SKILL.md, scripts/ and references/ |
| Niche, identity, palette, topics | sz-niche/SKILL.md, templates/ and references/ |
| Story, budget, voice, word timeline | sz-story/SKILL.md, templates/ and references/ |
| 3D rig, world, cameras, lighting, all assets | sz-visual/SKILL.md, CATALOG.md, engine/, catalog/, look_pack/, stages/, tools/, references/ |
| Music, ambience, cues, mastering | sz-sound/SKILL.md and references/ |
| Quality, post layer, thumbnail, delivery, optional upload | sz-publish/SKILL.md and references/ |

Stills: `python scripts/segment-zero.py render --project CHANNEL --slug my-film --stills 0.5,2.5`.
Final picture: same command with `--final`; audio mixing and delivery use the native sound/publish guides. Explicit absolute project and cache paths avoid the relative-cache symlink problem discovered in the older Shotcraft helper; that older helper is not changed by this integration.

## Public selection and fresh setup

The stable treatment ID is `segment-zero/story`. The English gallery is https://magnitudecontact-eng.github.io/beep-video-styles/?view=selected&ids=segment-zero%2Fstory and the setup/demo guide is https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/ . `python scripts/segment-zero.py select --project NEW_BRIEF` writes a portable Beep selection record before assets are installed. On a fresh machine, run install to download the verified public pack, then status (462 hashes), catalog (309 local assets), setup --font --dependencies, and doctor. Asset availability is reported explicitly; selecting a preview alone does not install the native pack. No owner GitHub login is used.

## Public companion download (4.8.2)
The owner has confirmed ownership and authorized public redistribution of the supplied pack. Run `python scripts/segment-zero.py install` to download it without a ZIP or private repository. SHA-256 and all 462 file hashes are checked before use. `--archive` remains available for offline installation. Original package files and third-party notices are preserved. The public editable demo is available in the same release. Docker instructions are in references/segment-zero-docker.md.
