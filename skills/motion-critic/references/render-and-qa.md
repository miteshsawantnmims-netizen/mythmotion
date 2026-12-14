# Render and QA

## Render settings

| Use | Settings |
|---|---|
| Draft (rhythm) | half resolution, final fps, H.264 CRF 23, fast preset, no motion blur |
| Master web/social | full resolution, H.264 High, CRF 14–18, yuv420p, BT.709 tags, AAC 256 kbps, `+faststart` |
| Master archive / hand-off | ProRes 422 HQ (no alpha) or ProRes 4444 (alpha) |
| Transparent overlay for web | WebM VP9 with alpha, or a PNG sequence |
| Social 9:16 | 1080×1920, 30 fps (60 for fast type), ≤ platform length |

Colour: render sRGB graphics as BT.709 video; tag the stream (`-colorspace bt709 -color_primaries bt709 -color_trc bt709`); convert full-range PNG to TV range (`scale=in_range=pc:out_range=tv`). Gradients band in 8-bit: add 1–2% grain or dither.

## Reading the scripts

- **contact-sheet.sh** — look for empty frames, repeated compositions, layout drift, one-frame oddities. Make dense sheets around every transition.
- **frozen-time.sh** — every hold over 0.6 s that isn't the final card needs a reason or life (micro-drift). Total frozen time should be ≲ 1 s per 30 s for energetic pieces; calm pieces may hold more if holds are alive. The measure is a whole-frame average, so a small element moving over a still frame (a dot, a cursor) can still register as "frozen": inspect the flagged span before acting.
- **video_checks.py pops** — each spike is a hard cut or a bug. Map spikes to the cut list (fast full-frame wipes and floods also spike); anything not in it is a pop.
- **video_checks.py loop** — ratio < 2 and matching step sizes means the loop seam is invisible.
- **video_checks.py flash** — any FAIL is a hard gate. Reduce contrast, area or frequency of the flashing element.
- **loudness.sh** — check integrated, true peak and LRA against `edit-craft/references/sound-design.md` (Pro).
- **captions_check.py** — fix every flagged cue: split long cues, extend short ones, close tiny gaps.

## Watching passes

1. Full speed with sound (feel).
2. Muted (does it still communicate? are captions enough?).
3. Phone size (is the type readable? is the hero clear?).
4. Slow motion around transitions (collisions, pops, handoff accuracy).
5. Fresh eyes later (or a fresh critic).
