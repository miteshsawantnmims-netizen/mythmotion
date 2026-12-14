---
name: motion-accessibility
description: Makes motion and video safe and readable for everyone - reduced-motion alternatives, vestibular triggers, flash and seizure limits (WCAG 2.3.1), caption timing and styling, contrast, pause controls and audio description cues. Use whenever motion plays on the web or in a product, when a video has speech or on-screen text, or when checking a piece against accessibility standards.
---

# Motion accessibility

Accessibility is a design constraint, not a filter at the end. A well-directed piece usually needs few changes, because restraint, readable holds and clear hierarchy are also accessibility wins.

## Hard rules

1. **No dangerous flashing.** Never more than three flashes in any one-second period (WCAG 2.3.1), for both general flashes (large luminance swings) and red flashes (transitions involving saturated red). Avoid flashing areas larger than about a quarter of the screen at any rate. Check with `motion-critic/scripts/video_checks.py flash`. For broadcast, use a certified PSE tool (e.g. Harding FPA).
2. **No high-contrast strobing patterns:** fine stripes, checkerboards or grids flickering or scrolling fast can trigger seizures even without a flash count. Keep them static or slow and low contrast.
3. **Captions for all speech** that matter to understanding, synchronised to the audio, and including meaningful non-speech sound ([door slams], [music swells]).
4. **Reduced motion is honoured** on web and product surfaces: `prefers-reduced-motion: reduce` gets a calm version.
5. **Motion that lasts more than 5 seconds and starts automatically can be paused** on the web (WCAG 2.2.2), unless it is essential.
6. **Settled text meets contrast:** 4.5:1 normal, 3:1 large; over footage use a plate or scrim.

## Reduced motion: design the calm version

Reduce, don't remove meaning. Keep what communicates; drop what moves the body's sense of space.

| Original | Reduced-motion version |
|---|---|
| Large translate / slide | short fade or crossfade (150–250 ms), or ≤ 8 px move |
| Zoom, push-in, parallax | static framing; cut instead of zoom; parallax off |
| Spin, flip, 3D rotation | crossfade between states |
| Scroll-jacking, scroll-linked motion | normal scroll; reveal states without motion |
| Auto-playing loops, ambient drift | paused on a meaningful frame, with a play control |
| Beat punches, camera shake | off |
| Shape morph | crossfade, or keep if small and slow |
| Colour and opacity changes | keep (they rarely cause discomfort) |

Video deliverables for the web: offer a "calm cut" (or a poster frame + captions) where the piece autoplays in a product, and do not autoplay with motion when the user prefers reduced motion.

## Vestibular triggers to minimise everywhere

- Large-scale zooms, especially fast or repeated.
- Background moving at a different speed than foreground across large areas (parallax).
- Spinning and rotation of large areas; dutch-angle drift.
- Handheld shake at high amplitude.
- Full-screen movement that the user didn't initiate.

## Captions

| Rule | Value |
|---|---|
| Reading speed | ≤ 17 characters/second (up to ~20 for fast social with short words) |
| Line length | ≤ 42 characters (≤ 32–37 for 9:16 or large type) |
| Lines | ≤ 2 |
| Duration | 1–7 s per cue; extend short cues, split long ones |
| Gaps | ≥ 2 frames between cues, or none (no flicker) |
| Line breaks | at clause boundaries; keep names and articles with their nouns |
| Placement | bottom-centre in title-safe; on 9:16 above the bottom ~20–22% and below the top ~12%; move to top when the lower area carries faces or text |
| Style | brand typeface if legible; sentence case; off-white (~#F2F2F2) on a 60–80% plate or with a strong outline; never pure white on busy footage without support |
| Speakers | identify on change (name or dash), never by colour alone |
| Emphasis | by meaning (one key word per line at most), not random |

Check with `motion-critic/scripts/captions_check.py`. Word timings come from transcription (Whisper with word timestamps, Remotion captions, Premiere's Speech to Text) and must be corrected by hand for names and terms.

## Audio description and redundancy

- If key information appears only visually (on-screen text, a chart, a gesture), make sure narration covers it, or provide an audio-described version for long-form pieces.
- If key information is only in audio, captions must carry it.

## Code snippets

```css
@media (prefers-reduced-motion: reduce) { .hero { animation: none; opacity: 1; transform: none; } }
```
```js
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
// Remotion player / web embeds: if (reduce) show poster + play button instead of autoplay
```
```js
gsap.matchMedia().add("(prefers-reduced-motion: reduce)", () => { /* calm timeline */ });
```

## Checklist

- [ ] Flash check passes (general and red).
- [ ] No high-contrast flicker patterns.
- [ ] Captions present and pass the checker; placed clear of faces and platform UI.
- [ ] Settled text ≥ 4.5:1 (or 3:1 large).
- [ ] Reduced-motion version designed (web/product).
- [ ] Autoplaying motion > 5 s can be paused (web).
- [ ] Information is not carried by colour alone or by one sense alone.
