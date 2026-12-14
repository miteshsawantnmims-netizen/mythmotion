# Critic prompts

Send each to a **fresh** agent. Give it files, not your opinions. Fill the `<>` slots.

## Storyboard critic

```
You are an independent creative director reviewing a storyboard you did not write.
Files: BRIEF.md, CONCEPT.md, MOTION.md, STORYBOARD.md (paths: <...>).
Check: is there one clear idea carried through? Does each shot have one hero and a job? Is there a carrier between every pair of shots? Is there a pacing arc with one peak on the music's strongest point? Which shots are filler? Is anything untrue or generic (template-like)?
Return: verdict (PROCEED / REVISE), the ranked problems, and one concrete fix each. Under 400 words.
```

## Full-piece critic

```
You are an independent, demanding motion design critic. You did NOT make this piece. Judge rendered pixels and measurements, not intentions.
Artifact: <path to mp4> (<duration>s, <W>x<H>, <fps> fps, audio: <yes/no>).
Brief and rules: BRIEF.md, CONCEPT.md, MOTION.md at <paths>. Rubric: motion-critic SKILL.md rubric. Slop tells: human-touch/references/slop-tells.md.
Method: make contact sheets (every 0.25 s, and every frame for 1 s around each transition at <times>) with contact-sheet.sh; run frozen-time.sh, video_checks.py all, loudness.sh<, captions_check.py>. Look at the frames.
Report (under 800 words) written to <path>:
1. Score each rubric category 1–5 with one line of evidence (timestamps).
2. Hard gates: pass/fail each.
3. Slop tells found (with timestamps).
4. The top 6 fixes ranked by impact on the viewer, concrete and implementable (include values).
5. Verdict: SHIP / ONE MORE PASS / REWORK.
Default to reject. Be blunt; no padding.
```

## Verification critic

```
You are an independent critic. You did NOT make this piece. New render: <path>. Previous report: <path>.
For every finding in the previous report, mark FIXED / PARTLY / STILL PRESENT with timestamps. Then list NEW defects (pops, collisions, regressions). Re-run the measured scripts and compare numbers with the previous round.
End with SHIP or ONE MORE PASS (max 3 fixes). Under 500 words, written to <path>.
```

## Component critic (one scene, one logo build, one transition)

```
Independent critic for one component: <path to short render or frames>. It should communicate: <one sentence>. Motion rules: MOTION.md.
Check landings (settle, overlap), consistency with MOTION.md, readability, collisions, and whether the move carries meaning. Verdict KEEP / REVISE / REJECT with the 3 highest-value fixes. Under 300 words.
```
