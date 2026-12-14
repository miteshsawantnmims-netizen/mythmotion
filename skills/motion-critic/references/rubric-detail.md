# Rubric detail

## 1. Concept and feeling
- Can you state the idea in one sentence after one viewing?
- Do the opening and closing frames feel like the CONCEPT.md words?
- Fix: return to `art-direction`; find a metaphor; remove scenes that don't serve it.

## 2. Motion language consistency
- Sample 10 moves: are they using the signature or contrast curve? Durations multiples of the base unit?
- Are transitions only from the allowed family?
- Fix: replace stray curves with tokens; delete off-language transitions.

## 3. Organic quality
- Scrub landings frame by frame: is there a settle? Do attached parts lag?
- Any group moving identically (twinning)?
- Long straight moves without an arc? Fast moves without blur?
- Fix: `organic-motion` and `human-touch` (Pro) detailing pass.

## 4. Hierarchy and restraint
- Pause on 10 random frames: is there exactly one obvious focal point?
- Count the "wow" moments. More than one? Reduce the others.
- Fix: demote support motion (smaller, faster, later), hold backgrounds still.

## 5. Composition and design
- Lead subject fills 60–85% of the usable frame in feature shots, or negative space is clearly intentional.
- Alignments: shared left edges, equal spacing in lists, consistent margins, title-safe respected.
- Type: hierarchy, tracking on display sizes, no widows on key lines, real fonts.
- Furniture audit: list every element that is not the words, the title card or the concept. Anything decorative, invented or unreadable on a phone (timecodes, counters, coordinates, meters, grids, tiny tracked monospace labels) caps Composition and design at 2 until it is removed.
- Type motion: per-letter fade-ups with no blur, no tracking change and no motion blur look generated. Score Polish no higher than 3.
- Fix: re-layout on a grid; enlarge the hero; remove decorative clutter.

## 6. Timing and rhythm
- Plot shot lengths: is there an arc?
- Are text holds ≥ reading time (`max(1.5 s, 0.3 s × words + 0.5 s)`)?
- Do hits land on beats (verify with a beat-flash draft)?
- Fix: `edit-craft` (Pro) pacing curves; retime to the grid.

## 7. Continuity
- At each boundary, name the carrier. Check the cut frames for exact position match.
- Does motion energy carry across, or restart from rest?
- Fix: `scene-continuity` (Pro) techniques.

## 8. Sound
- Measured loudness on target; true peak ≤ −1 dBTP.
- Each sound tied to a visible event; no machine-gun repeats; room tone present.
- Music ends on the end card, not mid-phrase.
- Fix: `edit-craft/references/sound-design.md` (Pro).

## 9. Craft and technical
- Pops (script), frozen time (script), text collisions (check every frame of every crossfade), clipping at frame edges, banding in gradients (add grain/dither), correct colour space (BT.709 for HD).
- First frame is a finished composition.
- Fix: per finding.

## 10. Accessibility
- Flash check passes; captions pass; contrast ≥ 4.5:1 on settled text; reduced-motion version exists where it plays interactively.
- Fix: `motion-accessibility`.

## Human-made finish (checks on categories 3, 5 and 6)

These are the small tells that make a viewer think "a machine made this" even when the design is good. Each one found caps the category shown at 3.

| Check | What gives it away | Category |
|---|---|---|
| Same animator everywhere | Every word enters with the same move, stagger and duration | 3 |
| Same hit every time | The same scale punch on every kick; no scene is ever still | 3 |
| Cuts all on the grid | Every cut lands exactly on a beat; real editors cut a frame or two early into a hit, or late on a held phrase | 6 |
| Effect on every cut | RGB split, glow, flash or Echo used more than two moments | 4 |
| Frozen type | Words land and stop dead; real type on a camera or film breathes (2–3 px drift, about 0.1° rotation) | 3 |
| Looping texture | The grain or dust visibly repeats (same pattern every N frames) | 5 |
| No optical margin | Big left-aligned words start visibly right of the margin because of side bearings; obvious pairs unkerned | 5 |
| Every scene builds from empty | Each section starts blank and assembles; nothing arrives already in place | 6 |
| Templated end card | Title, hairline, "made with", spaced caps | 5 |
| Fit-to-width stacks | Words scaled until each line fills the width, so every line is a block | 5 |

With Pro, the fixes and code for each are in `human-touch/references/slop-tells.md` (D15–D24) and `after-effects-craft/references/finishing-pass.md`.
