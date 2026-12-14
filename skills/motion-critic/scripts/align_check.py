#!/usr/bin/env python3
"""Alignment check: is every piece of text placed on purpose?

Opens a seek(t) page, steps through it, and measures the box of every settled text block,
with the left edge measured on the rendered frame itself: the first column of real ink
(side bearings and padding ignored), which is how a designer aligns by eye. Flags:
  SAFE    text outside the safe area (default 6% of the short side, plus platform UI
          zones for 9:16 when --vertical-ui is set)
  GRID    a left edge, right edge or centre that sits on no column line of the grid
          and lines up with no other text in the piece ("floating")
  NEAR    two edges 2-12 px apart at 1080p (almost aligned reads as a mistake)
  CENTRE  something meant to be centred that is off the frame centre by 3-20 px

  python3 -I align_check.py page.html --w 1080 --h 1920 --cols 6 --every 0.25
  python3 -I align_check.py http://localhost:8000/ --w 1920 --h 1080 --cols 12 --gutter 0.02

Words animating in (opacity < 0.95, blurred, or moving more than 1.5 px in the next 0.1 s) are skipped; only settled text is judged.
Canvas renderers: expose window.textBoxes() returning the settled text boxes of the current
frame in CSS pixels (measure with ctx.measureText: actualBoundingBoxLeft/Right/Ascent/Descent).
Pages that need setup before seek(t): pass --init 'init()' (any JS expression, awaited).
Exit code 1 if anything is flagged.
"""
import argparse, functools, http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("page"); ap.add_argument("--w", type=int, default=1920); ap.add_argument("--h", type=int, default=1080)
ap.add_argument("--every", type=float, default=0.25); ap.add_argument("--dur", type=float)
ap.add_argument("--cols", type=int, default=12); ap.add_argument("--margin", type=float, default=0.06)
ap.add_argument("--gutter", type=float, default=0.02, help="gutter as a fraction of width")
ap.add_argument("--tol", type=float, default=3.0, help="px at 1080 short side that still counts as aligned")
ap.add_argument("--vertical-ui", action="store_true", help="9:16: keep clear of the platform UI (top 12%%, bottom 20%%, right 14%%)")
ap.add_argument("--query", default=""); ap.add_argument("--init", help="JS to run (awaited) before seeking"); ap.add_argument("--chrome"); ap.add_argument("--json"); ap.add_argument("--no-pixels", dest="pixels", action="store_false", help="trust font metrics instead of measuring ink in the rendered frame")
a = ap.parse_args()

k = min(a.w, a.h) / 1080
tol, near_max = a.tol * k, 12 * k
m = a.margin * min(a.w, a.h)
safe = [m, m, a.w - m, a.h - m]
if a.vertical_ui:
    safe = [max(safe[0], 0.06 * a.w), max(safe[1], 0.12 * a.h), min(safe[2], 0.86 * a.w), min(safe[3], 0.80 * a.h)]
col_w = (a.w - 2 * m - (a.cols - 1) * a.gutter * a.w) / a.cols
lines = sorted({m + i * (col_w + a.gutter * a.w) for i in range(a.cols)} | {m + i * (col_w + a.gutter * a.w) + col_w for i in range(a.cols)} | {a.w / 2})

url = a.page
httpd = None
if not url.startswith("http"):
    root = os.path.dirname(os.path.abspath(url))
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    H.log_message = lambda *x: None
    httpd = socketserver.TCPServer(("127.0.0.1", 0), H)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{httpd.server_address[1]}/{os.path.basename(a.page)}"
url += ("&" if "?" in url else "?") + "render" + (("&" + a.query) if a.query else "")

JS = """() => {
  const out = [], W = innerWidth, H = innerHeight;
  // Canvas or WebGL renderers: record each drawn text box in window.textBoxes() -> [{text,l,t,r,b,centred}]
  if (typeof window.textBoxes === 'function') return window.textBoxes();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const groups = new Map();
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.textContent.trim()) continue;
    let el = n.parentElement, op = 1, blur = false, hidden = false;
    for (let e = el; e && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e);
      op *= parseFloat(cs.opacity); if (cs.visibility === 'hidden' || cs.display === 'none') hidden = true;
      if (cs.filter && cs.filter.includes('blur(') && !/blur\\(0(px)?\\)/.test(cs.filter)) blur = true;
    }
    if (hidden || op < 0.95 || blur) continue;
    // group by the nearest block-level ancestor: that is the "text block" a designer aligns
    let blk = el; while (blk && blk !== document.body && getComputedStyle(blk).display.startsWith('inline')) blk = blk.parentElement;
    const r = document.createRange(); r.selectNodeContents(n);
    for (const b of r.getClientRects()) {
      if (b.width < 1 || b.height < 1) continue;
      if (b.right < 0 || b.left > W || b.bottom < 0 || b.top > H) continue;
      const g = groups.get(blk) || {l: 1e9, t: 1e9, r: -1e9, b: -1e9, text: ''};
      // ink edge: remove the first glyph's side bearing, scaled to the element's on-screen size
      let inkL = b.left;
      if (!g.first) {
        const cs = getComputedStyle(n.parentElement), ctx = (window.__alignCtx ||= document.createElement('canvas').getContext('2d'));
        ctx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; ctx.letterSpacing = cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing;
        const txt = n.textContent.trimStart(), m1 = ctx.measureText(txt[0] || 'H'), mw = ctx.measureText(txt).width;
        const k = mw > 0 ? b.width / mw : 1;
        inkL = b.left - m1.actualBoundingBoxLeft * k;
        g.first = true;
      }
      g.l = Math.min(g.l, inkL); g.t = Math.min(g.t, b.top); g.r = Math.max(g.r, b.right); g.b = Math.max(g.b, b.bottom);
      g.text = (g.text + ' ' + n.textContent.trim()).trim().slice(0, 40);
      g.centred = getComputedStyle(blk).textAlign === 'center';
      groups.set(blk, g);
    }
  }
  for (const g of groups.values()) out.push(g);
  return out;
}"""

flags, boxes_all = [], []
with sync_playwright() as p:
    kw = {"executable_path": a.chrome} if a.chrome else {}
    try:
        b = p.chromium.launch(**kw)
    except Exception:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    pg = b.new_page(viewport={"width": a.w, "height": a.h})
    pg.goto(url)
    if a.init: pg.evaluate(f"async () => {{ await ({a.init}); }}")
    pg.wait_for_function("window.ready === true || window.seek !== undefined", timeout=20000)
    dur = a.dur or pg.evaluate("window.DUR || 10")
    t = 0.0
    while t <= dur + 1e-6:
        pg.evaluate(f"window.seek({t + 0.1})"); later = {g["text"]: g for g in pg.evaluate(JS)}
        pg.evaluate(f"window.seek({t})")
        shot = None
        for g in pg.evaluate(JS):
            h = later.get(g["text"])
            if not h or abs(h["l"] - g["l"]) > 1.5 * k or abs(h["t"] - g["t"]) > 1.5 * k: continue   # still moving: not settled
            if a.pixels:
                # measure the real ink from the rendered frame: first column inside the box that differs from the background
                if shot is None:
                    import io
                    from PIL import Image
                    import numpy as np
                    shot = np.asarray(Image.open(io.BytesIO(pg.screenshot(type="png"))).convert("L")).astype(int)
                t0, b0 = max(0, int(g["t"])), min(a.h, int(g["b"]))
                x0, x1 = max(0, int(g["l"] - 24 * k)), min(a.w, int(g["r"]))
                if b0 - t0 > 2 and x1 - x0 > 2:
                    band = shot[t0:b0, x0:x1]
                    bg = np.median(band[:, :3]) if x0 < g["l"] - 3 else np.median(shot[t0:b0, max(0, x0 - 6):x0 + 1])
                    cols = np.where((np.abs(band - bg) > 56).sum(axis=0) >= 2)[0]
                    if len(cols): g["l"] = float(x0 + cols[0])
            g["time"] = round(t, 2); boxes_all.append(g)
        t += a.every
    b.close()
if httpd: httpd.shutdown()

# shared edges across the whole piece count as a grid too (a consistent margin is alignment)
from collections import Counter
edges = Counter(round(g["l"] / tol) for g in boxes_all)
shared = {e for e, c in edges.items() if c >= 2}

seen = set()
def flag(kind, g, msg):
    key = (kind, g["text"], round(g["l"]), round(g["t"]))
    if key in seen: return
    seen.add(key); flags.append({"kind": kind, "t": g["time"], "text": g["text"], "msg": msg})

for g in boxes_all:
    if g["l"] < safe[0] - 0.5 or g["t"] < safe[1] - 0.5 or g["r"] > safe[2] + 0.5 or g["b"] > safe[3] + 0.5:
        # deliberately oversized type that runs off frame is allowed: it must cross the frame edge, not stop near it
        crosses = g["l"] < 0 or g["r"] > a.w or g["t"] < 0 or g["b"] > a.h
        if not crosses:
            flag("SAFE", g, f"box {g['l']:.0f},{g['t']:.0f}-{g['r']:.0f},{g['b']:.0f} leaves the safe area {[round(v) for v in safe]}")
    cx = (g["l"] + g["r"]) / 2
    if g.get("centred"):
        d = abs(cx - a.w / 2)
        if tol < d < 20 * k: flag("CENTRE", g, f"centre is {d:.1f}px off the frame centre")
        continue
    on_line = min(abs(g["l"] - L) for L in lines) <= tol or min(abs(g["r"] - L) for L in lines) <= tol
    on_shared = round(g["l"] / tol) in shared
    if not on_line and not on_shared and g["l"] > 0:
        nl = min(lines, key=lambda L: abs(g["l"] - L))
        flag("GRID", g, f"left edge {g['l']:.0f}px is on no column (nearest {nl:.0f}px) and lines up with nothing else")
    for h in boxes_all:
        if h is g or h["time"] != g["time"]: continue
        d = abs(g["l"] - h["l"])
        if tol < d <= near_max:
            flag("NEAR", g, f"left edge {d:.1f}px from '{h['text'][:20]}' (align them or separate them clearly)")

print(f"{len(boxes_all)} settled text boxes checked | grid {a.cols} cols, margin {m:.0f}px, tolerance {tol:.1f}px")
for f in flags:
    print(f"{f['t']:6.2f}s  {f['kind']:<6} '{f['text']}': {f['msg']}")
print("ALIGNMENT:", "PASS" if not flags else f"FAIL ({len(flags)} issues)")
if a.json: json.dump(flags, open(a.json, "w"), ensure_ascii=False, indent=1)
sys.exit(0 if not flags else 1)
