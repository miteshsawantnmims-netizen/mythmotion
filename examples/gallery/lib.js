// Shared helpers for the before/after gallery. Every scene is a pure function of t.
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, p) => a + (b - a) * p;
function bezier(x1, y1, x2, y2) {
  const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx, cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
  const X = t => ((ax * t + bx) * t + cx) * t, Y = t => ((ay * t + by) * t + cy) * t, dX = t => (3 * ax * t + 2 * bx) * t + cx;
  return x => { let t = x; for (let i = 0; i < 6; i++) { const d = dX(t); if (Math.abs(d) < 1e-6) break; t -= (X(t) - x) / d; } return Y(clamp(t)); };
}
const E = { out: bezier(0.16, 1, 0.3, 1), inOut: bezier(0.65, 0, 0.35, 1), in: bezier(0.55, 0, 1, 0.45),
            lin: x => x, backOut: x => 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2) };
function spring(t, k = 170, c = 26) { if (t <= 0) return 0; const w0 = Math.sqrt(k), z = c / (2 * w0);
  if (z < 1) { const wd = w0 * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); }
  return 1 - Math.exp(-w0 * t) * (1 + w0 * t); }
const tw = (t, s, d, e = E.out) => e(clamp((t - s) / d));
function hash(n) { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); }
function noise1(seed, t) { const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f); return lerp(hash(seed * 1000 + i), hash(seed * 1000 + i + 1), u) * 2 - 1; }
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
function css(el, o) { if (!el) return; const { x = 0, y = 0, s = 1, sx = s, sy = s, r = 0, o: op = 1 } = o;
  el.style.transform = `translate(${x}px,${y}px) rotate(${r}deg) scale(${sx},${sy})`; el.style.opacity = op; }
// Frame: two 960x1080 panels with labels, preview loop, ?render support.
function setupGallery(DUR, seekA, seekB) {
  window.DUR = DUR;
  const A = $("#A"), B = $("#B");
  window.seek = t => { seekA(t, A); seekB(t, B); $("#clock").textContent = t.toFixed(2) + "s"; };
  const q = new URLSearchParams(location.search), render = q.has("render");
  const fit = () => { const s = render ? 1 : Math.min(innerWidth / 1920, innerHeight / 1080); $("#stage").style.transform = `scale(${s})`; };
  addEventListener("resize", fit); fit();
  let cur = 0, t0 = performance.now(), playing = !render;
  addEventListener("keydown", e => { if (e.code === "Space") { playing = !playing; t0 = performance.now() - cur * 1000; } });
  const tick = now => { if (playing) { cur = ((now - t0) / 1000) % DUR; window.seek(cur); } requestAnimationFrame(tick); };
  window.seek(0); window.ready = true; if (!render) requestAnimationFrame(tick);
}
