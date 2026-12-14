# Contributing to mythmotion

Thanks for helping agents make motion that doesn't look generated.

## The most useful contributions

1. **Before/after pairs.** The same brief done on autopilot and done with direction,
   as one HTML file with `window.seek(t)` in `examples/gallery/`, plus a row in its
   README that names each decision. Copy an existing pair to start.
2. **Measurable rules.** A rule needs a number or a yes/no test ("holds ≥ 0.3 s per
   word plus 0.5 s", "no more than 3 flashes in any second"). Taste without a test
   goes in a reference file as an example, not as a rule.
3. **Craft from working editors and animators**, written in your own words with the
   source linked in `skills/human-touch/references/sources.md`.
4. **Eval reports.** Run `evals/run_eval.sh` and open a PR with your `REPORT.md`.

## Rules for skills

- One folder per skill under `skills/`, with `SKILL.md` (frontmatter `name` equal to
  the folder name, and a `description` that says *when* to use it, under 1024 characters).
- Keep `SKILL.md` short and route to `references/` for depth. Scripts go in `scripts/`
  and must run with `python3 -I` (no imports from the current folder).
- Everything rendered must be deterministic: no timers, no `Date.now()`, no unseeded randomness.

## Licensing

- Original work is MIT.
- Only copy third-party material with a licence that allows it (MIT, Apache-2.0,
  BSD, CC0, CC-BY). Copy it unmodified into `vendor/<owner>-<repo>/` with its LICENSE,
  and add a row with the commit hash to `CREDITS.md`.
- No licence means no copying: describe the idea in your own words and credit it.

## Before you open a PR

```bash
python3 tools/validate.py        # frontmatter, links, script syntax, licences
```

CI runs the same checks plus a render smoke test of the HTML starter.
