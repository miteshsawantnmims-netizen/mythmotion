# MOTION.md template

Copy into the project root and fill every line. Each rule must have a number or a yes/no test.

```markdown
# Motion language: <project>

## Intent
<one sentence from CONCEPT.md>
Metaphor: <metaphor>. Tone cell: <calm|kinetic> × <soft|sharp>.

## Time
- Frame rate: <24|25|30|60>. Feel: <on ones | secondary elements on twos>.
- Base unit: <e.g. 0.4 s / 12 f>. Allowed: 0.5×, 1×, 2×, 3×.
- Minimum hold after a landing: <e.g. 0.3 s>. Reading holds: see type rules.

## Curves
- Signature (entrances, landings): <cubic-bezier(...)> or spring <name>.
- Contrast (exits, accelerations): <cubic-bezier(...)>.
- Linear allowed only for: <constant drift, rotation of loaders, nothing else>.

## Springs (max 3)
| name | stiffness | damping | mass | use |
|---|---|---|---|---|
| settle | 170 | 26 | 1 | landings, cards |
| snap | 400 | 30 | 1 | UI feedback |
| float | 60 | 14 | 1 | ambient elements |

## Stagger
- Base: <e.g. 50 ms>. Vary ±<30>% following meaning (phrases, importance), never random.
- Direction: <reading order | from the source of action | outward from centre>.

## Intensity budget
- Travel ≤ <x> px (or % of frame). Scale range <0.94–1.0>. Overshoot ≤ <2>%. Rotation ≤ <3>°.

## Transitions (only these)
- <hard cut>, <match cut on carried shape>, <mask wipe in direction of travel>.
- Banned: <spins, page curls, glitch, random zooms>.

## Camera
- The camera is <a person on a dolly | static | a drifting observer>.
- Moves: <push-in ≤ 6% over ≥ 2 s, zoom interpolated in log space, no zoom in-out back to back>.
- Micro-motion: <0.3 px seeded noise at 0.5 Hz | none>.

## Texture
- Grain <amount>, motion blur <180° shutter | none>, line quality <clean | boil 2 px on twos>.

## Type in motion
- Families: <display>, <text>. Reveal method: <mask rise | tracking-in | weight change>.
- Reading hold: max(1.5 s, 0.3 s per word + 0.5 s). Text being read does not move.

## Colour in motion
- Palette roles: <bg>, <ink>, <accent (≤ 10% of frame)>.
- Colour changes interpolate in OKLCH. Accent appears only on <...>.

## Restraint
1. One hero per frame.
2. <...>
3. <...>

## Never
1. <...>
2. <...>
3. <...>
4. <...>
5. <...>

## Accessibility
- Reduced-motion version: <what changes>. No flashes > 3/s. Captions per motion-accessibility.
```

## Filled example: "Field Notes" (a slow, handmade documentary series opener)

- Intent: viewers feel they are opening a naturalist's notebook. Metaphor: paper and pencil. Tone: calm × soft.
- Time: 24 fps; illustrations on twos; base unit 0.5 s; minimum hold 0.5 s.
- Curves: signature `cubic-bezier(0.22, 1, 0.36, 1)`; contrast `cubic-bezier(0.55, 0, 0.75, 0.2)` for exits. Linear only for pencil-line drawing speed.
- Springs: `settle` (120/20/1) for pages landing. No others.
- Stagger: 80 ms base, words grouped by phrase.
- Intensity: travel ≤ 40 px, no scale on type, overshoot 0%, rotation ≤ 1.5° (paper settles slightly crooked, then straightens).
- Transitions: page turn (real 3D, slow), ink bleed match from one illustration's colour into the next shot.
- Camera: a person leaning over a desk: push-ins ≤ 4%, 0.4 px seeded drift.
- Texture: paper grain 7%, line boil 1.5 px at 12 fps, no motion blur on illustrations.
- Never: glow, lens flare, bounce, perfect geometric shapes, pure black.
