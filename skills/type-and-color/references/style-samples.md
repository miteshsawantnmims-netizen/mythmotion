# Style samples: three of the 22

The full library has 22 styles studied from real title sequences, music videos and editors' moves. Each one has working code, a frame-by-frame breakdown, After Effects steps and a rendered preview. The previews are in the public gallery (`docs/styles/`, live on the project's GitHub Pages). These three recipes are free. The other 19 come with mythmotion Pro.

To use the code, give it a stage page with the helpers it calls: `el(css, html, parent)` creates an absolutely positioned div, `U` is min(W, H) / 1080, and `tw / E / clamp / lerp / hash / F / bez` are the easing and noise helpers (copy them from `organic-motion/references/curves-and-springs.md`, or write your own). `seek(t)` calls the returned function.

## `mask-rise`: line rises out of its own mask
**Reference:** the line-by-line type reveals in Apple product keynotes. [MacMost: cinematic text reveal](https://macmost.com/cinematic-text-reveal-with-mac-keynote.html)
**What makes it:** each line rises from an invisible slot with a touch of blur and tracking closing. The accent line warms to colour a beat later. It's very calm and very expensive-feeling.
**Breakdown:** lines staggered 120 ms · 0.9 s on (0.2, 0.8, 0.2, 1) · from 110% below the slot · blur 8 → 0 · tracking −0.02 → −0.045 em · accent colour fades in at 1.6 s.
**AE:** per line: text + rectangle track matte (Alpha) · Position Y keys with that bezier · Fast Box Blur keyed 8 → 0 · Tracking animator −20 → −45.


```js
S["mask-rise"] = { dur: 3, bg: "#f5f5f2", build: ({ el, U }) => {
    const lines = ["The fastest", "thing we've", "ever made."];
    const rows = lines.map((l, i) => { const m = el({ left: 260 * U + "px", top: (260 + i * 180) * U + "px", height: 176 * U + "px", overflow: "hidden" });
      const s = el({ position: "relative", font: `700 ${160 * U}px/1.1 "Inter Display"`, color: i === 2 ? "#0b0b0c" : "#0b0b0c", letterSpacing: "-0.045em" }, l, m); return s; });
    return (t) => rows.forEach((r, i) => { const p = tw(t, 0.25 + i * 0.12, 0.9, bez(0.2, 0.8, 0.2, 1));
      r.style.transform = `translateY(${(1 - p) * 110}%)`; r.style.filter = `blur(${(1 - p) * 8 * U}px)`;
      r.style.letterSpacing = lerp(-0.02, -0.045, p) + "em";
      r.style.color = i === 2 ? `rgb(${lerp(11, 0, p)},${lerp(11, 113, tw(t, 1.6, 0.6))},${lerp(12, 227, tw(t, 1.6, 0.6))})` : "#0b0b0c"; }); } };
```

## `condensed-slam`: ultra-condensed lines slam in
**Reference:** sports and music posters set in ultra-condensed faces like Druk (Berton Hasebe, Commercial Type, first for Bloomberg Businessweek). [Creative Boom on Druk](https://www.creativeboom.com/the-edit/15-typefaces-designers-cant-stop-using-or-admiring-in-2026/)
**What makes it:** words hit like kicks: hard cut on, a 2-frame overshoot, and a 2-frame frame shake. Then nothing moves.
**Breakdown:** lines on the beats (0.4, 0.9, 1.4 s) · scale 1.06 → 1.03 → 1.0 over 2 frames, origin left · frame shake ±8 px on those 2 frames only · the last word in the accent colour.
**AE:** hold keys for opacity · Scale with 2-frame keys · adjustment layer Transform Position `posterizeTime(24); wiggle(24, 8)` on the hit frames only. Swap Anton for Druk Condensed if licensed.


```js
S["condensed-slam"] = { dur: 3, bg: "#e9e4d8", build: ({ el, U }) => {
    const words = ["NO", "DAYS", "OFF"];
    const rows = words.map((w, i) => el({ left: 120 * U + "px", top: (90 + i * 300) * U + "px", font: `400 ${330 * U}px/0.9 Anton`, color: i === 2 ? "#e2362b" : "#121212", letterSpacing: "-0.005em" }, w));
    const hits = [0.4, 0.9, 1.4];
    return (t) => { let shake = 0;
      rows.forEach((r, i) => { const on = t >= hits[i], k = (t - hits[i]) * 24;
        r.style.opacity = on ? 1 : 0; r.style.transform = `scale(${on && k < 2 ? 1.06 - 0.03 * k : 1})`; r.style.transformOrigin = "0 50%";
        if (on && k < 2) shake = 1; });
      document.getElementById("stage").style.translate = shake ? `${(hash(F(t)) - 0.5) * 16 * U}px ${(hash(F(t) + 3) - 0.5) * 12 * U}px` : "0 0";
    }; } };
```

## `whip-pan`: swish push between scenes
**Reference:** the in-camera whip (swish) pan, recreated in post. [No Film School: how to do a whip pan](https://nofilmschool.com/how-to-do-a-whip-pan) · [ProVideo Coalition: whip pans in AE and Premiere](https://www.provideocoalition.com/whip-swish-pans-in-after-effects-premiere/)
**What makes it:** both scenes move together and blur peaks at the moment of change, so the eye never sees a cut.
**Breakdown:** 0.7 s ease in-out centred on the cut · blur follows velocity (sin curve), peak 40 px · scene A exits as B enters at exactly one frame-width apart.
**AE:** precompose A + B side by side in one wide comp · Position keyed across, Easy Ease with 80% influence · Directional Blur (90°) keyed to peak at the midpoint, or enable motion blur with Shutter Angle 360 · Premiere: Transform effect, uncheck "Use composition's shutter angle", Shutter Angle 360.


```js
S["whip-pan"] = { dur: 2.5, bg: "#111", build: ({ el, U, W }) => {
    const A = el({ left: 0, top: 0, width: W + "px", height: "100%", background: "#e8e1d3" }), B = el({ left: 0, top: 0, width: W + "px", height: "100%", background: "#1f3a5f" });
    el({ left: 220 * U + "px", top: 400 * U + "px", font: `400 ${220 * U}px/1 Anton`, color: "#1b1b1b" }, "BEFORE", A);
    el({ left: 220 * U + "px", top: 400 * U + "px", font: `italic 400 ${220 * U}px/1 "Instrument Serif"`, color: "#f3efe6" }, "after", B);
    return (t) => { const c = 1.2, p = tw(t, c - 0.35, 0.7, E.inOut);   // ease in to the cut, ease out after it
      const v = Math.sin(Math.PI * clamp((t - (c - 0.35)) / 0.7));       // velocity, peaks on the cut frame
      A.style.transform = `translateX(${-p * W}px)`; B.style.transform = `translateX(${(1 - p) * W}px)`;
      A.style.opacity = 1; B.style.opacity = 1;
      const blur = `blur(${v * 40 * U}px)`; A.style.filter = B.style.filter = blur;  // directional in AE (Directional Blur 90°); CSS blur is the cheap stand-in
    }; } };
```
