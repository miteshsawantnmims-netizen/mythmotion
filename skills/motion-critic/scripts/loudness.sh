#!/usr/bin/env bash
# Integrated loudness, loudness range, true peak, and short-term loudness each second.
# Adapted from echris6/motion-video-kit (MIT, Copyright (c) 2026 echris6). See CREDITS.md.
# Usage: loudness.sh film.mp4
set -euo pipefail
f="$1"
out=$(ffmpeg -hide_banner -i "$f" -af ebur128=peak=true -f null - 2>&1)
echo "$out" | grep -E "^ +(I|LRA|Peak):" | tr -s ' '
echo "targets: web/social -14 LUFS (calm -16), true peak <= -1 dBTP, energetic LRA >= 3 LU"
echo "short-term per second:"
echo "$out" | grep -oE "t: *[0-9.]+ .*S: *[-0-9.]+" | awk '{for(i=1;i<=NF;i++){if($i=="t:")t=$(i+1); if($i=="S:")s=$(i+1)}; if(int(t*10)%10==0) printf "%d:%s ", t, s} END{print ""}'
