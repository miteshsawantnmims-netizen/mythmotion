# Typesetting for motion: type set by hand, not furnished by default

Most "designed-looking" AI motion fails in the same place: the main words are fine, but they are surrounded by
small text that nobody asked for, set in tracked monospace capitals in the corners. Timecodes, BPM counters,
coordinates, "01 / 03", meters, file names, grid lines. It reads as *interface*, not *design*, and every viewer
who has seen a few AI videos recognises it at once.

Title designers and lyric-video designers work the other way: every mark on the frame is the song, the title,
or part of the concept. This file is the rulebook for that.

## 1. The furniture audit (run it on every frame)

List every element on screen that is not the lyric, the line being spoken, or the title. For each one, answer:

1. **Is it true?** Real information the viewer needs (the song title on the first card, a source under a
   statistic, a speaker's name). Invented data (coordinates, distances, "signal 98%", fake timecodes) fails.
2. **Does the concept need it?** If the piece is literally a flight log, a coordinate can be the hero, set large
   and designed. As decoration in a corner, it fails.
3. **Can it be read on a phone?** Under about H/40 (27 px on 1080×1920) it is texture, not text. Texture made
   of letters looks like noise. Either make it readable or remove it.

Anything that fails one question is deleted, not toned down. Lowering the opacity of slop is still slop.

### Banned by default (the "tech HUD" kit)

Unless the brief is literally about that object, none of these appear:

- Corner labels: song title top-left, timecode top-right, "BPM / BAR" bottom-left, progress cells bottom-right.
- Running timecodes, frame counters, bar counters, "REC", "LIVE", version numbers.
- Coordinates, distances, altitudes, file names, IDs, serial numbers.
- "01 / 03" section counters and chapter ticks.
- Grid overlays, crosshairs, registration marks, rulers and tick marks used as decoration.
- Meters, waveforms and level bars that are not the subject of the piece.
- Small tracked monospace capitals as a "designer" signal. Monospace is for code and data that is the subject.

## 2. Hierarchy: three voices, big gaps between them

- **Hero:** the word that carries the line. Set it huge: 40 to 80% of frame width, so it is composed against
  the frame edges rather than floating in them.
- **Support:** the rest of the phrase, at a third to a fifth of the hero's size. Not half: halves look timid.
- **Whisper:** at most one quiet element (the second voice, a translation), still readable.

Keep the scale contrast between hero and support at 3:1 or more. Five sizes on one frame means there is no
hierarchy. Choose the hero word by meaning and by where the singer leans on it, not by length.

## 3. Set it by hand

- **Break lines by sense and breath**, not by box width. Read the line aloud. Never leave a one-letter word or a
  dangling article at a line end.
- **Shape the rag.** Ragged-left and ragged-right edges should make a deliberate silhouette, not a staircase.
- **Tighten display sizes** (−20 to −40/1000 em) and kern the pairs the eye catches at that size (AV, To, ry,
  Devanagari matra collisions). Never letter-space lowercase body text.
- **Hang punctuation** outside the measure at display sizes, so the left edge of the letters lines up.
- **Optical alignment:** round and pointed letters overshoot the edge slightly. Align by eye at hero sizes.
- **One family, plus one counterpart at most.** Use weight, width and scale for hierarchy. A second face (an
  italic serif, say) needs a reason: a second singer, a quoted voice, a translation.

### Devanagari and other connected scripts

- Never split Devanagari into letters: the headline (shirorekha) joins the word, and conjuncts must stay
  whole. Animate by word, akshara cluster or line.
- Give matras room: line height 1.25 to 1.4 for Devanagari, more than for Latin.
- Mixed scripts share a baseline relationship and an optical size. Match the x-height of Latin to the
  Devanagari body (the part under the headline), not to the full height with matras.

## 4. Translation and transliteration

If viewers need it, design it like subtitles from a good film distributor:

- Sentence case, the text face or the counterpart face, readable size (H/30 to H/24), one or two lines.
- One consistent position (bottom safe zone on 9:16), appearing with the line and leaving with it.
- Never tracked monospace capitals. Never a different position every scene.
- Or decide it is not needed: a lyric video for a Hindi audience usually does not need transliteration at all.

## 5. Ad-libs and second voices

Ad-libs are part of the typography, not a HUD notification. Set them near where they happen in the
composition, smaller and in a contrasting style (lighter weight, italic, a different angle), and let them
interact with the main line: tucked into a counter, under a descender, across a gap. They come and go with
the voice.

## 6. Texture that comes from making

Grain alone is not texture. Texture that reads as hand-made comes from a process:

- Ink spread and slight edge wobble on big type (a light displacement, under 1 px at 1080p).
- Print misregistration: the accent colour offset 1 to 3 px from the black.
- Letterpress bite, photocopy toner, risograph grain: a scanned texture used as a mask on the type.
- Cut paper or tape: type with a slight rotation (0.3 to 1.5°) and a soft shadow, as if placed.
- A hand-drawn mark that belongs to the concept: one underline, a circle around the hero word, a strike-through.

Use one texture process per piece and keep it consistent.

## 7. Compose each section like a poster

Lyric videos that work change the composition with the song's structure: the verse has one layout, the hook
another, the bridge breaks the system. Nothing persistent sits on top of every section. If you pause on any
frame, it should look like a finished poster.

## Where this comes from

The idea that every mark must come from the concept runs through title design: Saul Bass's title sequences,
Pablo Ferro's hand-lettered titles, Kyle Cooper's hand-made type for *Se7en*. Lyric videos have worked this
way since Prince's "Sign o' the Times" video (1987), which is nothing but typography set to the song.
Bob Dylan's cue cards in "Subterranean Homesick Blues" show the same thing done by hand. In each case the type
is the performance, and there is nothing in the corners.

## Layout grid and alignment

Text that floats is the most visible sign of an unmade frame. Before animating, draw the grid and put every block on it.

1. **Margins.** Title-safe margin 6–10% of the short side; in 9:16 also keep clear of the platform UI (top 12%, bottom 20%, right 14%).
2. **Columns.** 12 columns for 16:9, 6 for 9:16 and 4:5, with a gutter of 2% of the width. Every text block starts on a column line. Big type may *cross* the frame edge on purpose (run off), but it never stops just short of it.
3. **Align by ink, not by box.** Side bearings, highlight padding and italics push the visible letter off the line. Pull each block left by its first glyph's bearing (optical margin), and let highlight pills hang into the margin so the text inside them aligns.
4. **Nothing almost aligned.** Two edges 2–12 px apart at 1080p read as a mistake. Align them exactly or separate them clearly (at least one column).
5. **Move blocks as units.** If a headline drifts, its kicker, rule and attribution drift with it, or the alignment breaks during the hold.
6. **Centre means centre.** Centred type sits on the frame centre within 1 px, measured on ink.
7. **Baselines share a rhythm.** Space lines and blocks from a baseline unit (for example 8 px at 1080p) so the gaps repeat.

Check every piece with `motion-critic/scripts/align_check.py`. It measures the real ink on the rendered frames, skips text still in motion, and flags SAFE, GRID, NEAR and CENTRE problems. Canvas renderers expose `window.textBoxes()`.
