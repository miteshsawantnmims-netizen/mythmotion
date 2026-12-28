# Credits

mythmotion stands on the work of other skill authors, animators and editors. This file lists everything we copied (with its licence) and everything that informed our own writing.

## Vendored skills (copied unmodified into `vendor/`)

Each folder keeps the upstream LICENSE file. Commit hashes are the exact versions copied, on 2026-12-13 unless a row says otherwise.

| Folder | Upstream | Licence | Commit | What it adds |
|---|---|---|---|---|
| `vendor/greensock-gsap-skills` | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT, © 2026 GreenSock | `aed9cfd` | Official GSAP API skills: core, timeline, ScrollTrigger, plugins, React, frameworks, utils, performance |
| `vendor/emilkowalski-skills` | [attentiondotnet/emilkowalski_skills](https://github.com/attentiondotnet/emilkowalski_skills) | MIT, © 2026 Emil Kowalski | `f76bece` | Design-engineering motion review, animation vocabulary, Apple-style fluid motion |
| `vendor/iart-motion-design-skills` | [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | MIT, © 2026 iart.ai | `1af5229` | Animation principles, art direction, beat-sync editing, colour, logo animation, AE expressions and scripts, Remotion, backgrounds, shot composition |
| `vendor/iart-kinetic-typography-skills` | [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | MIT, © 2026 iart.ai | `d87bc83` | Kinetic type techniques across CSS, GSAP, Framer Motion, Remotion |
| `vendor/echris6-motion-video-kit` | [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | MIT, © 2026 echris6 | `e4b1c00` | Gauntlet critic loop, quality bar, audio rules, measurement scripts |
| `vendor/howseen-motion-design` | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | MIT, © 2026 Howseen AI | `3d90d34` | Code-only motion pipeline: seek(t) engine, Playwright render, sub-frame blur, critics' lessons |
| `vendor/frankxai-motion-design-agent-skills` | [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | CC0-1.0 | `f34fb25` | Motion director, web motion auditor, generative media director, Remotion agent |
| `vendor/kmilo93sd-editing-videos` | [kmilo93sd/agent-video-editor](https://github.com/kmilo93sd/agent-video-editor) | MIT, © 2026 kmilo93sd | `8e32c0a` | Editing judgment with sourced numbers (text, references, recipes only; the audio/graphics libraries were not copied) |
| `vendor/heygen-hyperframes-skills` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0, © HeyGen and contributors | `bd4bcc4` | HyperFrames skills (`skills/`) and house skills (`house-skills/`, from `.agents/skills`): render contract, CLI, registry of about 450 blocks, media, Figma, reverse-any-video, motion doctrine, velocity-matched seams, oversized cursor, captions overlay. Unmodified; the skills send optional usage notes to HeyGen |
| `vendor/vidmoat-skills` | [vidmoat/skills](https://github.com/vidmoat/skills) | Text CC-BY-4.0, scripts Apache-2.0, © 2026 Buzz Innovations Ltd and contributors | `ec2c2a9` | Specialist briefs: motion designer, colourist, sound designer, accessibility lead, captions, J/L cuts, pacing, beat sync, speed ramps, camera motion and more (18 skills, unmodified). "Vidmoat" is their trademark; no endorsement implied |
| `vendor/el4cteo-blender-skills` | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | MIT, © 2026 EL4CTEO | `d26a132` (copied 2026-12-28) | 18 of its 28 Blender 5.2/5.3 skills, the ones that serve motion work: core runner, animation, camera framing, lighting, rendering, geometry nodes, simulation, compositing, video editing, materials, toon look, weather, rigging, face shapes, scene setup, asset checks, environments, hard-surface modelling. The game-asset skills were left out |
| `vendor/lobzyjay-motion-design` | [LobzyJay/motion-design-with-claude-and-codex](https://github.com/LobzyJay/motion-design-with-claude-and-codex) | MIT, © 2026 Adewale (LobzyJay) | `9f1067d` (copied 2026-12-28) | Directing Blender through the official connector, three.js films, narrated 3D explainers, motion diagnostics (4 of 6 skills) |
| `vendor/hash7777-blender-motion-graphics` | [Hash-7777/Opus-5.6_blender_motion_graphics_skill](https://github.com/Hash-7777/Opus-5.6_blender_motion_graphics_skill) | MIT, © 2026 Seif Hashish; bundled three.js MIT, © three.js authors | `8a95671` (copied 2026-12-28) | One sentence to a finished Blender film: ideas, physics, surfaces, sound, checks. Rendered clips, sounds and README pictures were not copied |
| `vendor/gokayfem-procedural-blender-nodes` | [gokayfem/video-to-blender](https://github.com/gokayfem/video-to-blender) | MIT, © 2026 gokayfem | `bfeca3f` (copied 2026-12-28) | Procedural node systems from Python, with a node-group library (the skill folder only) |
| `vendor/angrypenguinpng-blender-claymation` | [angrypenguinpng/blender-claymation-skill](https://github.com/angrypenguinpng/blender-claymation-skill) | MIT, © 2026 angrypenguinpng | `0be7cc0` (copied 2026-12-28) | Stop-motion clay films in Blender |
| `vendor/charlie947-motion-graphics` | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | MIT, © 2026 Charlie Hills | `66e3609` (copied 2026-12-28) | 16 motion effect recipes and the 3D title sequence (2 of 15 skills) |

## Adapted code

- `skills/motion-critic/scripts/contact-sheet.sh`, `frozen-time.sh`, `loudness.sh` are adapted from echris6/motion-video-kit (MIT, © 2026 echris6): timestamps added to contact sheets, hold-span reporting added to frozen-time, targets printed by loudness.

## Test data and tools

- The `lyric-sync` accuracy test used one song from the [JamendoLyrics](https://github.com/f90/jamendolyrics) benchmark ("Embers" by Avercage, CC-licensed, with hand-labelled word timings). It was used locally for evaluation and is not redistributed.
- `lyric_sync.py` is our own code. The approach (recognise words, align the known lyrics, keep honest gaps) was informed by [lyric-align](https://pypi.org/project/lyric-align/) (MIT) and the research on source separation for lyrics transcription ([arXiv 2506.15514](https://arxiv.org/abs/2506.15514)). It uses [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (MIT), [librosa](https://librosa.org) (ISC) and optionally [Demucs](https://github.com/facebookresearch/demucs) (MIT) as dependencies; none are bundled.

## Ideas that informed our own writing (no text copied)

- Repositories surveyed but **not copied** because they carry no licence or a restrictive one: remotion-dev/skills (no licence file; install it directly with `npx skills add remotion-dev/skills`), mattypark/Motion-graphics-skill (no licence), imMamdouhaboammar/motion-graphics-skills (proprietary), Jakubantalik/transitions.dev (custom licence forbidding redistribution of the library), Vincentwei1021/video-talkcraft and anything2explainer (no clear licence).
- Surveyed on 2026-12-28 for the Blender update and not copied: arjun988/blender-skills (MIT, mostly game assets), RobLe3/cc-blender-skill (MIT, logo and mascot reconstruction), mromidev/claude-blender-skills (MIT, hours-long realistic films), remi-kailli/blender-procedural-animation-skill (code MIT, characters reserved), kevinbadi/blender-skills (no licence), ahujasid/mcp-for-blender (GPL-3.0).
- Also surveyed: Vincentwei1021/video-shotcraft (Apache-2.0), bangtutorial/bang-motion (MIT), lovisdotio/motion2code (MIT), NiazMorshed2007/reanimate (MIT), manuvegax/motionsmith (MIT), kiselas/every-frame-is-code (MIT), haidrrrry/claude-remotion-skill (MIT), 199-biotechnologies/motion-dev-animations-skill (MIT), h3nryprod01/design-taste (MIT), iart-ai/motion-skills (MIT).
- After Effects and Premiere craft in `after-effects-craft` and `product-video` draws on Adobe's documentation (Roto Brush, Advanced 3D, Essential Graphics, Lumetri) and common studio practice, written in our own words.
- Craft sources for the `human-touch` skill (After Effects and Premiere practice, Walter Murch, School of Motion and others) are listed in `skills/human-touch/references/sources.md`.
- The classic animation principles (Thomas and Johnston, *The Illusion of Life*) and Walter Murch's *In the Blink of an Eye*.

If you are an author listed here and want something changed, please open an issue.
