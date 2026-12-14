#!/usr/bin/env python3
"""Render an HTML page that exposes window.seek(t) (and optionally window.ready) to MP4.

  python3 -I render_seek.py page.html out/v1 --w 1920 --h 1080 --fps 30 --dur 6
  python3 -I render_seek.py page.html out/v1 --fps 30 --dur 6 --subframes 6 --shutter 0.5 --audio mix.wav
  python3 -I render_seek.py page.html out/v1 --stills 0.5,2,4.25        # style frames / probes only

Needs: pip install playwright numpy pillow; a Chromium (playwright install chromium, or --chrome /path/to/chrome); ffmpeg.
--subframes N --shutter S averages N samples spread over S of a frame interval (0.5 = 180-degree shutter motion blur).
"""
import argparse, functools, http.server, io, os, socketserver, subprocess, threading
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("page"); ap.add_argument("out")
ap.add_argument("--w", type=int, default=1920); ap.add_argument("--h", type=int, default=1080)
ap.add_argument("--fps", type=float, default=30); ap.add_argument("--dur", type=float, required=False)
ap.add_argument("--subframes", type=int, default=1); ap.add_argument("--shutter", type=float, default=0.5)
ap.add_argument("--scale", type=float, default=1.0, help="deviceScaleFactor (2 = supersampled)")
ap.add_argument("--audio"); ap.add_argument("--stills"); ap.add_argument("--chrome")
ap.add_argument("--crf", type=int, default=16); ap.add_argument("--webgl", action="store_true")
a = ap.parse_args()

page_path = Path(a.page).resolve(); out = Path(a.out); frames_dir = out / "frames"
frames_dir.mkdir(parents=True, exist_ok=True)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
handler = functools.partial(Quiet, directory=str(page_path.parent))
httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{httpd.server_address[1]}/{page_path.name}?render"  # pages stop their preview loop on ?render

args = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] if a.webgl else []
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=a.chrome, args=args) if a.chrome else p.chromium.launch(args=args)
    pg = browser.new_page(viewport={"width": a.w, "height": a.h}, device_scale_factor=a.scale)
    pg.goto(url)
    pg.wait_for_function("window.seek !== undefined && (window.ready === undefined || window.ready === true)", timeout=30000)
    pg.evaluate("document.fonts.ready.then(()=>{document.getAnimations().forEach(x=>x.pause())})")

    def shot(t):
        pg.evaluate("t => Promise.resolve(window.seek(t))", t)
        pg.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
        img = Image.open(io.BytesIO(pg.screenshot(type="png"))).convert("RGB")
        return img.resize((a.w, a.h), Image.LANCZOS) if a.scale != 1 else img

    if a.stills:
        for t in [float(x) for x in a.stills.split(",")]:
            shot(t).save(out / f"still_{t:07.3f}.png"); print("still", t)
        browser.close(); httpd.shutdown(); raise SystemExit(0)

    dur = a.dur or float(pg.evaluate("window.DUR || 0"))
    n = int(round(dur * a.fps))
    for i in range(n):
        t0 = i / a.fps
        if a.subframes <= 1:
            img = shot(t0)
        else:
            acc = None
            for k in range(a.subframes):
                t = t0 + (k / a.subframes - 0.5) * a.shutter / a.fps  # centred on the frame time
                arr = np.asarray(shot(max(0.0, t)), dtype=np.float32)
                acc = arr if acc is None else acc + arr
            img = Image.fromarray(np.clip(acc / a.subframes + 0.5, 0, 255).astype(np.uint8))
        img.save(frames_dir / f"f{i:05d}.png")
        if i % 30 == 0: print(f"frame {i}/{n}", flush=True)
    browser.close()
httpd.shutdown()

mp4 = out / "film.mp4"
cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", str(frames_dir / "f%05d.png")]
if a.audio: cmd += ["-i", a.audio]
cmd += ["-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-c:v", "libx264", "-crf", str(a.crf), "-preset", "slow", "-color_range", "tv", "-colorspace", "bt709",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"]
if a.audio: cmd += ["-c:a", "aac", "-b:a", "256k", "-shortest"]
subprocess.run(cmd + [str(mp4)], check=True)
got = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                      "stream=nb_read_frames", "-of", "csv=p=0", str(mp4)], capture_output=True, text=True).stdout.strip()
print(f"wrote {mp4} ({got} frames, expected {n})")
