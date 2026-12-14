#!/usr/bin/env bash
# Reports near-frozen stretches (frame-to-frame luma difference below a threshold), sampled at 10 fps.
# Adapted from echris6/motion-video-kit (MIT, Copyright (c) 2026 echris6). See CREDITS.md.
# Usage: frozen-time.sh film.mp4 [threshold=0.35] [max_hold_s=0.6]
set -euo pipefail
f="$1"; th="${2:-0.35}"; mh="${3:-0.6}"
ffmpeg -hide_banner -i "$f" -vf "fps=10,scale=320:-1,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -an -f null - 2>&1 \
 | grep -o "YAVG=[0-9.]*" | awk -F= -v th="$th" -v mh="$mh" '
   { t=NR/10; frozen=($2<th);
     if(frozen){ n++; if(!run){start=t; run=1} }
     else if(run){ len=t-start; if(len>mh) printf "hold %.1fs-%.1fs (%.1fs)\n", start, t, len; run=0 } }
   END{ if(run){len=NR/10-start; if(len>mh) printf "hold %.1fs-end (%.1fs) [final hold]\n", start, len}
        printf "near-frozen total: %.1fs of %.1fs\n", n/10, NR/10 }'
