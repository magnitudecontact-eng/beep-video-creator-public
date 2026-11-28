# Installation and updates

The small skill includes the live gallery, Motion Prompt, reusable gallery UI source, motion tokens, quality references and objective video checks. The complete engine payload is supplied separately and verified with checksums.

On an existing machine, run Python 3 with scripts/bootstrap.py --deep --doctor. Compatible v4.4.x and later v4 engines are reused. Skill/UI quality version 4.5 does not require reinstalling unchanged video engines, models or projects.

On another machine with Python and running Docker, supply the complete production archive:
~~~
python scripts/bootstrap.py DEST --source-archive COMPLETE.skill --deep --install-container --doctor
~~~

This archive route needs no private GitHub account. Public dependency/model downloads still need internet. Docker provides the Linux engine environment on Mac, Windows and Linux hosts. Optional external generation providers and the native Studio app's optional agent pipeline use the recipient's own account.

SKILL_ROOT is this small skill. LIBRARY_ROOT is returned by bootstrap. Read the new production-quality.md from SKILL_ROOT alongside the native engine guide from LIBRARY_ROOT. The quality layer remains available when using the unchanged complete v4.4 runtime bundle.

The working UI reference is in assets/gallery-ui. Serve that folder with any local static web server; its media URLs point to the live gallery, so preview media needs internet. Local Motion Prompt commands read their bundled code without network once Node/Docker exists. Never claim a complete public production-download URL exists unless it has actually been published and tested.
