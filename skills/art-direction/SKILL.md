---
name: art-direction
description: Concept-first art direction for motion - turns a brief into feeling words, a visual metaphor, a moodboard described by mechanism, and a per-project MOTION.md motion language with restraint rules. Use when starting any animated piece, when motion feels inconsistent, busy or generic, or when asked for a motion language, style guide, tone, or "what should this feel like".
---

# Art direction

Direction is a set of decisions made before animating, written down so that every shot obeys them. This skill produces three artifacts: `CONCEPT.md`, `MOODBOARD.md` and `MOTION.md`.

## 1. Feeling first (CONCEPT.md)

Start from emotion, not technique.

1. **Three feeling words** for the opening and three for the ending. The change between them is the arc of the piece. *Example: curious, quiet, close → confident, warm, open.*
2. **A metaphor.** One physical idea the motion can borrow behaviour from: paper folding, ink in water, a breath, a tide, a hand placing objects on a table, a machine clicking into place, a seed opening. The metaphor decides easing, timing and texture more reliably than adjectives.
3. **An intent sentence:** "This piece makes <viewer> feel <feeling> about <subject> by <metaphor in motion>."

Test: if two different directors read your CONCEPT.md, would they make recognisably similar choices? If not, it is too vague.

`references/concept-and-moodboard.md` has a metaphor bank mapped to motion behaviour and a list of feeling words with their motion translation.

## 2. Moodboard by mechanism (MOODBOARD.md)

Collect 4 to 8 references (films, title sequences, ads, animation, photography, nature, the brand's own world). For each one, write what it **does**, not what it looks like:

> *Ref 3, a paper-cut stop-motion ad:* objects arrive on twos (12 fps), slightly off-register; shadows are real and soft; nothing eases perfectly. **Borrow:** stepped timing on secondary elements, the off-register feel. **Don't borrow:** the colour palette, the characters.

**Anchor reference (required).** One of the references must be real, named, top-tier work: a title sequence, a music or lyric video, a studio piece. Use `type-and-color/references/reference-library.md` when the user gives none. Write which decision you take from it (type, layout, timing or texture). A piece with no named lineage reads as generic, because it is the average of everything.

Borrow mechanisms, never layouts, characters, logos or footage. If the user gives reference videos, pull frames (`motion-critic/scripts/contact-sheet.sh`) and cite timestamps.

If image tools are available (Unsplash, Adobe Firefly Boards, Figma), you may build a visual board, but the written mechanism notes are the deliverable.

## 3. The motion language (MOTION.md)

The law of the piece. Fill the template in `references/motion-language-template.md`. It fixes:

- **Tone cell** — calm/kinetic × soft/sharp (table below).
- **Signature curve** and at most one contrasting curve.
- **Base time unit** and the multiples allowed.
- **Spring set** — at most three named springs (e.g. `settle`, `snap`, `float`).
- **Stagger rhythm** — base interval and the rule for varying it.
- **Intensity budget** — maximum travel, scale range, overshoot, rotation.
- **Transition family** — the only ways shots may connect.
- **Texture** — grain, line quality, frame rate feel (on ones / on twos), motion blur.
- **Camera** — what the camera is (a person, a dolly, a drone, nothing) and its limits.
- **Type and colour in motion** — see `type-and-color`.
- **Restraint rules** — what never moves, what moves only once, where stillness lives.
- **Never list** — five concrete prohibitions.

### Tone matrix

| | Soft (organic, eased) | Sharp (precise, snappy) |
|---|---|---|
| **Calm** | luxury, wellness, editorial, documentary. Long eases, generous holds, little or no overshoot, drift | premium tech, finance, architecture. Clean decelerations, exact alignment, crisp holds |
| **Kinetic** | lifestyle, kids, food, music. Springs with overshoot, squash, loose stagger, hand-made texture | sport, gaming, launches, hype. Fast accelerations, hard cuts on beats, smears, whips |

Pick one cell. A piece can visit a neighbouring cell for its single peak moment, then must return.

## Restraint rules (write at least five)

Restraint is what separates direction from decoration. Typical rules:

1. One hero per frame. If two things compete, one becomes still.
2. Never animate two unrelated things starting on the same frame; offset by at least 2 frames or make one wait.
3. Text being read does not move (except a sub-1% drift).
4. The logo moves once, at the end, and then holds.
5. Only one "wow" moment; everything before it is quieter on purpose.
6. No effect is used twice unless it is part of the language (a recurring motif is fine; a repeated trick is not).
7. Background motion is subliminal: slow, low contrast, never cut.
8. If a move carries no meaning (no spatial logic, no feedback, no story), delete it.

## Brand to motion translation

`references/brand-to-motion.md` maps brand attributes (trustworthy, rebellious, handmade, technical...) to concrete curves, timings, textures and transitions, with worked MOTION.md examples for five different brands.

## Checks before handing over

- Can a stranger animate a new shot from MOTION.md alone and have it fit? If not, add rules.
- Does every rule have a number or a clear yes/no test?
- Is there a never list and a stillness rule?
- Does the concept explain *why* each rule exists?

## Reference files

- `references/concept-and-moodboard.md` — metaphor bank, feeling-word translations, moodboard template.
- `references/motion-language-template.md` — MOTION.md template with a filled example.
- `references/brand-to-motion.md` — attribute tables and five worked motion languages.
- `references/brand-intake.md` — turning a brand kit (guidelines, logo, colours, fonts, existing motion) into MOTION.md and a brand motion sheet.
