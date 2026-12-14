# Imperfection and texture

Perfect is the tell. Real-world footage has noise, weave and irregularity; hand-made animation has registration error and line boil. Add these deliberately, deterministically, and below the threshold of first-glance notice (unless the texture is the style).

## Seeded noise (JavaScript)

```js
// Deterministic hash → [0,1)
const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
// Smooth 1D value noise in [-1,1]
function noise1(seed, t) {
  const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f);
  const a = hash(seed * 1000 + i), b = hash(seed * 1000 + i + 1);
  return (a + (b - a) * u) * 2 - 1;
}
// usage: drift x by up to 0.6 px at ~0.5 Hz
const dx = 0.6 * noise1(7, t * 0.5);
```

Use different seeds per element so they don't move together.

## Recipes

| Effect | What it does | Code / CSS | After Effects |
|---|---|---|---|
| **Micro drift** | keeps holds alive | translate ±0.3–1 px, scale ±0.3% via `noise1` at 0.2–0.6 Hz | `wiggle(0.5, 0.6)` on position; seed with `seedRandom(index, true)` |
| **Stagger jitter** | breaks perfect cascades | delay_i = base·i·(1 + 0.15·noise1(seed, i)) | offset layers by hand ±1 frame, or `Sequence Layers` then nudge |
| **On twos** | handmade, stop-motion feel | quantise time: `tq = Math.floor(t * 12) / 12` for selected layers | Posterize Time effect at 12 fps on an adjustment layer or `posterizeTime(12)` |
| **Line boil** | drawn lines that shimmer | SVG `feTurbulence` + `feDisplacementMap` (scale 2–4), change `seed` every 2 frames | Turbulent Displace (amount 5–15, size 2–10), `evolution` = `posterizeTime(8); time*600`; or Roughen Edges |
| **Off-register** | print / cut-paper feel | per step offset ±1 px with `hash(step)` | wiggle with posterizeTime |
| **Film grain** | removes the "flat vector" look | full-frame noise layer, 3–8% opacity, `overlay` or `soft-light`, regenerated per frame | Add Grain or Noise; or Fractal Noise (contrast high) on overlay at low opacity |
| **Fractal flicker** | aged, handmade surface | multiply layer of high-contrast noise with stepped evolution every 3–4 frames | Fractal Noise, contrast ~6000, Multiply, hold-keyframed evolution + `loopOut()` |
| **Halation / bloom** | filmic highlights | blurred copy of brights, warm tint, `screen` at 10–25% | Glow with low intensity and large radius, or blurred duplicate on Add |
| **Vignette** | focuses the eye | radial gradient to 10–20% darker at corners | Vignette effect, or masked solid with large feather |
| **Chromatic aberration** | lens realism | offset R and B channels by 0.5–1.5 px at edges only | Channel shift / RGB split, very low |
| **Gate weave** | old film | whole frame translate ±0.5 px on a slow noise | wiggle(2, 0.5) on a precomp |
| **Smear frames** | speed in cartoony work | for 1–2 frames, stretch along velocity 1.5–3× or draw ghost copies | stretch layer on the fast frames; or Echo effect sparingly |

## Motion blur

- 180° shutter: blur length = half the distance travelled in one frame.
- Code renders: render N sub-frames per output frame across half the frame interval and average them (`ffmpeg ... -vf tmix=frames=N` or average in a canvas). N = 4 for gentle moves, 6–8 for fast ones.
- Remotion: `@remotion/motion-blur` (`<CameraMotionBlur samples={6} shutterAngle={180}>`).
- After Effects: enable layer motion blur, comp shutter angle 180, phase -90.
- Never add blur to text that must be read on landing; blur only travels, not holds.

## Dosage

| Style | Grain | Drift | Boil | Blur |
|---|---|---|---|---|
| clean tech | 0–2% | 0.3 px | none | 180° on fast moves |
| editorial | 3–5% | 0.5 px | none | 180° |
| handmade | 5–8% | on twos | 1.5–3 px at 12 fps | none |
| filmic | 5–10% + halation | gate weave | none | 180° |
