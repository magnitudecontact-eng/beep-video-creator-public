#!/usr/bin/env python3
"""Use bundled Motion Prompt through host Node or a public Node Docker image; no repository access."""
from pathlib import Path
import shutil,subprocess,sys
R=Path(__file__).resolve().parents[1]
if shutil.which('node'):args=['node',str(R/'scripts/motion-prompt.mjs'),*sys.argv[1:]]
elif shutil.which('docker'):
 from beep_runtime import resolve_runtime
 R=resolve_runtime(R)
 args=['docker','run','--rm','--mount',f'type=bind,src={R},dst=/library,readonly','node:22.14.0-bookworm-slim','node','/library/scripts/motion-prompt.mjs',*sys.argv[1:]]
else:raise SystemExit('Motion Prompt needs Node.js or running Docker. The live style gallery works in any browser.')
raise SystemExit(subprocess.call(args))
