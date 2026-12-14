# Camera language

Even in 2D motion graphics there is a camera: the frame's point of view. Decide what it is in MOTION.md, because the camera's character colours everything.

## What is the camera?

| Camera persona | Behaviour | Fits |
|---|---|---|
| **Locked-off** | does not move; all motion is inside the frame | precise, graphic, editorial |
| **Dolly / slider** | slow straight pushes and slides, eased, no rotation | premium, product |
| **Observer** | gentle drift, small reframes as subjects move, slight lag | documentary, intimate |
| **Handheld** | continuous low-frequency noise, small rotation, reacts to impacts | energetic, human, UGC |
| **Crane / drone** | wide arcs, parallax, reveals over obstacles | grand, architecture, travel |
| **Whip** | very fast pans between subjects with blur | sport, music, transitions |

## Moves and their meaning

| Move | Meaning | Values |
|---|---|---|
| Push in | focus, intimacy, importance growing | 3–8% scale over 2–5 s, ease in-out |
| Pull out | reveal context, release, ending | same, reversed; often the final shot |
| Pan / slide | follow, connect two ideas | lead the subject slightly; ease ends |
| Tilt / rise | aspiration, reveal from below | slow, with parallax |
| Orbit | show form, dimensionality | ≤ 30° for product, constant angular speed with eased ends |
| Rack focus | shift attention between layers | blur 0 → 6–12 px over 400–800 ms |
| Punch-in (cut) | emphasis in edits | 110–130% scale cut, no animation |
| Dutch angle | unease | 3–10°, rarely |

## Rules

- **Zoom in log space.** Interpolate `log(scale)`, not scale, or zooms appear to accelerate. `scale(t) = exp(lerp(log(s0), log(s1), ease(t)))`.
- **Never zoom in then straight out.** Hold, cut or change direction with intent.
- **Parallax sells depth.** Layers move at speeds proportional to 1/depth. Foreground 1.5–2×, midground 1×, background 0.2–0.5×.
- **The camera has mass.** It starts and stops with eased curves, and lags slightly behind the subject it follows (2–6 frames).
- **Handheld is noise, not wiggle-everything.** Low frequency (0.3–1 Hz) translation 2–8 px, rotation ≤ 0.4°, plus a tiny higher-frequency layer. Seeded. Add a small bump on impacts.
- **Beat punches.** On music-driven pieces, a scale bump of +1–3% on strong beats with exponential decay over ~8 frames feels like the camera breathing with the track. Use sparingly after the drop.
- **Motivate every move.** A move should follow a subject, reveal information, or express a feeling. "To make it dynamic" is not a motivation.
- **Respect vestibular comfort.** Large zooms, spins and fast parallax are reduced or removed in the reduced-motion version (`motion-accessibility`).
