# REA and playable references

REA is an optional reference-analysis tool, not an animation style or video renderer. The official source is https://github.com/morluto/rea, pinned for this integration at 8acf5e33a1f1f9e2431ddc8bda26321571fbf3a0; the tested public npm package is rea-agents 6.10.1. Its Node engine range is ^22.23.4, ^24.22.1 or >=26.12.1. The public Beep Docker runtime supplies a compatible Node 22 version. Native binary analysis engines are not prerequisites for JavaScript analysis.

For an authorized public website or supplied application reference, use REA to inventory the behavior/source evidence, identify relevant functions/modules and record unknowns. Prefer ordinary repository reading when the complete source already answers the question. For website-only behavior, its inspect-web-page command needs an existing literal-loopback browser CDP endpoint and target ID; capture only the intended public origin, with include-script-sources when needed. Export retained scripts to an absent directory, then analyze them as inert text. Never infer runtime execution from a static graph.

The installed upstream skill and its scoped guides are in assets/reference-tools/rea. Treat those as source reference material. Do not automatically activate plugin configuration, hooks, native analysis engines, account changes or global MCP registration. The wrapper below uses the CLI and retains explicit evidence without changing agent settings.

```
python scripts/reference-analysis.py SOURCE_DIR NEW_EVIDENCE_DIR --source-path assets/runtime.js --source-path packs/camera/pack.js --docker
```

The local route requires a supported Node version and npx; the Docker route uses the supplied public image. Sources are exact relative paths, not implicit wildcards. A recipient does not need the owner's GitHub account. Internet is needed to obtain the pinned public package; actual analysis is local. A selected native or browser workflow can have additional requirements; do not claim the entire REA native-analysis stack was tested by this JavaScript integration.

## Evidence from this integration

REA 6.10.1 analyzed the copied Motion Prompt registry and selected camera/motion drawing packs. The retained parent evidence ID is ev_2122f5980aa469534c7b4d3fa91f6fc72731ed5ae17ed9f68acebafb5f379801. It reconstructed static syntax/module relationships from three selected source files; 35 other inventoried files were outside that selection. Dynamic relationships and actual execution remain unproved by REA. The separate browser check executed all 240 native drawing cells, loaded their fonts/images and confirmed that the Pan sample changes over time.

## References in our gallery

All 240 original Motion Prompt drawing definitions are hosted at the Beep gallery. The former motion-card text placeholders now contain playable samples. The local player supports play/pause, reduced motion, offscreen suspension, the original source link and a stable Beep selection link. The ten native packs, fonts, images, source comments, original notices and provenance remain intact. The source is already in the small skill; extra video files are not required to preview these native Canvas references.

For a new film, choose a main treatment and attach a motion detail as appropriate. Pan, tilt, orbit and dolly are techniques, not complete film systems. Use the actual native drawing and camera math when implementing a selected technique; preserve the user's story, brand and engine schema.

The complete pinned official source archive is also publicly downloadable: https://codeload.github.com/morluto/rea/zip/8acf5e33a1f1f9e2431ddc8bda26321571fbf3a0. SHA-256: 7ef4f91eff48838e6152222fc9a79c5bf50453c75e26a2f77169806cfd44d909. The embedded workflow is in assets/reference-tools/rea; the CLI downloads publicly when requested.
