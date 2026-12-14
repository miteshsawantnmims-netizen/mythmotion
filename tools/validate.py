#!/usr/bin/env python3
"""Repository checks run by CI and before every release.

  python3 -I tools/validate.py

- every skills/*/SKILL.md has frontmatter with name (= folder name, kebab-case) and a description (<= 1024 chars)
- no two skills (ours or vendored) would install under the same name, except known, documented collisions
- every relative link and `references/...` / `scripts/...` path mentioned in our skills exists
- every Python script compiles, every shell script passes bash -n
- every vendored folder keeps a LICENSE file
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN_COLLISIONS = {"motion-director"}   # frankxai ships one too; install.sh skips theirs
errors = []
err = errors.append

def frontmatter(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m: return None, t
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1); fm[k.strip()] = v.strip().strip('"')
    return fm, t

ours = {}
for sk in sorted((ROOT / "skills").glob("*/SKILL.md")):
    folder = sk.parent.name; fm, text = frontmatter(sk)
    if fm is None: err(f"{sk}: no frontmatter"); continue
    if fm.get("name") != folder: err(f"{sk}: name '{fm.get('name')}' != folder '{folder}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder): err(f"{sk}: folder is not kebab-case")
    d = fm.get("description", "")
    if not d: err(f"{sk}: empty description")
    if len(d) > 1024: err(f"{sk}: description is {len(d)} chars (max 1024)")
    ours[folder] = sk
    for f in [sk] + list(sk.parent.glob("references/*.md")):
        body = f.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#\s]+)\)", body):
            if re.match(r"[a-z]+:", link): continue
            if not (f.parent / link).exists(): err(f"{f.relative_to(ROOT)}: broken link {link}")
        for path in set(re.findall(r"`((?:references|scripts)/[\w./-]+\.(?:md|py|sh|json))`", body)):
            base = sk.parent
            if not (base / path).exists(): err(f"{f.relative_to(ROOT)}: missing {path}")

seen = {}
for sk in (ROOT / "vendor").rglob("SKILL.md"):
    n = sk.parent.name
    if n in ours and n not in KNOWN_COLLISIONS: err(f"vendor skill '{n}' collides with ours: {sk}")
    if n in seen and n not in KNOWN_COLLISIONS: print(f"note: two vendored skills named '{n}' ({seen[n]} and {sk}); the later one wins")
    seen[n] = sk.relative_to(ROOT)

for v in sorted(p for p in (ROOT / "vendor").iterdir() if p.is_dir()):
    if not any(v.glob("LICENSE*")) and not any(v.glob("LICENCE*")): err(f"{v.relative_to(ROOT)}: no LICENSE file")

for py in list((ROOT / "skills").rglob("*.py")) + list((ROOT / "evals").glob("*.py")) + list((ROOT / "tools").glob("*.py")):
    try: compile(py.read_text(encoding="utf-8"), str(py), "exec")
    except SyntaxError as e: err(f"{py}: {e}")
for sh in [ROOT / "install.sh"] + list((ROOT / "skills").rglob("*.sh")) + list((ROOT / "evals").glob("*.sh")):
    r = subprocess.run(["bash", "-n", str(sh)], capture_output=True, text=True)
    if r.returncode: err(f"{sh}: {r.stderr.strip()}")

print(f"{len(ours)} skills, {len(seen)} vendored skills checked")
if errors:
    print("\n".join("ERROR " + e for e in errors)); sys.exit(1)
print("all checks passed")
