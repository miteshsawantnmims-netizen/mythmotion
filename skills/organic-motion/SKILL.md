---
name: organic-motion
description: Makes motion feel alive and physical instead of mechanical - springs and physics, anticipation, follow-through and overlap, secondary motion, arcs, imperfection, texture, motion blur and camera language. Use when animation feels stiff, robotic, floaty, linear or "too perfect", when choosing easing or spring values, or when adding camera movement, grain, boil or handmade feel in any engine.
---

# Organic motion

Real things have mass, react late, never stop all at once, and are never perfectly regular. Code defaults are the opposite: instant starts, identical curves, perfect synchrony, flat surfaces. This skill closes that gap.

## The core idea: spacing, not just timing

**Timing** is how long a move takes. **Spacing** is how the position is distributed across those frames. Two moves of 12 frames can feel completely different: evenly spaced (mechanical), bunched at the end (decelerating, landing), bunched at the start (gathering, leaving). Editors in After Effects shape spacing in the Graph Editor; in code you shape it with the curve or spring. Always design the spacing, never accept the default.

Learn to read curves the way animators do (`references/curves-and-springs.md`): steep = fast, flat = slow, a long flat tail = a soft landing.

## The organic toolkit

Use these in roughly this priority. Each has engine-agnostic values in the references.

1. **Springs for anything that lands or responds.** A spring has no fixed duration; it settles when physics says so, which is why it feels real. Keep a set of at most three named springs per project (see `art-direction` MOTION.md).
2. **Anticipation.** A small move opposite to the main one before it starts: 3 to 6 frames, 5 to 15% of the main move's distance. Use on deliberate actions (a logo about to fold, a card about to fly), not on UI feedback.
3. **Follow-through and overlapping action.** Parts of an object stop at different times. The main body lands; attached parts (shadow, text, a tail, a label) arrive 1 to 4 frames later and settle on their own spring.
4. **Offset, never twin.** Twinning is several elements moving identically on the same frames. Offset starts and stops by 2 to 4 frames, vary amplitudes slightly, and avoid starting two unrelated moves on the same frame.
5. **Arcs.** Natural movement travels on curves, not straight lines. Add a slight perpendicular offset that peaks mid-move (a bezier path or a sine bump of 2–6% of the distance).
6. **Secondary motion.** Something small reacts to the main action: dust settles, a line wobbles, the background shifts 1 px from an impact. Keep it below the hero in intensity.
7. **Squash and stretch, sparingly.** Preserve volume (scaleX × scaleY ≈ 1). 3–8% for most brands, up to 20% for playful work. Never on type that must stay legible.
8. **Weight through timing asymmetry.** Heavy things are slow to start and slow to stop; light things are quick and overshoot. Exits are faster than entrances (about 0.7×).
9. **Imperfection, seeded.** Small, deterministic irregularities: ±1–3% duration variation in staggers, ±0.5° resting rotation, 0.3–1 px drift. Always from a seeded noise function so renders are repeatable.
10. **Motion blur.** At 24–30 fps, fast moves without blur strobe. Use a 180° shutter equivalent (blur across half a frame's travel). In code renders, average 4–8 sub-frame samples; in AE enable motion blur with shutter angle 180.
11. **Texture.** Grain, paper, halation, slight vignette, line boil. Texture is what makes vector output stop looking like vector output. Keep it subtle: if you notice it at first glance, it is too strong (unless the style is the texture).
12. **Camera with weight.** A camera is a body: it accelerates, drifts, settles. See `references/camera-language.md`.

## Never stop dead (except on purpose)

A frame where literally nothing changes reads as "frozen" in video. On holds, keep something alive: a 0.3–0.5% scale drift, slow grain, a gently moving light. Exception: a deliberate freeze as a dramatic beat, or a UI at rest.

## Settling rule for landings

A landing has three parts: **arrival** (fast, decelerating), **settle** (tiny overshoot and return, or a spring tail), **rest** (stillness or micro-drift). Skipping the settle looks mechanical; making it too big looks cartoonish. Match it to the tone cell.

## Determinism

All organic effects must be computed from time and a seed: `noise(seed, t)`, closed-form springs, precomputed staggers. No `Math.random()` at render time, no physics simulations that depend on frame history (unless baked). See `references/curves-and-springs.md` for a closed-form spring you can evaluate at any t.

## Reference files

- `references/curves-and-springs.md` — curve vocabulary, cubic-bezier set, spring presets and a closed-form spring, value-graph vs speed-graph thinking.
- `references/principles-applied.md` — the classic animation principles rewritten for motion design, each with a concrete rule and values.
- `references/imperfection-and-texture.md` — seeded noise, boil, on-twos, grain, halation, motion blur recipes in CSS/JS/AE.
- `references/camera-language.md` — what the camera is, moves and their meaning, parallax, log-space zoom, handheld drift.
