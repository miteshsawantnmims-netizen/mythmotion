# Curves and springs

## Reading a curve

Animators in After Effects work with two graphs:

- **Value graph** — position over time. The slope is speed. A curve that flattens at the end = deceleration (a landing).
- **Speed graph** — speed over time. A tall peak early with a long low tail = a fast start and a soft, long landing. This is the shape behind most "premium" motion.

Tip from practice: Easy Ease (symmetric ease in/out at 33%) is a starting point, not an answer. Pull the incoming influence to 70–90% for landings so the tail gets long and soft. Asymmetric curves feel intentional; symmetric ones feel default.

## Curve set (cubic-bezier)

| Name | Value | Use |
|---|---|---|
| out-soft | `cubic-bezier(0.22, 1, 0.36, 1)` | default landing, calm brands |
| out-strong | `cubic-bezier(0.16, 1, 0.3, 1)` | type reveals, decisive arrivals (like expo-out) |
| out-quick | `cubic-bezier(0.2, 0, 0, 1)` | UI, technical brands |
| in-exit | `cubic-bezier(0.55, 0, 0.75, 0.2)` | exits, things leaving frame |
| in-out-body | `cubic-bezier(0.65, 0, 0.35, 1)` | objects travelling on screen from rest to rest |
| back-out | `cubic-bezier(0.34, 1.56, 0.64, 1)` | playful landings with overshoot (≈ 10%) |
| anticipate | keyframe: dip 8% opposite over first 20%, then out-strong | deliberate, weighty actions |

Rules:
- Entrances decelerate (out). Exits accelerate (in). Moves between two resting states use in-out.
- Never use CSS `ease`, `ease-in-out` or `linear` as a deliberate choice in a directed piece; they are defaults.
- Linear is correct only for constant processes: rotation of a loader, a drawing pen at constant speed, a ticker, parallax layers driven by a camera that is itself eased.

## Springs

A damped spring is defined by stiffness k, damping c and mass m. What matters is the **damping ratio** ζ = c / (2√(k·m)) and the natural frequency ω = √(k/m).

| ζ | Feel |
|---|---|
| < 0.5 | bouncy, toy-like |
| 0.5–0.75 | lively, a visible overshoot |
| 0.75–0.95 | soft landing, a tiny overshoot (most organic) |
| 1.0 | critically damped: fastest without overshoot |
| > 1 | sluggish, heavy |

Presets (mass 1):

| Name | stiffness | damping | ζ | Use |
|---|---|---|---|---|
| settle | 170 | 26 | 1.0 | cards, panels, calm landings |
| gentle | 120 | 18 | 0.82 | editorial, handmade |
| lively | 220 | 14 | 0.47 | playful brands |
| snap | 400 | 30 | 0.75 | UI feedback, toggles |
| float | 60 | 14 | 0.9 | ambient, background |
| heavy | 90 | 22 | 1.16 | large objects, logos with weight |

Remotion uses `spring({frame, fps, config: {stiffness, damping, mass}})`. Framer Motion / Motion uses the same three numbers. GSAP has no native spring: use the closed form below in a custom ease, or `elastic.out(amplitude, period)` for a rough match.

### Closed-form spring (deterministic, any t)

Step response from 0 to 1, initial velocity v0 (in units/s):

```js
function spring(t, { stiffness: k = 170, damping: c = 26, mass: m = 1, v0 = 0 } = {}) {
  if (t <= 0) return 0;
  const w0 = Math.sqrt(k / m), z = c / (2 * Math.sqrt(k * m));
  if (z < 1) {
    const wd = w0 * Math.sqrt(1 - z * z);
    const A = 1, B = (z * w0 - v0) / wd;
    return 1 - Math.exp(-z * w0 * t) * (A * Math.cos(wd * t) + B * Math.sin(wd * t));
  }
  if (z === 1) return 1 - Math.exp(-w0 * t) * (1 + (w0 - v0) * t);
  const r1 = -w0 * (z - Math.sqrt(z * z - 1)), r2 = -w0 * (z + Math.sqrt(z * z - 1));
  const B = (v0 + r1) / (r2 - r1), A = -1 - B; // y(0)=0, y'(0)=v0
  return 1 + A * Math.exp(r1 * t) + B * Math.exp(r2 * t);
}
// value = from + (to - from) * spring(time - startTime, preset)
```

For a value that changes target several times, sum one spring per change: `v(t) = v0 + Σ (target_i − target_{i−1}) · spring(t − t_i)`. This keeps motion continuous when interrupted.

### Settling time

Approximate time to settle within 1%: `4.6 / (ζ·ω)` for ζ < 1. Use it to place the next beat so you don't cut a spring mid-wobble.

## Durations by size and distance

Bigger things and longer travels take longer; small UI things are fast.

| Element | Duration |
|---|---|
| micro feedback (button, toggle) | 100–200 ms |
| small element entering | 200–350 ms |
| card / panel | 300–500 ms |
| full-frame transition | 500–900 ms |
| hero reveal / logo resolve | 800–1600 ms |
| camera move | 1.5–4 s |

For video, think in frames at the project rate and snap to the base unit in MOTION.md.
