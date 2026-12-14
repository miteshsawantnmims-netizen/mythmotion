---
name: motion-critic
description: Judges motion graphics, animation and video edits with a scored rubric and runs the render-critique loop - draft render, contact sheets, measured checks (frozen time, pops, loop seams, flashes, loudness, caption speed), a fresh-eyes critic that defaults to reject, fixes by impact, and a ledger. Use before calling any motion piece done, when asked to review, score or critique an animation or edit, or to set up rendering and QA.
---

# Motion critic

The builder never grades their own work. "It renders without errors" is not a review, and neither is reading your own code. This skill defines what "good" means (the rubric), how to measure it (the scripts), and how to iterate (the loop).

## The loop

```
build → draft render → measure → look → fresh critic → fix the biggest gap → re-render → verify critic → ... → ship
```

1. **Draft render** at half resolution and full speed, for rhythm. Use the engine's renderer, or `scripts/render_seek.py` for HTML `seek(t)` pages.
2. **Measure** (all scripts in `scripts/`, run with `python3 -I` or `bash`):
   - `contact-sheet.sh film.mp4 sheet.jpg 0.5` — the whole piece on one image. Also dense sheets around each transition (`... 0.033 6 5 <start> 1`).
   - `frozen-time.sh film.mp4` — holds longer than 0.6 s that are not the final card.
   - `video_checks.py pops film.mp4` — one-frame jumps that are not intentional cuts.
   - `video_checks.py loop film.mp4` — for loops: seam in position and velocity.
   - `video_checks.py flash film.mp4` — no more than 3 flashes in any second (general and red).
   - `loudness.sh film.mp4` — integrated LUFS, true peak, loudness range.
   - `captions_check.py captions.srt` — reading speed, line length, duration, gaps.
   - `sync_report.py --video film.mp4 --events lyrics.json --fps 24` — every word, cut and hit against the real vocal onsets and beats, in frames; `--snap fixed.json` moves them onto the onsets. Hard gate.
   - `align_check.py page.html --w 1080 --h 1920 --cols 6` — every settled text block's real ink against the grid, the safe area and each other. Hard gate.
3. **Look** at the frames yourself with the rubric below. Write down the three worst problems.
4. **Fresh critic.** If you can spawn a subagent (and the user allows it), give a new agent only the render (or frames), BRIEF.md, MOTION.md and the rubric, never your reasoning or your list of fixes. Prompts in `references/critic-prompts.md`. If you cannot spawn one, switch roles explicitly: re-read the brief, then judge the frames as if someone else made them, defaulting to reject.
5. **Fix by impact,** biggest gap first; a weak opening is not averaged away by a strong ending.
6. **Verify** with a new critic that marks each previous finding FIXED / PARTLY / STILL PRESENT and looks for regressions (fixes create new defects).
7. **Stop** when the rubric passes, or when remaining issues are cosmetic, or when the user says stop.
8. **Ledger.** Append each round to `CRITIQUE.md`: version, top findings, changes, measured before/after.

## The rubric (score 1–5 each)

| # | Category | 5 looks like | 1 looks like |
|---|---|---|---|
| 1 | **Concept and feeling** | One clear idea; the feeling words are recognisable without explanation | No idea; "an animation of the content" |
| 2 | **Motion language consistency** | Every move obeys MOTION.md; recurring curves, timings and transitions | Random mix of eases, durations and transition types |
| 3 | **Organic quality** | Weight, overlap, settle, arcs, texture; nothing twins | Linear or default eases, everything synchronised, flat |
| 4 | **Hierarchy and restraint** | One hero per frame; stillness used; one protected wow moment | Everything moves; competing focal points; effects stacked |
| 5 | **Composition and design** | Strong layouts, purposeful negative space, real assets, refined type | Centred-everything, empty frames, defaults, fake details |
| 6 | **Timing and rhythm** | Pacing arc; cuts and hits on the grid or on action; holds sized to reading | Flat or frantic; arbitrary timing; text vanishes before it can be read |
| 7 | **Continuity** | Carriers across every boundary; exact handoffs; velocity carried | Slideshow of unrelated shots; jumps at cuts |
| 8 | **Sound** (if any) | Designed, sparse, layered; mix measured to target; silence used | Stock whoosh on every cut; abrupt music; wrong loudness |
| 9 | **Craft and technical** | No pops, no collisions, no frozen time, correct colour and loudness | Glitches, text over text, clipped frames, banding |
| 10 | **Accessibility** | Passes flash, captions, contrast; reduced-motion version where relevant | Fails any hard check |

**Ship bar:** average ≥ 4.0, no category below 3, and **hard gates** all green: flash check passes, no unintended pops, no text collisions, **sync passes** (`scripts/sync_report.py`: median offset ≤ 1 frame, at least 85% of words, cuts and hits within ±1 frame of the real onset or beat, nothing beyond ±3 frames unless marked deliberate), **alignment passes** (`scripts/align_check.py`: no text outside safe areas, nothing floating off the grid, nothing almost aligned), captions pass when there is speech, every claim is true or labelled, the brand's real assets are untouched.

**The "how did they make this?" test.** Show three stills to yourself as a working motion designer would see them on Behance. If the first thought is "AI" or "template", the piece fails regardless of score: name the exact element that triggered it (a label, a uniform stagger, an even grain, a centred stack) and fix that first. The piece passes only if a designer would ask how a detail was done.

Also run the quick slop check in `motion-director` (or, with Pro, the full tells in `human-touch/references/slop-tells.md`); any tell scored 2 caps category 3 or 5 at 2.

## Critic posture

- Default to reject. Approval is earned.
- Judge pixels and measurements, not intentions or code.
- Be specific: timestamp, screen region, what is wrong, the concrete fix (with a value).
- Prefer removal: the best fix for many motion problems is deleting or reducing the motion.
- Rank by impact on the viewer, not by ease of fixing.

## Deliverables at ship

- Master file(s) per aspect ratio, poster frame, contact sheet.
- Reduced-motion or calm cut where the piece plays on the web or in a product.
- Captions (burned in and/or SRT/VTT) for any speech.
- Source files, CREDITS.md (music, fonts, footage, licences), CRITIQUE.md ledger.
- An honest limits note: what was measured vs only looked at.

## Reference files

- `references/rubric-detail.md` — what to check per category, with tests and typical fixes.
- `references/critic-prompts.md` — prompts for storyboard, component, full-piece and verification critics.
- `references/render-and-qa.md` — rendering settings per engine, codecs, colour, and how to read each script's output.
