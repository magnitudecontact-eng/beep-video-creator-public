# Small installer and complete production files

The small installer is under 20 MB and provides the live gallery, Motion Prompt and source verification/setup helpers. Complete production source publication is awaiting explicit approval. Until then, obtain the complete v4.4 owner-supplied skill and run:

```
python scripts/bootstrap.py DEST --source-archive COMPLETE.skill --deep --install-container --doctor
```

Python 3 and a running Docker Engine/Desktop are host prerequisites on macOS, Windows and Linux. Video engines, browsers, FFmpeg, Blender, local models and packages are installed inside Linux Docker. Public downloads need internet and substantial disk space (allow 25 GB or more). Optional external generation/voice services need each recipient's own account. The native Studio app’s optional agent pipeline needs the recipient’s own Claude account; direct kit rendering does not.

The helper verifies versioned archive checksums, validates ZIP paths, extracts into a temporary directory, verifies all source files, then makes the installation available. New versions use separate library directories. Existing files and Docker project/model volumes remain. An existing v4.4 source is verified and reused. Explicitly changed or incomplete existing installations are reported; no automatic overwrite occurs. The installer never runs git or gh and does not read GitHub credentials.

Run `python scripts/container-runtime.py doctor` from the installed complete library to check existing devices. `--update` ensures the version pinned in the newly installed skill; it never silently follows an unpinned latest release. Keep older complete/offline packages if you need offline transfer. Dependency downloads are still needed on a machine without a populated Docker runtime.
