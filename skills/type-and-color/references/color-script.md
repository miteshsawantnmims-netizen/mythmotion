# Colour script and colour in motion

## Writing a colour script

Add a row to the storyboard table: the dominant colour mood of each section.

```
Shot:   1      2      3      4       5        6
Mood:   cool   cool   neutral warm   ACCENT   warm-calm
BG:     #1c2230 #1c2230 #2a2b2e #f1e7da #f1e7da #f6efe6
Accent: none   none   hint    hint    FULL     logo only
```

The payoff gets the accent at full strength; earlier sections earn it by withholding.

## OKLCH interpolation

```css
background: linear-gradient(90deg in oklch, oklch(0.62 0.19 260), oklch(0.78 0.15 60));
color: color-mix(in oklch, var(--from) calc(100% - var(--p)), var(--to));
```
```js
import { interpolate, formatHex } from "culori";
const mix = interpolate(["#2b59ff", "#ff8a3d"], "oklch");
formatHex(mix(0.5));
```
For hue interpolation choose the short way around unless the long way is the point (rainbow sweeps).

## Palettes by tone cell

| Cell | Palette tendency |
|---|---|
| Calm × soft | warm neutrals, low chroma, one muted accent |
| Calm × sharp | near-black or off-white base, one saturated precise accent |
| Kinetic × soft | bright, high chroma, 2–3 friendly hues, rounded contrast |
| Kinetic × sharp | high contrast, black + one acid accent, or bold duotones |

## Changing colour with shape

- **Flood:** a circle grows from the object that triggers the change, until it clears the farthest corner (radius = distance to farthest corner × 1.05), in 300–450 ms with `out-strong`.
- **Wipe:** a shape travels in the direction of motion, revealing the new colour behind.
- **Ink bleed:** displacement-mapped edge grows organically from a point.
- **Light sweep:** a gradient band passes, changing the colour behind it.

## Contrast checks

- Settled text ≥ 4.5:1 (normal) or ≥ 3:1 (large ≥ 24 px regular or 18.7 px bold).
- Check the worst frame of a gradient background, not the average.
- Simulate deuteranopia and protanopia for meaning-carrying colour.
