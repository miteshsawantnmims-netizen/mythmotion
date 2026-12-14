#!/usr/bin/env python3
"""Check SRT or VTT captions against readability rules.

  python3 -I captions_check.py captions.srt [--cps 17] [--chars 42] [--lines 2] [--min 1.0] [--max 7.0] [--fps 30]

Defaults follow common broadcast practice: <= 17 characters/second (use --cps 20 for fast social),
<= 42 characters per line (32-37 for 9:16 or large type), <= 2 lines, 1-7 s on screen,
and at least a 2-frame gap between consecutive cues. Exits 1 if any cue fails.
"""
import argparse, re, sys

def ts(s):
    s = s.strip().replace(",", ".")
    parts = s.split(":")
    if len(parts) == 2: parts = ["0"] + parts
    h, m, sec = parts
    return int(h) * 3600 + int(m) * 60 + float(sec)

def parse(text):
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r", "").strip()):
        lines = [l for l in block.split("\n") if l.strip()]
        for i, l in enumerate(lines):
            if "-->" in l:
                a, b = l.split("-->")
                body = [re.sub(r"<[^>]+>", "", x) for x in lines[i + 1:]]
                cues.append((ts(a), ts(b.split()[0]), body))
                break
    return cues

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--cps", type=float, default=17); ap.add_argument("--chars", type=int, default=42)
    ap.add_argument("--lines", type=int, default=2); ap.add_argument("--min", type=float, default=1.0)
    ap.add_argument("--max", type=float, default=7.0); ap.add_argument("--fps", type=float, default=30)
    a = ap.parse_args()
    cues = parse(open(a.file, encoding="utf-8").read()); bad = 0
    for n, (s, e, body) in enumerate(cues, 1):
        dur = e - s; chars = sum(len(l) for l in body); probs = []
        if dur <= 0: probs.append("end before start")
        elif chars / dur > a.cps: probs.append(f"{chars / dur:.1f} cps > {a.cps}")
        if dur < a.min: probs.append(f"{dur:.2f}s < {a.min}s")
        if dur > a.max: probs.append(f"{dur:.2f}s > {a.max}s")
        if len(body) > a.lines: probs.append(f"{len(body)} lines")
        long = [l for l in body if len(l) > a.chars]
        if long: probs.append(f"line over {a.chars} chars")
        if n < len(cues):
            gap = cues[n][0] - e
            if gap < 0: probs.append("overlaps next cue")
            elif 0 < gap < 2 / a.fps: probs.append("gap under 2 frames (flicker)")
        if probs:
            bad += 1; print(f"cue {n} [{s:.2f}-{e:.2f}] {' / '.join(body)[:60]!r}: " + "; ".join(probs))
    print(f"{len(cues)} cues, {bad} with problems")
    sys.exit(1 if bad else 0)

main()
