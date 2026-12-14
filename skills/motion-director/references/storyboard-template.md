# Storyboard and beat map

Storyboard before you build. A storyboard is a table, not prose, so every shot answers the same questions.

## Beat map first

```
BPM: 112   fps: 30   frames/beat: 16.07   bar: 64.3 f   beat-1 offset: 0.42 s (f13)
Drop / hit: bar 5 beat 1  → f13 + 16 beats ≈ f270
Sections: Establish f0–f128 · Build f128–f270 · Peak f270–f340 · Resolve f340–f450
```

Round cumulative beats (`round(offset + n * framesPerBeat)`), never add a rounded per-beat value, or the edit drifts.

## Storyboard table

| # | Frames | Viewer sees | Job of this shot | Hero / support / still | Motion (in → hold → out) | Carried into next shot | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 0–64 | Single ink line on paper texture | Promise: something is about to be drawn | line / grain / everything else | line draws 0–40 with ease-out, breathes, accelerates off right | the line's end point and direction | soft pencil scratch, room tone |
| 2 | 64–128 | The line becomes the horizon of the product shot | Context | product / horizon / type | camera pushes 4% in log space; product settles with a 2-frame-late shadow | horizon y-position | low swell starts, J-cut 6 f early |

Rules the table must satisfy:

- Every shot has exactly one hero.
- Every row names what is carried into the next shot (see `scene-continuity` (Pro)).
- Compositions vary in scale: wide, close, macro, type-only. Two adjacent shots with the same scale and layout need a reason.
- Holds exist on purpose and are long enough to read (see `type-and-color` for reading time).
- The peak lands on the music's strongest moment, and only one shot is the peak.

## Shot notes (intent, not keyframes)

For each shot add one line of *direction*, the way a director talks to an animator:

> Shot 3: the card should arrive like it was set down by a careful hand, not thrown. Let the shadow catch up a beat late.
