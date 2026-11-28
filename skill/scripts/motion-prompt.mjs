#!/usr/bin/env node
import path from 'node:path';import os from 'node:os';import{fileURLToPath}from'node:url';import{spawnSync}from'node:child_process';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),bundle=path.join(root,'assets/bundles/motion-prompt');
const result=spawnSync(process.execPath,[path.join(bundle,'skills/motion-prompt/scripts/motion-prompt.mjs'),...process.argv.slice(2)],{stdio:'inherit',env:{...process.env,MOTION_PROMPT_BASE:path.join(bundle,'api/v1'),MOTION_PROMPT_CACHE:process.env.MOTION_PROMPT_CACHE||path.join(os.tmpdir(),'beep-motion-prompt-cache')}});if(result.error){console.error(result.error.message);process.exit(1)}process.exit(result.status??1);
