# Fonts working motion designers actually use (and the ones that read as AI)

People spot AI-made video partly by the fonts, because generators reach for the same handful of free defaults. Pick from what studios and type-led designers actually set. Check the licence for every face before you render; this file says where each comes from, not what you are allowed to do in your case.

## Faces that now read as "default" when used as the hero

These aren't bad fonts. They're the first thing a generator or template reaches for, so as the **display** face they make a piece look unmade. Use them for small support text only, or not at all.

Poppins, Montserrat, Raleway, Open Sans, Roboto, Lato, Inter (fine for UI and captions; generic as a hero), Space Grotesk, Playfair Display, Bebas Neue and Oswald as the default "impact" face, Lobster, Pacifico, any "futuristic" Orbitron-style face, and tracked-out monospace caps used as decoration.

Test: if the brief could swap your font for one of these and nobody would notice, the type isn't doing any work.

## What studios set (commercial, licence per use)

Usage counts are from MaxiBestOf's index of design-led sites. Creative Boom lists the faces designers name for 2026.

| Face | Foundry | Character | Where it shines in motion |
|---|---|---|---|
| Neue Haas Grotesk / Helvetica Now | Linotype / Monotype | the real neo-grotesk, tight and confident | product films, titles, Swiss-style kinetic type |
| Suisse Int'l | Swiss Typefaces | crisp, slightly technical grotesk | tech launches, fashion |
| GT America | Grilli Type | American gothic plus European grotesk, many widths | sports, editorial, width-animated headlines |
| ABC Diatype, ABC Favorit, Monument Grotesk | Dinamo | contemporary grotesks with character | studio reels, culture, music |
| Söhne | Klim | Akzidenz memory, very refined | premium brand films |
| PP Neue Montreal, PP Editorial New, PP Monument Extended | Pangram Pangram | neutral grotesk, sharp editorial serif, very wide display | the current studio look: big serif italics, extended caps |
| Druk (and Druk Wide) | Commercial Type | ultra-condensed, ultra-heavy display | music, sport, posters, lyric hits |
| Aeonik | CoType | geometric-grotesk hybrid | SaaS and fintech brands |
| Canela | Commercial Type | soft, high-contrast serif | luxury, beauty, film titles |
| Founders Grotesk, Graphik | Klim / Commercial Type | sober grotesks | editorial, documentary |
| Roobert | Displaay | friendly geometric grotesk | apps, product |
| TWK Lausanne | Weltkern | neutral grotesk with tension | design-led brands |

How to get them: buy a desktop licence from the foundry, which covers rendering into video on most foundry EULAs (check each). Web embedding is separate. Many foundries sell trial versions for pitches. **Pangram Pangram's free downloads are for personal use only, so any commercial job needs a paid licence.**

## Free faces that read as designed, not default

**Fontshare (Indian Type Foundry), free for commercial use.** You can't redistribute or modify them, so download each one from fontshare.com and don't bundle them in a repo. Pro-grade picks: Satoshi, General Sans, Switzer, Cabinet Grotesk, Clash Display, Clash Grotesk, Panchang (wide), Tanker (condensed display), Boska and Gambarino (serifs), Zodiak, Sentient, Erode, Chillax, Bespoke Serif.

**Velvetyne (mostly SIL OFL), from the experimental-type scene:** Karrik, Ortica, Basteleur, Outward, Compagnon, Terminal Grotesque, Sporting Grotesque. Use them for music, art and festival work.

**Collletttivo (OFL):** Mazius Display, Ronzino, Testo. Editorial character.

**Google Fonts, the less-tired picks (OFL):** Anton (condensed hits), Archivo and Archivo Black (width axis 62–125), Bricolage Grotesque (optical sizes), Instrument Sans and Instrument Serif, Fraunces (wonk axis), Big Shoulders Display, Familjen Grotesk, Hanken Grotesk, Schibsted Grotesk, Young Serif, Gloock, DM Serif Display. Nohemi (Rajesh Rajput) is free for commercial use via its own licence.

**Devanagari.** Use display faces with real character, not system Noto Black.
- Free (OFL): Teko, Khand, Rajdhani, Hind (all ITF); Anek Devanagari, Mukta, Baloo 2 (Ek Type); Rozha One (ITF); Yatra One (Catherine Leigh Schmidt); Tiro Devanagari Hindi (Tiro Typeworks); Martel (Dan Reynolds).
- Commercial: ITF's Kohinoor Devanagari, Ek Type's custom work, and Mota Italic's library for film-poster energy.
- Real lettering beats all of them for a hero title: scan a brush or marker word and vectorise it.

## Rules for picking

1. **One hero face with a point of view, one quiet support face,** plus a script face for the second language. That's three at most.
2. **Prefer a family with widths or a variable axis.** Width and weight animation is a studio signature, and fake scaling isn't.
3. **Kern and track by hand at hero sizes** (see `typesetting-for-motion.md`). An expensive face set badly still looks like AI.
4. **Write the licence route in MOTION.md** for every face: OFL, Fontshare, or "client owns a desktop licence from <foundry>".
5. **If you can't license the studio face,** match its *construction* from the free list (neo-grotesk: Switzer or Hanken Grotesk; ultra-condensed: Anton or Tanker; editorial serif: Gambarino, Instrument Serif or Young Serif; extended: Panchang or Archivo at wdth 125). Never use a "free download" copy of a commercial face.

Sources: MaxiBestOf "most used typefaces"; Creative Boom "15 typefaces designers can't stop using in 2026"; LicenseOrg Fontshare licence summary; Indian Type Foundry "Introducing Fontshare"; Velvetyne, Collletttivo and Pangram Pangram licence pages; Google Fonts specimens.
