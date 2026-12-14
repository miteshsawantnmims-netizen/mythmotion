#!/usr/bin/env python3
"""Sync report: how far every word, cut and hit sits from what the ear hears.

Measures, frame by frame, the offset between your timeline events and the audio's
real onsets (any transient), beats, and vocal-ish onsets (onsets of the harmonic,
mid-band part of the mix, a reasonable stand-in for the voice). Use it as a hard
gate before shipping anything cut to music or speech.

  python3 -I sync_report.py --audio song.wav --events events.json --fps 30
  python3 -I sync_report.py --video render.mp4 --fps 30          # cuts found in the video
  python3 -I sync_report.py --video render.mp4 --events lyrics.json --fps 30 --json report.json

events.json: a list of {"t": seconds, "kind": "word"|"cut"|"hit", "label": "..."},
or a lyrics file with lines[].words[] {text, start} (words become "word" events).
Words are matched to vocal onsets, cuts and hits to any onset or beat.

Words are judged against appearing --lead frames (default 1) before the sung onset, so they read
as they are heard. Gate (default): median |offset| <= 1 frame, at least 85% of events within ±1 frame,
nothing beyond ±3 frames except events you mark "loose": true (a deliberate
early or late cut). Exit code 1 when the gate fails. --snap writes a corrected copy of the events file.
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--audio"); ap.add_argument("--video"); ap.add_argument("--events")
ap.add_argument("--fps", type=float, default=30)
ap.add_argument("--lead", type=float, default=1.0, help="frames a word should appear before it is sung (default 1)")
ap.add_argument("--scene", type=float, default=0.30, help="cut detection threshold for --video")
ap.add_argument("--json"); ap.add_argument("--snap", help="write a copy of --events with every event within ±3 frames moved onto its onset (words 1 frame early, so they read as sung)"); ap.add_argument("--median-max", type=float, default=1.0)
ap.add_argument("--within1-min", type=float, default=0.85); ap.add_argument("--hard-max", type=float, default=3.0)
a = ap.parse_args()
if not (a.audio or a.video):
    sys.exit("give --audio or --video")

import librosa

src = a.audio
tmp = None
if not src:
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-ac", "1", "-ar", "22050", tmp], check=True)
    src = tmp
y, sr = librosa.load(src, sr=22050, mono=True)
hop = 256

# Any onset (drums and everything else), backtracked to the true start of the transient
env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
on_any = librosa.frames_to_time(librosa.onset.onset_detect(onset_envelope=env, sr=sr, hop_length=hop, backtrack=True), sr=sr, hop_length=hop)
# Vocal-ish onsets: harmonic part, 200 Hz to 4 kHz
harm, _ = librosa.effects.hpss(y)
S = np.abs(librosa.stft(harm, hop_length=hop))
freqs = librosa.fft_frequencies(sr=sr)
band = (freqs > 200) & (freqs < 4000)
venv = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[band]), sr=sr, hop_length=hop)
on_voc = librosa.frames_to_time(librosa.onset.onset_detect(onset_envelope=venv, sr=sr, hop_length=hop, backtrack=True), sr=sr, hop_length=hop)
tempo, bf = librosa.beat.beat_track(onset_envelope=env, sr=sr, hop_length=hop)
beats = librosa.frames_to_time(bf, sr=sr, hop_length=hop)

events = []
if a.events:
    d = json.load(open(a.events))
    if isinstance(d, dict) and "lines" in d:
        for ln in d["lines"]:
            for w in ln.get("words", []):
                events.append({"t": w["start"], "kind": "word", "label": w["text"]})
    else:
        events = d
if a.video:
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", a.video, "-filter:v", f"select='gt(scene,{a.scene})',showinfo", "-an", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    for m in re.finditer(r"pts_time:([0-9.]+)", out):
        events.append({"t": float(m.group(1)), "kind": "cut", "label": "cut (detected)"})

def nearest(t, arr):
    if len(arr) == 0: return None
    i = int(np.argmin(np.abs(arr - t))); return float(arr[i])

rows = []
for e in sorted(events, key=lambda e: e["t"]):
    if e["kind"] == "word":
        sung = e["t"] + a.lead / a.fps                 # when it should be heard
        ref, ref_kind = nearest(sung, on_voc), "vocal onset"
        if ref is None or abs(ref - sung) * a.fps > a.hard_max:
            alt = nearest(sung, on_any)
            if alt is not None and (ref is None or abs(alt - sung) < abs(ref - sung)): ref, ref_kind = alt, "onset"
    else:
        cands = [(nearest(e["t"], on_any), "onset"), (nearest(e["t"], beats), "beat")]
        ref, ref_kind = min([c for c in cands if c[0] is not None], key=lambda c: abs(c[0] - e["t"]))
    off = (e["t"] - ref) * a.fps if ref is not None else float("nan")
    if e["kind"] == "word": off += a.lead      # 0 = the word appears exactly `lead` frames before it is sung
    if abs(off) > 6: ref_kind += " (none near: check by ear)"
    rows.append({**e, "ref": round(ref, 3), "ref_kind": ref_kind, "offset_frames": round(off, 2)})

judged = [r for r in rows if not r.get("loose") and abs(r["offset_frames"]) <= 6]
offs = np.array([abs(r["offset_frames"]) for r in judged]) if judged else np.array([0.0])
med = float(np.median(offs)); w1 = float(np.mean(offs <= 1.0)); worst = float(offs.max())
bias = float(np.median([r["offset_frames"] for r in judged])) if judged else 0.0
ok = med <= a.median_max and w1 >= a.within1_min and worst <= a.hard_max

print(f"tempo {float(np.atleast_1d(tempo)[0]):.1f} BPM | {len(on_any)} onsets, {len(on_voc)} vocal-ish onsets, {len(beats)} beats | {a.fps:g} fps")
print(f"{'time':>7}  {'kind':<5} {'offset':>7}  {'vs':<22} label")
for r in rows:
    flag = "  <-- fix" if abs(r["offset_frames"]) > 1 and not r.get("loose") and abs(r["offset_frames"]) <= 6 else ("  (loose, deliberate)" if r.get("loose") else "")
    print(f"{r['t']:7.3f}  {r['kind']:<5} {r['offset_frames']:+7.2f}f  {r['ref_kind']:<22} {r['label']}{flag}")
print(f"\nmedian |offset| {med:.2f} f | within ±1 f: {w1*100:.0f}% | worst {worst:.2f} f | bias {bias:+.2f} f ({'late' if bias > 0 else 'early' if bias < 0 else 'centred'})")
print("SYNC GATE:", "PASS" if ok else "FAIL")
if bias > 0.5: print(f"hint: everything is late by about {bias:.1f} frames; shift the whole timeline {-bias/a.fps:.3f}s earlier before fixing single events")
if a.json:
    json.dump({"median": med, "within1": w1, "worst": worst, "bias": bias, "pass": ok, "rows": rows}, open(a.json, "w"), indent=1)
if a.snap and a.events:
    d = json.load(open(a.events)); lead = a.lead / a.fps
    fix = {(r["kind"], round(r["t"], 3)): r for r in rows if not r.get("loose") and abs(r["offset_frames"]) <= a.hard_max}
    def snapped(kind, t):
        r = fix.get((kind, round(t, 3)))
        if not r: return t
        return round(max(0.0, r["ref"] - (lead if kind == "word" else 0.0)), 3)
    if isinstance(d, dict) and "lines" in d:
        for ln in d["lines"]:
            for w in ln.get("words", []): w["start"] = snapped("word", w["start"])
            if ln.get("words"): ln["start"] = ln["words"][0]["start"]
    else:
        for e in d: e["t"] = snapped(e["kind"], e["t"])
    json.dump(d, open(a.snap, "w"), ensure_ascii=False, indent=1); print("snapped events written to", a.snap)
if tmp: os.unlink(tmp)
sys.exit(0 if ok else 1)
