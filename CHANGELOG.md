# Changelog

## 1.6.0 (2026-12-28)

- Blender: 27 open-source skills vendored with credits, from six repositories. They cover scenes, animation, lighting, rendering, geometry nodes, simulation, claymation, procedural nodes, 3D explainers, title sequences and 16 motion effects.
- `./install.sh --blender` installs only this set on top of the main skills.
- `motion-director` now sends 3D and Blender jobs to them.

## 1.5.0 (2026-12-14)

- Style gallery grows to 27: shape burst, circle-wipe chain, squash-and-stretch drop, bar sweep and grid wave, all with strong expo and back easing.
- Pro adds lyric lock (words placed on sung onsets, fails on drift), audio QC and a hyperactive-motion playbook.

## 1.4.0 (2026-12-14)

- Style library gallery: 22 styles studied from real title sequences, music videos and editors' moves, previewed at `docs/styles/`.
- `type-and-color/references/style-samples.md`: three full recipes (line rise, poster slam, whip pan) with breakdowns, AE steps and code.

## 1.3.0 (2026-12-14)

- Sync is now a hard gate. `motion-critic/scripts/sync_report.py` measures every word, cut and hit against real vocal onsets and beats in frames, and `--snap` moves them onto the onsets.
- Alignment is now a hard gate. `motion-critic/scripts/align_check.py` measures the real ink of every settled text block on the rendered frames, against the grid, the safe area and other blocks.
- A layout grid and optical-alignment section in `typesetting-for-motion.md`.
- `type-and-color/references/fonts-pros-use.md`: faces studios actually set, with foundry and licence route, free pro-grade sources, Devanagari picks, and the defaults that read as AI.

## 1.2.0 (2026-12-14)

- New `type-and-color/references/reference-library.md`: real title sequences (Saul Bass, Pablo Ferro, Se7en, Fincher), music and lyric videos, hip-hop lettering and desi hip-hop, with the free fonts behind each look, Devanagari pairings and a genre-to-type map.
- Art direction now requires one named, real anchor reference.
- The critic adds the "how did they make this?" test and ten human-made finish checks.

## 1.1.0 (2026-12-14)

- Typography: new `type-and-color/references/typesetting-for-motion.md` (furniture audit, hierarchy, hand typesetting, Devanagari, translations, ad-libs, texture) and rules 11-14.
- The After Effects text-animator look in `kinetic-type.md`.
- The critic caps the composition score while HUD corner furniture or fake data labels remain.
- The director's quick slop check grows to 10 points.

## 1.0.0 (2026-12-14)

First public release as **mythmotion** (free edition).

- 6 skills: motion-director (free edition with a quick slop check), art-direction,
  organic-motion, type-and-color, motion-critic, motion-accessibility.
- Measurement scripts: render any seek(t) page to MP4 with motion blur, contact sheets,
  frozen-time, flash and pop checks, loudness, captions, beat grid.
- Before/after gallery for five presets, and the generic-vs-directed demo.
- Single-file HTML seek starter.
- One-line installs for Claude Code, Cursor and Codex; Claude Code plugin manifest; docs site.
- Vendored companion skills (GSAP, HyperFrames and others) under their own licences.
- mythmotion Pro (paid) holds the full studio: see the README.

## 0.2.0

After Effects craft, product video and lyric sync skills; HyperFrames skills vendored.

## 0.1.0

First local build: 11 skills, QA scripts and the generic-vs-directed demo.
