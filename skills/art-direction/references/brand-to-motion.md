# Brand attributes to motion

| Attribute | Curves | Timing | Transitions | Texture | Avoid |
|---|---|---|---|---|---|
| Trustworthy | firm decelerations, no overshoot | medium (300–600 ms), steady holds | hard cut, clean crossfade | none or very fine | bounce, glitch, chaos |
| Rebellious | sharp accelerations, abrupt stops | irregular, syncopated | smash cuts, jump cuts, stutters | xerox, halftone, grain | symmetry, gentle fades |
| Handmade | stepped, imperfect | on twos, irregular stagger | paper turns, hand wipes | boil, paper, ink | perfect vectors, gradients |
| Technical | linear segments with eased ends | exact multiples of a base unit | grid wipes, mechanical reveals | thin lines, monospace | organic wobble |
| Luxurious | very soft, long eases | slow (600–1200 ms), long holds | slow dissolves, light sweeps | fine grain, soft light | speed, clutter, bright saturation |
| Joyful | springy with overshoot | quick, bouncy | shape morphs, pops | flat colour, round shapes | heavy, dark, slow |
| Calm/wellness | sine-like, breath cycles | slow, cyclical | crossfades, blooms | soft blur, gradients | hard cuts on beats |
| Bold/sport | aggressive ease-out-expo | fast, on the beat | whips, speed ramps | motion blur, smears | timid moves, long holds |

## Worked languages (short form)

**1. Fintech app (calm × sharp).** Signature `cubic-bezier(0.2, 0, 0, 1)`, base 0.3 s, overshoot 0, travel ≤ 24 px, transitions: hard cut, shared-element card morph. Numbers count with ease-out and tabular figures. Never: bounce, confetti, neon.

**2. Kids' snack brand (kinetic × soft).** Springs 220/12/1 with visible overshoot, squash 8% on landings, stagger 40–90 ms playful. Transitions: shape morphs, iris wipes in the brand circle. Texture: flat colour with a thick outline boil at 12 fps. Never: sharp corners, grey, slow holds over 1.2 s.

**3. Architecture studio (calm × sharp, grand).** Slow camera with parallax, 2–4 s moves, push-ins in log space, line drawings that build at constant speed then hold. Type: tracking-in reveals. Never: overshoot, saturated colour, music hits.

**4. Indie music label (kinetic × sharp, rebellious).** Cuts on the beat and off it, type smashes in on hits with 2-frame smears, halftone texture, stutter frames. Never: smooth crossfades, centred symmetrical layouts for long.

**5. Skincare (calm × soft, intimate).** Breath-cycle loops, macro framing, slow light sweeps, cream-white palette with one warm accent, captions small and elegant. Never: hard cuts on drums, chrome, aggressive zooms.
