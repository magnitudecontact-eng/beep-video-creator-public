#!/bin/sh
set -eu
export DISPLAY=${DISPLAY:-:99}
export LIBGL_ALWAYS_SOFTWARE=${LIBGL_ALWAYS_SOFTWARE:-1}
if ! xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; then
 Xvfb "$DISPLAY" -screen 0 1920x1080x24 -nolisten tcp >/tmp/beep-xvfb.log 2>&1 &
 TASK_DISPLAY_PID=$!
 for TASK_WAIT in 1 2 3 4 5; do
  if xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; then break; fi
  sleep 1
 done
fi
exec "$@"
