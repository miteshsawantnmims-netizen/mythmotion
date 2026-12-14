# Brief intake

One round of questions, maximum. Group them, number them, offer a default for each so the user can answer "defaults are fine".

## The questions

1. **What is it and where does it play?** Format (logo sting, launch film, reel...), platform, aspect ratio, length. *Default: 16:9, 1920x1080, 30 fps for video; 9:16 1080x1920 for social; 60 fps only for UI demos and fast type.*
2. **Who watches, and what should they feel?** One sentence on the viewer, up to three feeling words for the first second and for the last second. *Default: infer from the brand and say so.*
3. **The one thing it must say.** If the viewer remembers one sentence, which? *No default: if missing, propose one and mark it as a proposal.*
4. **Real assets.** Logo (SVG preferred), colours (hex), fonts (files or names), footage, product screenshots, voice-over, music. *Default: never invent a logo or a brand colour; use neutral placeholders clearly named `PLACEHOLDER_` and list them in the hand-off.*
5. **Sound.** Is there music or voice-over? BPM if known. *Default: design to a 100 to 120 BPM grid and leave room for a track.*
6. **Never.** One thing the motion must never do (bounce, glitch, neon, stock-looking 3D...).
7. **Engine.** Remotion, GSAP, CSS, Lottie, After Effects, or "whatever is best". *Default: see `motion-director` SKILL.md, "Choosing the output engine".*

If a question goes unanswered, ask once more, then decide and record the decision.

## BRIEF.md template

```markdown
# Brief

**Piece:** <format>, <length>s, <W>x<H> @ <fps>, plays on <platform>
**Viewer:** <one sentence>
**Must say:** <one sentence>
**Feeling:** opens <word, word> → lands <word, word>
**Assets:** <list; PLACEHOLDER_ items flagged>
**Sound:** <track / BPM / VO / none>
**Never:** <list>
**Engine:** <choice and one-line reason>
**Done means:** passes motion-critic rubric ≥ 4.0 with no category below 3, accessibility checks green
```

## Reading between the lines

| They say | They usually mean |
|---|---|
| "Make it pop" | More contrast in timing (faster accents, longer holds), not more effects |
| "Make it premium" | Fewer moves, longer holds, slower eases, tighter palette, better type |
| "Make it fun" | Overshoot, squash, playful rhythm, colour; still one idea |
| "Make it like Apple" | Restraint, big type, precise holds, real product, sound-led reveals |
| "Make it more dynamic" | Camera movement and pacing variation, not everything moving at once |
| "It feels cheap" | Linear or default easing, twinning, empty frames, stock sounds, no texture |
