---
name: type-and-color
description: Typography and colour in motion - kinetic type reveals, reading-time holds, type scale for video, tracking and variable-font animation, colour scripts across a piece, palette roles, OKLCH interpolation and contrast. Use when animating headlines, titles, captions, lyric or kinetic typography, or when choosing, transitioning or checking colour in an animated piece.
---

# Type and colour in motion

Type in motion has two jobs that fight each other: it must move with character, and it must be read. Colour in motion has a timeline: it changes meaning as the piece progresses. This skill covers both.

## Type: the rules

1. **Reading first.** Text holds still long enough to read: `hold = max(1.5 s, 0.3 s × words + 0.5 s)`. Animation time does not count toward reading time. Double it for hero cards and text over moving footage.
2. **Text being read does not move.** Sub-1% drift at most. Never loop-animate text the viewer is still reading.
3. **Reveal with intent.** Choose one reveal method per piece (MOTION.md) and use it consistently:
   - **Mask rise** — lines or words slide up from behind a mask (no fade). Confident, editorial.
   - **Tracking in** — letter-spacing tightens from +60–120 to final while opacity rises. Elegant, cinematic.
   - **Weight / width change** — variable font axis animates (e.g. wght 300 → 700, wdth 75 → 100). Modern, tactile.
   - **Type-on** — characters appear in sequence with a cursor or none. Technical, narrative.
   - **Scale-down slam** — word arrives from 110–130% to 100% on a beat. Energetic.
   - **Carried word** — a word from the previous shot becomes part of the next. Continuity.
4. **Split by meaning.** Stagger by phrase or word for speech-like rhythm; by character only for short display words. Vary the stagger to follow the spoken cadence.
5. **Sizes for screens.** On a frame of height H: hero ≈ H/9, title ≈ H/14, subtitle ≈ H/22, captions ≈ H/24–H/18 depending on platform. Use a modular scale (1.25, 1.333 or 1.5).
6. **Track display type tighter** (−10 to −30/1000 em) and body looser. Line height 1.05–1.2 for display, 1.35–1.5 for text.
7. **Tabular figures for counters** so digits don't jitter while counting.
8. **Two families maximum.** One display, one text. Use weight and size for hierarchy.
9. **Safe areas.** Keep text inside title-safe (≈ 90% of frame; 5% margins). On 9:16, keep clear of the platform UI (top ~12%, bottom ~20–22%, right ~12%).
10. **Contrast.** Settled text meets WCAG AA: 4.5:1 for normal text, 3:1 for large. Over footage use a scrim, plate or shadow, not a guessed colour.
11. **No corner furniture.** Nothing on screen except the words, the title card and elements the concept needs. No timecodes, BPM or bar counters, meters, coordinates, "01 / 03", grids or tiny tracked monospace labels. Run the furniture audit in `references/typesetting-for-motion.md` on every frame.
12. **Hierarchy by scale.** Hero, support, whisper, with at least 3:1 between hero and support. The hero word is set big enough to be composed against the frame edges.
13. **Set it by hand.** Break lines by sense and breath, shape the rag, kern display sizes, hang punctuation. Animate connected scripts (Devanagari, Arabic) by word or cluster, never by letter.
14. **Move like a text animator, not a for-loop.** A soft-edged range selector, a little blur and closing tracking on the way in, and shutter motion blur on anything that moves fast. That is what makes type look made in After Effects.
15. **No default fonts as the hero.** Poppins, Montserrat, Inter, Space Grotesk, Playfair and Bebas as the go-to read as AI. Pick from `references/fonts-pros-use.md` and write the licence route in MOTION.md.
16. **Everything sits on a grid.** Every text block's ink starts on a column line or shares an edge with another block; nothing is almost aligned. Large type is aligned optically. Check with `motion-critic/scripts/align_check.py`.

`references/kinetic-type.md` has recipes for each reveal in CSS, GSAP, Remotion and After Effects (text animators), plus lyric-video timing.

## Colour: the rules

1. **Roles, not swatches.** Define background, surface, ink, muted, accent. The accent covers ≤ 10% of the frame and means something (the hero, the action, the number).
2. **A colour script.** Plan how the palette changes across the piece, like a film's colour script: e.g. cool and desaturated at the problem, warming through the solution, the brand accent fully present only at the payoff. Write it as a row in STORYBOARD.md.
3. **Interpolate in OKLCH.** RGB interpolation goes muddy and dips in brightness between hues. OKLCH (or OKLab) keeps perceived lightness steady. CSS: `color-mix(in oklch, ...)`, gradients `linear-gradient(in oklch, ...)`. JS: culori or chroma.js with `oklch` mode.
4. **Change colour with motion, not instead of it.** A colour change reads best when carried by a shape (a wipe, a flood from an object, an ink bleed), not as a global fade.
5. **Avoid pure black and pure white** for large areas; use near-blacks and off-whites tinted toward the palette. Keep pure white for small highlights.
6. **Light has a direction.** Shadows and highlights across all elements agree.
7. **Check contrast and colour-blind safety.** Never encode meaning in colour alone.

`references/color-script.md` covers colour scripts, OKLCH recipes, palettes by tone cell, and gradient and flood techniques.

## Reference files

- `references/style-samples.md`: 3 of the 22 studied styles (Apple-style line rise, condensed poster slam, whip pan) with breakdowns, AE steps and code. All 22 are previewed at `docs/styles/`.
- `references/fonts-pros-use.md` — the faces studios actually set (with foundries and licence routes), free pro-grade sources (Fontshare, Velvetyne, Collletttivo), Devanagari picks, and the defaults that read as AI.
- `references/reference-library.md` — real title sequences, music and lyric videos, desi hip-hop: what they set, why, and the free faces that get the same voice. Pick one reference before setting type.
- `references/typesetting-for-motion.md` — the furniture audit, hierarchy, hand typesetting, Devanagari, translations, ad-libs, texture. Read it before any lyric, title or caption work.
- `references/kinetic-type.md` — reveal recipes per engine, stagger patterns, lyric and caption timing, variable fonts.
- `references/color-script.md` — colour scripting, OKLCH interpolation, palette roles, floods and wipes.
