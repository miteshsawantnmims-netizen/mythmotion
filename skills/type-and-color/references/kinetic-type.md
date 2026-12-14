# Kinetic type recipes

## Mask rise

CSS:
```css
.line { overflow: hidden; }
.line > span { display: inline-block; transform: translateY(105%); }
.in .line > span { transform: translateY(0); transition: transform 700ms cubic-bezier(.16,1,.3,1); transition-delay: var(--d); }
```
GSAP (SplitText is free since GSAP 3.13):
```js
const split = SplitText.create(".headline", { type: "lines,words", mask: "lines" });
gsap.from(split.words, { yPercent: 105, duration: 0.7, ease: "expo.out", stagger: { each: 0.06 } });
```
Remotion:
```tsx
const p = spring({ frame: frame - delay, fps, config: { stiffness: 140, damping: 20 } });
<span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 105}%)` }}>{word}</span>
// parent: overflow: hidden
```
After Effects: Text animator > Position Y = line height, Range Selector by Words, Ease High 80–100%, Ease Low 0; a track matte or Mask on the layer to hide below the baseline. Or use a parented shape as an alpha matte.

## Tracking in

- Letter-spacing from 0.5em → final (−0.01em) and opacity 0 → 1 over 900–1400 ms, `out-soft`.
- AE: Text animator > Tracking Amount 80 → 0; Opacity via range selector.
- Keep the text centred while tracking (centre-aligned paragraph) or it drifts.

## Variable font axes

```css
@keyframes weight { from { font-variation-settings: "wght" 300; } to { font-variation-settings: "wght" 700; } }
```
Use for emphasis on one word, not for whole paragraphs. Pick fonts with real variable axes (Inter, Roboto Flex, Archivo, Fraunces, Recursive...).

## Stagger patterns

| Pattern | Base interval | Use |
|---|---|---|
| Phrase cadence | 60–90 ms, with longer gaps at commas | headlines that are "spoken" |
| Even (characters) | 20–35 ms | short display words only |
| From centre out | 30–50 ms | symmetric lock-ups |
| Random-seeded | 0–120 ms seeded | playful, handmade |
| On beats | one word per beat or eighth | lyric and music-led type |

## Lyric video timing

- Get word timings with the `lyric-sync` (Pro) skill (vocal separation, word-level recognition, alignment of the known lyrics, onset snapping), or from the artist's LRC file.
- Each line appears 2–6 frames *before* it is sung (eye needs to land) and stays until the next line or for its sung length + 0.3 s.
- Emphasise the sung word (weight, colour or scale) at its exact timestamp; the rest of the line stays readable.
- Big moments (chorus, title line) get the one typographic "event" of the section.
- Nothing persistent rides on top of the lyric: no corner title, timecode, BPM, meter or section counter. See `typesetting-for-motion.md`.

## The After Effects text-animator look (short version)

What separates type that looks edited in After Effects from type that looks generated:

1. **Range selector, not a stagger.** Each unit's progress comes from a selector sweeping across the line with a soft edge (smoothness 30–60%) and an eased amount, so several letters are mid-move at once.
2. **Something besides opacity animates:** per-unit blur (10–14 px → 0), tracking closing (−30 → 0) and a small y travel, all driven by the same selector.
3. **Shutter motion blur** on every fast move (180°, 8–16 sub-frames); holds stay sharp.
4. **Track-matte reveals** (text rising from behind its own line mask) instead of fade-ups.

```js
// p for unit i of n, selector sweeping over [start, start+dur]
function sel(i, n, t, start, dur, s = 0.4) {
  const off = Math.min(1, Math.max(0, (t - start) / dur)) * (1 + s), u = (i + 0.5) / n;
  const p = Math.min(1, Math.max(0, (off - u) / s));
  return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
}
```

mythmotion Pro's `after-effects-craft` has the full set in code: Echo, Glow, Turbulent Displace, 3D layers with depth of field, stroke-on and Premiere-style edits.
- Keep the type style consistent; vary composition and scale between sections instead.

## Counters

- `font-variant-numeric: tabular-nums;`
- Ease-out counting (fast then slow), settle a beat before the accompanying chart finishes.
- Format with real separators and units; never show intermediate absurd values (e.g. 37.2817%).

## Common mistakes

- Text moving while it must be read.
- Character stagger on long sentences (unreadable).
- Every word with the same animation and delay.
- Text crossing other text during transitions; fade out first, then in.
