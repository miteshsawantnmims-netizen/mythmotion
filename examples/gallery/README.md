# Before / after gallery

One preset per row. Left is what an agent makes on autopilot. Right is the same brief
run through the kit: concept first, a motion language, then the human-touch pass.
Each pair is a single HTML file with `window.seek(t)`, so you can open it in a
browser (space to pause) or render it:

```bash
python3 -I ../../skills/motion-critic/scripts/render_seek.py logo-sting.html out/logo --fps 30 --dur 4 --subframes 6
```

## Logo sting

![Logo sting, generic vs directed](logo-sting.gif)

| Generic | Directed |
|---|---|
| Purple gradient, glow, spin-and-overshoot scale on everything at once, then nothing moves | The ring draws itself, a dot falls in with gravity and squashes on landing, the ring absorbs the hit, the wordmark slides out from behind the mark, the tagline lands last |
| Every element shares one ease and one start time | Three beats of action with clear cause and effect (organic-motion, scene-continuity) |

## Product launch

![Product launch, generic vs directed](product-launch.gif)

| Generic | Directed |
|---|---|
| Three glass cards fly in from three directions, title fades in at the same moment and pulses forever | A cursor arrives on an arc, clicks, and the button becomes the panel. The claim ("Exports, in one click.") only appears after the product has shown it |
| Says "introducing" without showing anything | Show, then tell (product-video > saas-ui-animation) |

## Explainer

![Explainer, generic vs directed](explainer.gif)

| Generic | Directed |
|---|---|
| Three gradient circles and arrows pop in together with the same bounce | One idea at a time: each step lands, the line draws to the next, the camera follows the thought, then pulls back to show the system |
| Labels are single nouns | Each step has a verb and a one-line benefit |

## Social reel (9:16)

![Social reel, generic vs directed](social-reel.gif)

The red dashed bands are where the platform draws its own UI.

| Generic | Directed |
|---|---|
| Frame 0 is empty (that is the thumbnail), the caption sits under the buttons, colour flashes at 4 Hz | The hook is on screen at frame 0, everything lives in the safe zone, captions highlight word by word with the voice, one punch-in on the first beat |
| "WAIT FOR IT..." withholds the point | The point is the hook (format-reflow, motion-accessibility) |

## Lyric video

![Lyric video, generic vs directed](lyric-video.gif)

| Generic | Directed |
|---|---|
| The whole line fades in early and out late, Arial with a drop shadow | Each word arrives on its syllable (timings from `lyric_sync.py`), the meaning word is italic, coloured and held, the line is broken where the phrase breathes, a dot pulses on the beat, and the line leaves upward in a stagger |

## How these were checked

All five directed versions were rendered with `render_seek.py` and pass
`video_checks.py flash` (no more than 3 flashes a second). The style frames were
reviewed with the `motion-critic` rubric before the GIFs were made.
