#!/usr/bin/env python3
"""Beat grid in frames, rounded cumulatively (no drift).

  python3 -I beat_grid.py --bpm 112 --fps 30 --offset 0.42 --beats 64 [--every 4]
  python3 -I beat_grid.py --audio track.wav --fps 30      # detect with librosa if installed
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--bpm", type=float); ap.add_argument("--fps", type=float, default=30)
ap.add_argument("--offset", type=float, default=0.0, help="seconds to beat 1")
ap.add_argument("--beats", type=int, default=32); ap.add_argument("--every", type=int, default=1)
ap.add_argument("--audio")
a = ap.parse_args()

if a.audio:
    import librosa
    y, sr = librosa.load(a.audio)
    tempo, fr = librosa.beat.beat_track(y=y, sr=sr)
    times = librosa.frames_to_time(fr, sr=sr)
    print(f"detected BPM {float(tempo):.2f}; first beat {times[0]:.3f}s (verify by ear)")
    print([round(t * a.fps) for t in times][::a.every])
else:
    fpb = a.fps * 60 / a.bpm
    print(f"{fpb:.3f} frames per beat, bar = {4 * fpb:.2f} frames")
    for n in range(0, a.beats, a.every):
        f = round(a.offset * a.fps + n * fpb)
        bar, beat = divmod(n, 4)
        print(f"bar {bar + 1} beat {beat + 1}: frame {f}  ({f / a.fps:.3f}s)")
