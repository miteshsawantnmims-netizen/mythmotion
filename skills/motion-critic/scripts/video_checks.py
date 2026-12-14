#!/usr/bin/env python3
"""Measured checks on a rendered video. Requires ffmpeg/ffprobe and numpy.

  python3 -I video_checks.py flash film.mp4      # WCAG 2.3.1-style general and red flash check (approximation)
  python3 -I video_checks.py pops film.mp4       # one-frame jumps (frame-difference spikes); real cuts show too
  python3 -I video_checks.py loop film.mp4       # seamless-loop seam: last frame -> first frame vs typical step
  python3 -I video_checks.py all film.mp4       # flash + pops (run loop separately, only for loops)

The flash check is an engineering approximation of WCAG 2.3.1 (three flashes in any one second;
general flash = opposing relative-luminance changes >= 10% where the darker state is below 0.80,
over >= 25% of the frame; red flash = transitions into/out of saturated red over >= 25%).
It is a screening tool, not a certified PSE test (use Harding FPA or similar for broadcast).
"""
import json, subprocess, sys
import numpy as np

W, H = 160, 90

def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=r_frame_rate", "-of", "json", path], capture_output=True, text=True, check=True)
    num, den = json.loads(out.stdout)["streams"][0]["r_frame_rate"].split("/")
    return float(num) / float(den)

def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    size = W * H * 3
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255.0
    p.wait()

def rel_lum(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]

def is_red(rgb):
    s = rgb.sum(-1) + 1e-6
    return (rgb[..., 0] / s >= 0.8) & (rgb[..., 0] > 0.3)

def flash(path):
    fps = probe(path); prev_l = prev_r = None; gen, red = [], []
    for i, fr in enumerate(frames(path)):
        l, r = rel_lum(fr), is_red(fr)
        if prev_l is not None:
            d = l - prev_l
            mask = (np.abs(d) >= 0.1) & (np.minimum(l, prev_l) < 0.8)
            if mask.mean() >= 0.25:
                gen.append((i / fps, np.sign(d[mask].mean())))
            if (r ^ prev_r).mean() >= 0.25:
                red.append((i / fps, 1 if r.mean() > prev_r.mean() else -1))
        prev_l, prev_r = l, r
    ok = True
    for name, tr in (("general", gen), ("red", red)):
        worst, at = 0, None
        for j, (t, _) in enumerate(tr):
            win = [s for (u, s) in tr[j:] if u < t + 1.0]
            flips = sum(1 for a, b in zip(win, win[1:]) if a != b)  # opposing pairs
            flashes = (flips + 1) // 2 if len(win) > 1 else 0
            if flashes > worst:
                worst, at = flashes, t
        status = "FAIL" if worst > 3 else "ok"
        ok &= worst <= 3
        print(f"{name} flash: max {worst} flashes in 1 s" + (f" (from {at:.2f}s)" if at is not None else "") + f"  [{status}]")
    return ok

def diffs(path):
    fps = probe(path); prev = None; d = []; first = second = last = before_last = None
    for i, fr in enumerate(frames(path)):
        g = fr.mean(-1)
        if i == 0: first = g
        if i == 1: second = g
        if prev is not None: d.append(np.abs(g - prev).mean())
        before_last, last, prev = prev, g, g
    return fps, np.array(d), first, second, last, before_last

def pops(path):
    fps, d, *_ = diffs(path); found = 0
    for i in range(len(d)):
        lo, hi = max(0, i - 5), min(len(d), i + 6)
        nb = np.delete(d[lo:hi], i - lo)
        base = np.median(nb) if len(nb) else 0
        if d[i] > 0.02 and d[i] > 3 * max(base, 0.002):
            found += 1
            print(f"spike at {(i + 1) / fps:.2f}s (frame {i + 1}): diff {d[i]:.3f} vs local {base:.3f}")
    print(f"{found} spikes. Intentional hard cuts appear here too; anything else is a pop to inspect.")
    return True

def loop(path):
    fps, d, first, second, last, before_last = diffs(path)
    seam = np.abs(first - last).mean()
    typical = np.median(d[-10:]) if len(d) else 0
    v_in, v_out = np.abs(last - before_last).mean(), np.abs(second - first).mean()
    ratio = seam / max(typical, 1e-4)
    print(f"seam diff {seam:.4f}, typical step near end {typical:.4f}, ratio {ratio:.2f}")
    print(f"step into seam {v_in:.4f} vs step out of frame 0 {v_out:.4f} (velocity match)")
    ok = ratio < 2.0 and abs(v_in - v_out) < max(0.5 * max(v_in, v_out), 0.003)
    print("loop seam: " + ("ok" if ok else "VISIBLE (match position and velocity at the seam; last frame should be the frame before frame 0)"))
    return ok

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    cmd, path = sys.argv[1], sys.argv[2]
    fns = {"flash": flash, "pops": pops, "loop": loop}
    results = [fns[c](path) for c in ((["flash", "pops"]) if cmd == "all" else [cmd])]
    sys.exit(0 if all(results) else 1)
