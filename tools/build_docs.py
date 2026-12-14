#!/usr/bin/env python3
"""Build docs/index.html (the GitHub Pages site) from the skills' frontmatter.

  python3 -I tools/build_docs.py
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "miteshsawantnmims-netizen/mythmotion"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"
GH = f"https://github.com/{REPO}"
ORDER = ["motion-director", "art-direction", "organic-motion", "human-touch", "edit-craft", "type-and-color",
         "scene-continuity", "motion-presets", "motion-engines", "motion-critic", "motion-accessibility",
         "after-effects-craft", "product-video", "lyric-sync", "audio-reactive", "data-motion",
         "shaders-and-3d", "character-animation", "format-reflow", "motion-handoff"]

skills = {}
for p in (ROOT / "skills").glob("*/SKILL.md"):
    m = re.search(r"^description:\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
    d = m.group(1).strip().strip('"') if m else ""
    d = d.split(". ")[0].rstrip(".")
    if len(d) > 150: d = d[:150].rsplit(" ", 1)[0].rstrip(",;:-") + "…"
    skills[p.parent.name] = d if d.endswith("…") else d + "."
names = [n for n in ORDER if n in skills] + sorted(set(skills) - set(ORDER))
cards = "\n".join(
    f'<a class="card" href="{GH}/tree/main/skills/{n}"><b>{n}</b><span>{html.escape(skills[n])}</span></a>' for n in names)
gallery = [("logo-sting", "Logo sting"), ("product-launch", "Product launch"), ("explainer", "Explainer"),
           ("social-reel", "Social reel 9:16"), ("lyric-video", "Lyric video")]
gal = "\n".join(f'<figure><img loading="lazy" src="{RAW}/examples/gallery/{g}.gif" alt="{t}: generic vs directed"><figcaption>{t}</figcaption></figure>' for g, t in gallery)

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>mythmotion: a motion studio in a skill kit</title>
<meta name="description" content="Agent skills that make Claude Code, Cursor and Codex work like a motion designer and editor with taste.">
<style>
:root{{--ink:#14110f;--paper:#efe9df;--accent:#d9482b;--muted:#8a8178;--line:#2a2521}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--ink);color:var(--paper);font:17px/1.55 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}}
a{{color:inherit}}main{{max-width:1120px;margin:0 auto;padding:0 28px}}
header{{padding:96px 0 56px}}.kicker{{font:700 13px/1 ui-monospace,Menlo,monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--accent)}}
h1{{font-size:clamp(48px,8vw,104px);line-height:.92;letter-spacing:-.045em;margin:18px 0 22px;font-weight:900}}
h1 em{{font-style:normal;color:var(--accent)}}.lede{{max-width:640px;color:#cfc6bb;font-size:20px}}
pre{{background:#0c0a09;border:1px solid var(--line);border-radius:10px;padding:16px 18px;overflow:auto;font:14px/1.6 ui-monospace,Menlo,monospace;color:#e7dfd4}}
.cta{{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}}.btn{{display:inline-block;padding:12px 18px;border-radius:999px;background:var(--paper);color:var(--ink);text-decoration:none;font-weight:700}}
.btn.ghost{{background:transparent;color:var(--paper);border:1px solid #4a423b}}
h2{{font-size:32px;letter-spacing:-.02em;margin:72px 0 8px}}.sub{{color:var(--muted);margin:0 0 24px}}
.gallery{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:18px}}
figure{{margin:0}}figure img{{width:100%;border-radius:8px;display:block;border:1px solid var(--line)}}figcaption{{font-size:14px;color:var(--muted);margin-top:8px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}}
.card{{display:block;padding:18px;border:1px solid var(--line);border-radius:10px;text-decoration:none;transition:border-color .2s}}
.card:hover{{border-color:var(--accent)}}.card b{{display:block;font:700 15px ui-monospace,Menlo,monospace;color:var(--paper);margin-bottom:6px}}.card span{{font-size:14.5px;color:#b8afa4}}
ol.steps{{padding-left:20px;max-width:720px}}ol.steps li{{margin:6px 0}}
footer{{margin:96px 0 48px;color:var(--muted);font-size:14px;border-top:1px solid var(--line);padding-top:24px}}
@media (prefers-reduced-motion:reduce){{.card{{transition:none}}}}
</style></head><body><main>
<header><div class="kicker">mythmotion · open source · MIT</div>
<h1>Motion that doesn't look <em>generated.</em></h1>
<p class="lede">Free agent skills that make Claude Code, Cursor and Codex work like a motion designer and editor: feeling first, a written motion language, organic physics, editing craft, an anti-AI-slop detailing pass, and a critic that judges real rendered frames.</p>
<div class="cta"><a class="btn" href="{GH}">Get the free kit on GitHub</a><a class="btn ghost" href="https://gumroad.com/l/mythmotion-pro?code=LAUNCH15">mythmotion Pro: ₹399 for the first 15</a></div>
</header>
<pre>curl -fsSL {RAW}/install.sh | bash               # Claude Code
curl -fsSL {RAW}/install.sh | bash -s -- cursor  # Cursor
curl -fsSL {RAW}/install.sh | bash -s -- codex   # Codex</pre>
<h2>Generic vs directed</h2><p class="sub">Same brief. Left: an agent on autopilot. Right: the same agent with mythmotion.</p>
<div class="gallery">{gal}</div>
<h2>How it works</h2><p class="sub">The order working studios use, taught to an agent.</p>
<ol class="steps"><li>Decide what it should <b>feel</b> like before any keyframe.</li><li>Write the <b>rules</b>: a MOTION.md with curves, timings and a never list.</li><li>Make it <b>physical</b>: weight, overlap, settle, texture, a camera with mass.</li><li>Design <b>time</b>: rhythm, cuts on the beat or on action, holds long enough to read.</li><li><b>Carry</b> something across every cut.</li><li>Do the <b>detailing pass</b> working editors do in After Effects and Premiere.</li><li><b>Critique the render</b>, not the code, and fix the biggest gap first.</li></ol>
<h2>The free skills</h2><p class="sub">Start with motion-director. mythmotion Pro adds 16 more skills, 12 templates, 20 transitions, LUTs, sound effects and After Effects rigs.</p>
<div class="grid">{cards}</div>
<h2>Works with your tools</h2>
<p class="sub">Remotion, HyperFrames, GSAP, CSS, Lottie and After Effects expressions. Hands off to After Effects (.jsx), Premiere and Resolve (XML, EDL). Times lyrics to the audio, word by word.</p>
<footer>MIT licence. Vendored companion skills keep their own licences: see <a href="{GH}/blob/main/CREDITS.md">CREDITS.md</a>.</footer>
</main></body></html>
"""
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs" / "index.html").write_text(page, encoding="utf-8")
(ROOT / "docs" / ".nojekyll").write_text("")
print(f"wrote docs/index.html ({len(names)} skills)")
