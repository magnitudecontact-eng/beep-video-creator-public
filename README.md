# Beep Video Creator

Small installable skill; complete production source and assets download from public, checksum-verified releases. No private GitHub repository or owner account is required.

[Live style gallery](https://magnitudecontact-eng.github.io/beep-video-styles/) · [12 narrated explainer looks](https://magnitudecontact-eng.github.io/beep-video-styles/?category=12+explainer+styles)

Download the `.skill` from the release. Extract/install it into your local skill folder, then run:

```
python scripts/bootstrap.py --deep --install-container --doctor
```

Python 3 and running Docker are host prerequisites on Mac, Windows and Linux. Public dependencies/models need internet; allow at least 25 GB disk space. Optional external generation providers need the recipient's own account.

The versioned source ZIP contains every managed library file and Docker configuration. The prepared scene ZIP is a second release asset. The small installer contains the gallery, routes, Motion Prompt and download checksums. Existing verified source and Docker engine/model/project caches are reused. New versions install separately; changed files are reported without overwriting them.

All included source retains its original author and licence notices. Animated Shorts Studio v1.4.0 replaces the mistakenly supplied mascot package. See the bundled attribution and per-source notices. Future client footage and credentials are not part of this public distribution.
