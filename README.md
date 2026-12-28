# mythmotion

![mythmotion: motion that looks directed, not generated](docs/assets/hero.jpg)

<p align="center"><a href="#install"><b>Install free</b></a> &nbsp;·&nbsp; <a href="docs/assets/ai-slop-checklist.pdf"><b>Free AI-slop checklist (PDF)</b></a> &nbsp;·&nbsp; <a href="https://gumroad.com/l/mythmotion-pro?code=LAUNCH15"><b>Get mythmotion Pro</b></a></p>

**A motion studio in a skill kit.** Free agent skills for Claude Code, Cursor and Codex that make an AI agent work like a motion designer and editor with taste: feeling first, a written motion language, organic physics, editing craft, a detailing pass that removes the "AI look", and a render-critique loop that judges real frames.

![Generic vs directed: the same headline, cards and end card, animated on autopilot (left) and directed with this kit (right)](examples/generic-vs-directed/preview.gif)

*Left: what an agent produces on autopilot. Same ease everywhere, constant stagger, scale-from-zero, glow gradients, a dead fade-out. Right: the same brief directed with this kit. Mask-rise type with a spoken cadence, cards that land on springs with lagging shadows, a dot that travels on an arc and becomes the colour flood (shape continuity), grain, sub-frame motion blur. The source is [`examples/generic-vs-directed/index.html`](examples/generic-vs-directed/index.html), one file you can open in a browser (Space to play or pause, arrow keys to step through frames).*

---

## Why this exists

Agents can already move pixels. The problem is that the result looks generated. Everything fades up 20 px, everything moves at once, every ease is the default, the cards scale up from zero and the gradient is purple. Each of those choices is fine alone. Together they read as a template, and viewers notice even when they can't say why.

Motion designers and editors avoid this by working in a fixed order:

1. Decide what it should **feel** like before touching a keyframe.
2. Write the **rules** (a motion language), including what never moves.
3. Make things **physical**: weight, overlap, settling, texture, a camera with mass.
4. Design **time**: rhythm, cuts on the beat or on action, holds long enough to read, sound.
5. **Carry** something across every cut, so the piece doesn't play like a slideshow.
6. Do a **detailing pass** by eye: asymmetric curves, offsets instead of twinned moves, real sound.
7. **Critique** the render, not the code, and fix the biggest gap first.

This kit teaches an agent that order.

## Before / after gallery

Five presets, each done on autopilot (left) and directed with mythmotion Pro (right). All five are single HTML files in [`examples/gallery/`](examples/gallery/README.md), with the decisions explained.

| Logo sting | Product launch |
|---|---|
| ![Logo sting](examples/gallery/logo-sting.gif) | ![Product launch](examples/gallery/product-launch.gif) |
| **Explainer** | **Lyric video** |
| ![Explainer](examples/gallery/explainer.gif) | ![Lyric video](examples/gallery/lyric-video.gif) |

![Social reel 9:16, with the platform UI zones shown in red](examples/gallery/social-reel.gif)

## Style library: 27 styles studied from real work

Se7en's scratched titles, Saul Bass's bars and cut paper, Vertigo's spirals, Stranger Things' converging glow, Enter the Void's strobe, Prince and Kanye's lyric type, split-flap boards, the Apple line rise, the whip pan, shape bursts, circle wipes, squash-and-stretch drops, grid waves and more, each rebuilt as working code with our own type. **[Watch all 27 →](https://miteshsawantnmims-netizen.github.io/mythmotion/styles/)** Three recipes are free in [`style-samples.md`](skills/type-and-color/references/style-samples.md); all 27 come with Pro, with frame-by-frame breakdowns and After Effects steps.

## The skills

| Skill | What it does |
|---|---|
| [`motion-director`](skills/motion-director/SKILL.md) | **Start here.** Runs the studio workflow from brief to delivery and loads the other skills when each step needs them. Free edition: the full workflow, a quick slop check, and five before/after examples. |
| [`art-direction`](skills/art-direction/SKILL.md) | Feeling words, a visual metaphor, a moodboard described by what each reference *does*, and a per-project `MOTION.md` with restraint rules and a never list. |
| [`organic-motion`](skills/organic-motion/SKILL.md) | Springs (with a closed-form spring you can evaluate at any frame), anticipation, follow-through, arcs, seeded imperfection, grain and boil, motion blur, camera language. |
| [`type-and-color`](skills/type-and-color/SKILL.md) | Kinetic type reveals per engine, reading-time holds, type scale for video, lyric timing, colour scripts, OKLCH interpolation, contrast. |
| [`motion-critic`](skills/motion-critic/SKILL.md) | A 10-category rubric with hard gates, a render-critique loop with fresh-eyes critics, and measurement scripts. |
| [`motion-accessibility`](skills/motion-accessibility/SKILL.md) | Reduced-motion design, vestibular triggers, the three-flashes rule, caption timing and placement, contrast, pause controls. |


### Blender and 3D motion (`vendor/`)

27 open-source skills chosen for motion work and copied unmodified, with [credits](CREDITS.md). Install them with `./install.sh --blender`. They need [Blender](https://www.blender.org/download/) 5.2 or newer. To work inside an open Blender window, add the free [Blender connector](https://claude.com/connectors/blender); rendering from scripts doesn't need it.

| For | Skills |
|---|---|
| A whole film from one sentence | `blender-motion-graphics` |
| Directing Blender live, through the connector | `blender-motion` |
| Scenes, animation, camera, light, materials, rendering, simulation, compositing | `blender-core` and 17 more `blender-*` skills |
| Procedural setups with artist controls | `procedural-blender-nodes` |
| Stop-motion clay | `blender-claymation` |
| 3D in the browser, narrated 3D explainers, title sequences | `web-3d-motion`, `explainer-video-3d`, `title-sequence-3d` |
| Named UI, data and type effects | `motion-effects` |
| Finding out why a shot looks wrong | `motion-design-critique` |

### Measurement scripts (`skills/motion-critic/scripts/`)

| Script | Checks |
|---|---|
| `render_seek.py` | Renders any HTML page that exposes `window.seek(t)` to MP4 with Playwright and ffmpeg, with optional 180° sub-frame motion blur and style-frame stills |
| `contact-sheet.sh` | The whole piece on one timestamped image, or a dense sheet around a transition |
| `frozen-time.sh` | Dead holds: stretches where nothing changes |
| `video_checks.py` | One-frame pops, loop seams (position and velocity), and a screening check for general and red flashes (WCAG 2.3.1) |
| `loudness.sh` | Integrated LUFS, true peak and loudness range against delivery targets |
| `captions_check.py` | SRT/VTT reading speed, line length, line count, duration and gaps |
| `sync_report.py` | Hard gate: every word, cut and hit against the real vocal onsets and beats, in frames; `--snap` fixes them |
| `align_check.py` | Hard gate: the real ink of every settled text block against the grid, safe area and other blocks |
| `beat_grid.py` | Beat frames for a BPM and frame rate, rounded cumulatively so cuts don't drift, or detected from audio |

## Free vs Pro

The free edition is the trailer: it teaches an agent to direct, move things organically and judge its own renders. **mythmotion Pro** is the full studio.

| | Free | Pro |
|---|---|---|
| Direction workflow (brief, concept, MOTION.md, critique) | ✓ | ✓ full studio loop, one command |
| Organic motion, type and colour, accessibility, critic rubric | ✓ | ✓ |
| Render any seek(t) page to MP4, contact sheets, flash and hold checks | ✓ | ✓ plus auto scoring and CRITIQUE.md each round |
| Anti-AI-slop detailing pass from working editors (`human-touch`) | quick 10-point check | ✓ 45+ tells with fixes in AE, Premiere and code, plus the After Effects text-animator look in code |
| Editing craft, scene continuity, presets, engine guides (Remotion, HyperFrames, GSAP, Lottie, AE) | | ✓ |
| **Style library**: 27 styles from real title sequences, music videos and shape-led motion, working code, breakdowns, AE steps | 3 samples + gallery | ✓ all 27 |
| **Lyric lock**: every word placed on its sung onset, audit track with clicks, fails if anything drifts past 1 frame | | ✓ |
| **Audio QC**: clipping, true peak, clicks at cuts, loudness, and a check that the clean edit really removes the words | | ✓ |
| **Hyperactive motion playbook**: exact easing values, layered hit timing, shape-led transitions | | ✓ |
| **Lyric sync**: listens to the song and times every word | | ✓ |
| Audio-reactive motion, data motion, 3D and shaders, character animation | | ✓ |
| Footage editing: dead-air removal, music ducking, 9:16 reframing | | ✓ |
| After Effects .jsx and Premiere / Resolve XML + EDL exports, AE rigs (spring, beat pulse, karaoke, studio setup) | | ✓ |
| 12 directed templates (stings, titles, lower thirds, quote, stat, reel hook, lyric styles), batch render from a spreadsheet | | ✓ |
| 20 transitions (HTML, Remotion, HyperFrames), 10 colour LUTs, 14 original sound effects | | ✓ |
| Blender studio: tested motion-graphics kit with springs, kerned 3D letters, checks and resumable renders | open-source skills in `vendor/` | ✓ |
| Remotion and HyperFrames starters, A/B eval suite | single-file HTML starter | ✓ |
| Reference video to style tokens, brand tokens from a logo | | ✓ |

[![mythmotion Pro](docs/store/pro-cover.jpg)](https://gumroad.com/l/mythmotion-pro?code=LAUNCH15)

**[Get mythmotion Pro on Gumroad](https://gumroad.com/l/mythmotion-pro?code=LAUNCH15)**: ₹399 for the first 15 buyers, then ₹999. Includes a launch video kit for your own product, 40 ready briefs, lifetime updates, and access to the private Pro repository on GitHub (give your GitHub username at checkout or reply to your receipt).

## Install

**One line (no clone needed):**
```bash
curl -fsSL https://raw.githubusercontent.com/miteshsawantnmims-netizen/mythmotion/main/install.sh | bash               # Claude Code
curl -fsSL https://raw.githubusercontent.com/miteshsawantnmims-netizen/mythmotion/main/install.sh | bash -s -- cursor  # Cursor
curl -fsSL https://raw.githubusercontent.com/miteshsawantnmims-netizen/mythmotion/main/install.sh | bash -s -- codex   # Codex
```

**From a clone:**
```bash
git clone https://github.com/miteshsawantnmims-netizen/mythmotion
cd mythmotion
./install.sh                    # Claude Code, all projects (~/.claude/skills)
./install.sh project            # Claude Code, this project (./.claude/skills)
./install.sh cursor             # Cursor (~/.cursor/skills); add "project" for ./.cursor/skills
./install.sh codex              # Codex (~/.agents/skills); add "project" for ./.agents/skills
./install.sh --blender          # also install the 27 Blender and 3D motion skills
./install.sh --with-vendor      # also install every vendored companion skill
```

**Claude Code plugin:** `/plugin marketplace add miteshsawantnmims-netizen/mythmotion`, then `/plugin install mythmotion`.

**Skills CLI:** `npx skills add miteshsawantnmims-netizen/mythmotion`

**Download:** the zip on the [latest release](https://github.com/miteshsawantnmims-netizen/mythmotion/releases/latest).

**Claude.ai / Claude desktop:** zip a skill folder (for example `skills/motion-director`) and upload it under Settings → Capabilities → Skills. Start with `motion-director`, `art-direction`, `organic-motion`, `human-touch` and `motion-critic`.

**Recommended companions:** Remotion's official skills (`npx skills add remotion-dev/skills`). The official GSAP skills and the HyperFrames skills (Apache-2.0) are already included in `vendor/`.

## Try it

```
Make a 4-second logo sting for "Fold", a paper-based notebook brand. Logo SVG attached.
```
```
Direct a 30-second product launch film for our app from these screenshots, cut to this track (112 BPM).
```
```
This Remotion video looks generic. Run the human-touch pass and the critic, and fix what they find.
```
```
Make a lyric video for the first chorus. Lyrics and timings are in chorus.lrc.
```
```
Review this GSAP hero animation for feel, performance and reduced motion.
```
```
Make a 30-second SaaS launch video for our dashboard from these Figma frames, in HyperFrames.
```
```
Put a person-behind-the-title effect on this clip and grade it warm and filmic.
```

The agent should write `BRIEF.md`, `CONCEPT.md`, `MOTION.md` and `STORYBOARD.md` before it builds anything, render style frames first, and finish with a `CRITIQUE.md` ledger that shows measured before-and-after numbers.

## What's different from other motion skills

We read about 24 public skill repos for motion, Remotion, GSAP, Lottie, After Effects and editing (see [CREDITS.md](CREDITS.md)). Many of them are excellent at one engine or one format. This kit adds what we found missing across all of them:

- **Concept before technique.** Every project starts with feeling words and a metaphor, and every rule in `MOTION.md` exists because of that concept.
- **Restraint as a rule.** One hero per frame, one protected "wow" moment, written stillness rules and a never list.
- **An anti-slop pass grounded in editors' practice.** Specific tells, how to detect them on rendered frames, and how to fix them in code, After Effects and Premiere.
- **Continuity as a system.** A named carrier crosses every cut, with exact pixel and velocity handoffs.
- **Engine-agnostic direction.** The same `MOTION.md` drives Remotion, GSAP, CSS, Lottie or After Effects.
- **Judging the render, not the code.** A rubric with hard gates, measurement scripts, and critics who never see the builder's reasoning.
- **Accessibility built in from the start,** not added at the end.

## Repository layout

```
skills/        the 6 free mythmotion skills (SKILL.md + references/ [+ scripts/])
examples/      runnable demos: generic vs directed, and the 5-preset gallery (made with Pro)
templates/     single-file HTML seek starter
tools/         validate.py and build_docs.py
vendor/        third-party skills copied unmodified, each under its own licence
CREDITS.md     sources, licences and commit hashes
install.sh     installs for Claude Code, Cursor or Codex
.claude-plugin/ plugin and marketplace manifests
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Before/after pairs are the most useful contribution. Keep new rules measurable: every rule needs a number or a yes/no test. Run `python3 tools/validate.py` before opening a PR.

## Licence

The original work is under the MIT licence (see [LICENSE](LICENSE)). Vendored material keeps its own licence (MIT, Apache-2.0, CC-BY-4.0 or CC0-1.0); see [CREDITS.md](CREDITS.md).
