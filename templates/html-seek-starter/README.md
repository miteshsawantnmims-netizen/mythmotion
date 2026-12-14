# Single-file seek(t) starter

One HTML file, no build, no dependencies. Every frame is a pure function of
`t`, so it renders exactly and the critic scripts can probe any moment.

- `window.seek(t)`, `window.DUR`, `window.ready` is the render contract.
- `?render` in the URL hides the HUD and stops the preview loop (`render_seek.py` adds it).
- Inside: the cubic-bezier curve set, a closed-form spring, seeded noise, a beat grid, grain on twos.

```bash
open index.html                                  # preview: space, ←/→, 0
python3 -I ../../skills/motion-critic/scripts/render_seek.py index.html out/v1 --dur 6 --subframes 6   # MP4 with motion blur
python3 -I ../../skills/motion-critic/scripts/render_seek.py index.html out/v1 --stills 0,1.2,2.4      # style frames
```

Good for logo stings, title cards, social loops and anything you want to hand to
a developer as a single file. Use Remotion for long or data-driven films and
HyperFrames when you want an editable Studio project.
