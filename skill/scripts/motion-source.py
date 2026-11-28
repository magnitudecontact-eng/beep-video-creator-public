#!/usr/bin/env python3
"""Download the complete pinned public Motion Prompt source, including optional examples."""
from pathlib import Path
import argparse,json,importlib.util
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',type=Path,default=Path.home()/'.cache/beep-video-creator/public-sources');p.add_argument('--archive',type=Path);a=p.parse_args();spec=importlib.util.spec_from_file_location('beep_upstream',ROOT/'scripts/upstream.py');u=importlib.util.module_from_spec(spec);spec.loader.exec_module(u);record=json.loads((ROOT/'references/motion-prompt-source.json').read_text());print(u.fetch(record,a.cache,a.archive))
