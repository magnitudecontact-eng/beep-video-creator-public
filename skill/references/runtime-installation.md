# Upload-compatible installer and complete runtime

The previous 4.7.1 archive was 19 MB compressed but about 50 MB expanded; Claude rejected it because its extracted files exceeded 30 MB. Claude also limits an upload to 200 files. This edition keeps both sizes within explicit limits and uses fewer than 100 files; the build budget rejects more than 180. Production source files are a separate public release asset, downloaded only when needed. They are not nested inside the skill archive. No styles or source files are discarded.

```
python scripts/beep_runtime.py status
python scripts/beep_runtime.py prepare
python scripts/beep_runtime.py verify
```

Use the returned complete runtime directory when reading native guides under assets/upstream or supplied revisions. prepare-public.py and check-public.py resolve it automatically. Shotcraft test renders use the existing separate editable test payload; Stickman code routes prepare their native core automatically. All 264 Motion Prompt references and eleven kits remain available in the runtime. Their CLI prepares the runtime automatically; the catalogue and live previews are available immediately. Live galleries remain public and English.

The runtime installs into a versioned writable cache, never into a read-only uploaded skill. BEEP_RUNTIME_CACHE or --cache selects another location. Repeated runs verify and reuse the same installation. Existing complete local libraries are reused directly. Modified caches and existing project destinations are preserved and reported; no background hooks, account settings or agent configuration are activated.

For an offline machine, download beep-public-runtime-v4.7.2.zip from the public release and use --payload-archive PATH. Internet is otherwise needed for public assets and package dependencies. A provider account is needed for new model-generated footage. Python and Docker remain prerequisites for portable native rendering.

The release builder checks archive compressed bytes, sum of ZIP member sizes, file safety, catalogue completeness and hashes. Its tests extract into a fresh location, prepare the runtime, verify every source file, render representative native examples and preserve an existing complete installation.
