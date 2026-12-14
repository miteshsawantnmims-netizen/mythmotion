# Generic vs directed: five before/after pairs

Same brief, two results. The generic version is what an agent produces on autopilot. The directed version is what a motion designer with a point of view produces. Read the reasoning, not just the numbers.

---

## 1. Headline reveal: "Built for the long run"

**Generic**
```css
.word { opacity: 0; transform: translateY(20px); animation: up .5s ease forwards; }
.word:nth-child(n) { animation-delay: calc(var(--i) * .1s); }
```
Every word fades up 20px, 100ms apart, default `ease`, then nothing. Reads as a template.

**Directed**
- Concept: endurance. Type should feel *planted*, like stakes going into ground.
- Words rise from a mask (no fade), 105% of line height, with a strong decelerating ease `cubic-bezier(0.16, 1, 0.3, 1)` over 700 ms.
- Stagger is not constant: 70, 60, 90 ms, so the phrase has a spoken cadence ("Built for · the long · run").
- "run" lands 3 frames late and settles with a 1% overshoot on scaleY only: a tiny weight-drop.
- Then the line holds, completely still, for 1.6 s (reading time), while a slow 0.5% drift on the background keeps the frame alive.

Why it is better: one idea (planted), irregular rhythm that follows speech, mask instead of fade, a single accent moment, a designed hold.

---

## 2. Card entrance in a product demo

**Generic:** three cards scale from 0 to 1 with `ease-in-out`, all at once, 400 ms.

**Directed**
- Cards start at scale 0.94 and opacity 0, never from scale 0 (nothing appears from nothing).
- Lead card enters first; the other two follow at 2 and 4 frames: overlap, not a queue.
- Each card is driven by a spring (stiffness 180, damping 22, mass 1). The shadow is a separate layer driven by the same spring delayed 2 frames, so the card seems to touch down.
- Text inside each card arrives 4 frames after its card: secondary action.
- No card overshoots more than 2%: this is a fintech brand (see `art-direction` tone matrix).

---

## 3. Logo sting

**Generic:** logo scales up with a bounce, lens flare, whoosh, glow pulse. 3 s.

**Directed**
- Concept from the brand: the mark is a folded paper corner. So the sting is a *fold*.
- 0–0.6 s: a flat sheet of brand colour fills frame, paper grain at 6% opacity, a single crease line draws itself.
- 0.6–1.4 s: the sheet folds along the crease (3D rotateY with perspective 1400px, eased with anticipation: it lifts back 3° before folding).
- 1.4 s: the fold *becomes* the mark (shape continuity). Sound: one dry paper fold foley, 1 frame before the visual.
- 1.4–3.0 s: wordmark fades in by tracking from +80 to 0 over 900 ms. Hold. Nothing else moves except grain.

Why: the motion comes from the logo's own idea, the sound is real and singular, and the end holds long enough to be remembered.

---

## 4. Edit of a 20 s social reel

**Generic:** cut every beat, a crossfade on every cut, zoom-in on every shot, captions in the centre in white Arial bold.

**Directed**
- Cuts on 4-beat phrases in the opening, 2-beat in the build, every beat only for 2 s before the drop.
- Hard cuts by default; one match cut (round coffee cup to round sun) at the turn of the story.
- Push-ins only on shots where something is being revealed; everything else holds or drifts.
- Captions: brand typeface, bottom-centre above the platform UI band, 2 lines max, key word in the accent colour, timed to speech (see `motion-accessibility`).
- Sound: J-cut into the final scene, 0.7 s of near-silence before the drop so the drop actually hits.

---

## 5. Data reveal: "Revenue up 38%"

**Generic:** bar grows linearly from 0 to full in 1 s, number counts up linearly, both at once.

**Directed**
- The number is the hero; the bar is support. The bar starts first, the number starts 6 frames later.
- Number counting uses an ease-out (fast then slow), and it settles on the final value a beat *before* the bar finishes, so the eye goes number → bar.
- Digits are tabular figures so the width doesn't jitter while counting.
- At the end the "38%" gets a single, small weight change (variable font 500 → 700 over 250 ms) instead of a bounce.
- Background stays still. One accent colour, used only on the 38.

---

## The pattern behind all five

| Generic habit | Directed alternative |
|---|---|
| Same easing everywhere | A signature curve plus one contrasting curve, chosen from the feeling |
| Everything moves together | Hero first, support after, still things stay still |
| Constant stagger | Rhythmic stagger that follows meaning or speech |
| Fade as the default entrance | Masks, wipes, physical arrivals, carried shapes |
| Scale from 0, bounce | Start near final size; overshoot only when the tone allows |
| Effects stacked for "wow" | One idea, one wow moment, protected by quiet |
| No holds | Designed holds sized to reading time, kept alive by micro-motion |
| Stock whoosh on every cut | Real, sparse, layered sound tied to the concept |
