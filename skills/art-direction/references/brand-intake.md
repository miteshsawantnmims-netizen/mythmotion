# Brand kit to motion language

Turn a brand kit (guidelines PDF, website, Figma library, or a folder of assets) into MOTION.md without guessing.

## 1. Collect (ask once for what's missing)

- Logo files (SVG preferred), clear-space and minimum-size rules, forbidden uses.
- Colours with roles (primary, secondary, neutrals, accent), and any ratios ("60/30/10").
- Typefaces with weights and licences (desktop for video, web for web output).
- Voice and tone words from the guidelines.
- Existing motion if any (videos, app transitions, ads). Pull frames with `contact-sheet.sh`.
- Photography/illustration style.
- 3–5 reference frames the client likes (theirs or others').

Never invent a brand colour or font. If something is missing, write `ASK` in MOTION.md and use a labelled placeholder.

## 2. Derive

| Brand evidence | Motion decision |
|---|---|
| Logo geometry (rounded, sharp, circular, stacked, a symbol with a meaning) | the metaphor and the signature move (`motion-presets/references/logo-sting.md` (Pro)) |
| Tone words | tone cell and curve family (`brand-to-motion.md`) |
| Colour ratios | colour script: which colour dominates when; where the accent is earned |
| Typeface personality | reveal method (mask rise for neo-grotesks, tracking-in for elegant serifs, weight change for variable faces) |
| Photography style | grade and texture (clean, filmic, grainy, bright) |
| Existing app motion | durations and curves for UI scenes, so product shots feel native |
| Forbidden uses | the never list |

## 3. Write MOTION.md and a one-page brand motion sheet

The sheet shows: the signature curve (plotted), base timing, the three springs, the logo sting storyboard in 4 frames, the type reveal, the transition family, the colour script, and the never list. It's what a client approves before production.

## 4. Validate

Animate one test shot (a title card or a logo resolve) and run `motion-critic` with the brand's own guidelines as the brief. Adjust MOTION.md before producing the full piece.
