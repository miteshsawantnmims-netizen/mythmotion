# mythmotion: notes for coding agents

This repository is a library of agent skills for motion design, animation and video editing.

- Skills live in `skills/<name>/SKILL.md`. Start with `skills/motion-director/SKILL.md`:
  it runs the workflow (brief, concept, MOTION.md, storyboard, build, detailing, critique)
  and says which other skill to load at each step.
- To use the skills in another project, run `./install.sh codex project` there
  (or `cursor`, or no argument for Claude Code).
- Scripts run with `python3 -I path/to/script.py`; they need ffmpeg, numpy, and for
  rendering, playwright and pillow.
- Before committing changes to this repository, run `python3 tools/validate.py`.
- `vendor/` holds third-party skills under their own licences: do not edit them.
