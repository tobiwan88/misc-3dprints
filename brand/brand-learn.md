# Learning the TRMK Design System

A plain-English teaching guide to the TRMK Brand Guide V2: what each rule is, why it exists, and a small example of each. The source of truth is `brand-guide.md`; this file explains it and does not replace it.

## 0. The one idea behind everything

TRMK is about low-power embedded work, where every milliwatt, gram and byte costs something. The brand guide applies the same attitude to design: nothing is there unless it carries information. Most rules below are this one idea applied to a different part of the page.

The guide also changed approach in V2. The old guide was a list of "NO"s, and agents satisfied it by deleting borders while keeping the same card-shaped layout. V2 says what to build instead. Learn the "what to build" parts first; the reject list is short on purpose.

## 1. One ink per artifact

**The rule.** Each artifact (a slide, a poster, a thumbnail, a page) gets exactly one pillar ink, plus aubergine `#2A1F2D` on canvas `#F3EEE4`. The inks are Marigold `#FFB703`, Emerald `#00A859` and Cobalt `#0077E6`. Never two at once.

**Why.** Single-ink print is a real constraint, and it forces choices. With one color, the color means something: "this is the thing". With three colors on a page, nothing stands out and the page turns into a rainbow. The pillars map to topics (hardware, biology, agents), so the ink also tells the reader which part of TRMK they are looking at.

**Example.** A slide about sleep current uses Marigold only. If you want to also show a bird-detection result on the same slide, that is a second artifact, or it is set in aubergine, not in Emerald.

**Overprint.** Ink is layered with `mix-blend-mode: multiply`, and where it fits with a 1-3px registration offset, like a misregistered print.

## 2. Fixed color jobs: why measurement is the signal

**The rule.** Each color has one job and is never decoration:
- Marigold = measurement (current, thermal, mass)
- Emerald = field / biology / status
- Cobalt = signal path / agent

**Why.** TRMK's position is "measurement over opinion". The manifesto says untested AI promises and green CI checkmarks without a measurement don't count. So the first color of the system, Marigold, is given to the thing the brand trusts most: a measured value. When a reader sees Marigold, they learn to expect a number from a real instrument. If Marigold were also used for a button or a heading, that expectation would break.

**Example.** A PPK2 current trace is drawn in Marigold. A label saying "agent loop" next to it is not Marigold; it belongs to Cobalt's job, so it would only appear in a Cobalt artifact.

**Contrast detail.** Marigold on a light background is hard to read. Never use `#FFB703` as text or as a 1px line on canvas. Text uses `#8A5D00`. Use `#FFB703` for fills, bars and nodes, or on dark. Cobalt text on canvas is `#0063C2`; on dark, small labels use `#4DA6FF`.

## 3. Warm neutrals and clay

**The rule.** Canvas is `#F3EEE4` (bone paper), primary ink is `#2A1F2D`, secondary is `#6B5F5A` (warm graphite), and text on dark is `#EFE6D6`. Dark plates use `#2A1F2D`, which the guide calls soot, not black.

**Why.** The guide wants the work to feel cozy and never clinical. Pure white and pure black feel like a screen. Warm paper and soft dark feel like something printed and handled, which fits "field and bench notes".

**Clay.** `#B5653A` (`#E0976A` on dark) is a fourth, paper-only tone. It is for handwriting, underlines, strike-throughs and stamps. It is never data and does not count as an ink, so using it does not break the one-ink rule. Because its contrast is limited, it is for large handwritten notes only.

**The spectrum gradient.** `#FFB703 -> #00A859 -> #0077E6` is allowed only as a 2-3px rule and as a real spectrogram scale. Used as a fill or border it would be decoration, and it would show three inks at once.

## 4. Why grain and one handwritten note

**The rule.** Grain is required and flat fills are not allowed. Overlay an SVG `feTurbulence` filter (`baseFrequency .8`, 3 octaves): `multiply` at 30% on light, `screen` at 10% on dark. Every artifact also gets exactly one handwritten-feeling note, set in Newsreader italic at 28-38px, clay-colored, rotated -3 deg, with a hand-drawn arrow or underline (`feDisplacementMap` scale 3).

**Why.** The rest of the system is precise: grids, hairlines, tabular numbers. Without anything human, that precision reads as a template. Grain makes the surface feel like paper, and one note in a person's voice shows that someone looked at the result. It must be exactly one: a second note turns it into a style, and the first one stops standing out.

**Example.** On a plate showing a sleep-current trace, the note reads "measured, not assumed." with an arrow to the flat part of the trace. The guide's own examples are "ouch.", "this is the whole trick" and "measured, not assumed."

**Related.** Print imperfection: silkscreen strokes get 1-2px displacement jitter. Newsreader is for this note only, never for UI. Static exports carry no interaction copy such as "HOVER TO SCRUB".

## 5. Why plates instead of cards

**The rule.** Every figure is a plate: a `FIG. 3.2` number, leader lines to named parts, a caption with units, and a margin column (`1fr / 3fr`) for metadata, footnotes and running heads. Structure comes from 1px hairlines, a visible module grid (24px) and whitespace. Content is never wrapped in a surface that differs from its background.

**Why.** A card is a container that says "this is a thing" without saying what. A plate is a figure from a lab notebook or datasheet: it has a number you can cite, parts you can point to, and units. It tells the reader where to look and what the numbers mean. Cards are also what every template and every AI-generated page already looks like, so they make TRMK look generic.

**Example.** Instead of a rounded box titled "Power" containing a big number, set the board image or trace across the page with "FIG. 2.1" in the corner, a leader line from the trace to a label `SLEEP_UA`, and a caption such as "Sleep current, measured, in µA" (use your own real value).

**The no-cards check.** No equal-weight N-up rows: three or four same-size items side by side are cards without borders. Make one value large and set the others as inline text or a single mono readout line. Radius stays at 0-2px.

## 6. Why the 10:1 type scale

**The rule.** The largest type on a page is at least 10x the smallest. Display is Sora 800 at `-0.03em`, body is IBM Plex Sans, labels and numbers are Fira Code with tabular figures. One display element may bleed off an edge.

**Why.** With no boxes, hierarchy has to come from somewhere, and size is the most honest tool. A big contrast means the reader knows the order in one glance, and it also gives one dominant element, which the composition rules require. Fira Code's tabular figures keep columns of numbers aligned, which matters when numbers are the content.

**Example.** A 10px footnote means the headline should be at least 100px. The guide's Monumental Metric slide goes further, with a giant number of 200-250px (for example `103 °C -> 70 °C`) beside a real board plate and the assumptions written underneath.

## 7. Composition: one dominant element, asymmetry, data as the image

- **One dominant element.** One headline, number, trace or plate fills the view. Everything else is subordinate.
- **Asymmetry on a named grid.** Anchor to one edge and leave the opposite side empty. Break the grid exactly once with one off-axis element. Symmetry is allowed only if it is a decision, not because the template was symmetric.
- **Data is the image.** Spectrograms, PPK2 traces and logic-analyzer captures, dithered or halftoned from real recordings, are the illustration. Do not invent landscapes.
- **Annotate with real numbers.** Captions carry measured values, timestamps, coordinates and component designators. If a label could be removed without losing information, remove it.

**Why.** These make the page readable (one thing first) and make the illustration true (it is the data). **Example:** a cover with a free Sora 800 headline on the left, one labelled spectrogram plate bleeding off the right edge, a `Fig.` caption, and one handwritten note.

## 8. Motifs and photography

Pick one motif per artifact and ration it:
- PCB silkscreen: designators (`U1`, `TP4`, `R12`), net names (`VBAT`, `SLEEP_UA`), pin-1 dot, fiducials, revision marks, 45 degree mitered traces. Marigold silkscreen on aubergine is the signature plate.
- Field-notebook plate: hairline frame ticks, figure numbers, leader lines, margin notes, inline sparklines.
- Single-ink print: one ink, overprint, slight misregistration, halftone or dither from real data.
- Thermal-paper / label-tape: a narrow Fira Code strip with a real readout, used where a container would otherwise appear.

Photos are your own only: hard crops, duotone (aubergine plus one ink), and a caption with the measurement. If no photo exists, use a flat `#2A1F2D` plate or a data image. No stock or generated photos.

**Why.** One motif keeps the page coherent. Own photos and real data keep it true. Always embed the real SVG brand marks from `trmk-brand-kit/` and never recreate them with CSS shapes.

## 9. Voice and caps

The voice is process over polished illusion, biology next to bit-width, and measurement over opinion. Show real iterations and failures. The default language is English, and body copy may switch to German when needed.

Caps are rationed to measured values, pin names and net names, at most 6 per artifact. Headers, captions and footers are sentence case, so write "Iteration 1", not `ITER_01`. **Why:** too many caps turns every label into shouting and hides the few that are real identifiers.

## 10. Why data honesty

**The rule.** Every number on an artifact is one of three things: measured, modeled from a cited datasheet value, or labelled illustrative/synthetic. Never leave it ambiguous. Hardware facts come from the real project, and `presentation/board/NOTES.md` must be checked before claiming anything about a board. Placeholder coordinates, node names and sleep currents must not sit next to a real board or photo.

**Why.** The whole brand sells "measurement over opinion". One invented number next to a real board makes every real number doubtful, and a reader cannot tell which is which. The label is cheap, and the loss of trust is not.

**Example.** A plate shows a stock-looking board with the caption "Sleep current 2 µA". If that value was not measured on that board, either replace it with a measured one, cite the datasheet, or write "illustrative" and remove the real board.

## 11. Motion

Motion is data: scrubbing, a trace drawing in, a time axis. Easing is `cubic-bezier(0.22, 1, 0.36, 1)`, UI is 220ms and trace draw-in is 1200ms. No ease-in-out, spring or bounce, and no decorative motion. **Why:** movement that is not information is noise.

## 12. The reject list and the slop test

Reject: rounded containers (>4px radius), drop shadows, glow, glassmorphism, bordered pill badges, emoji as icons; rainbow or multi-ink fills; pink, purple or cyan; and buzzwords ("Elevate", "Unleash", "Seamless", "Next-Gen", "Vibe-Coding").

Run the slop test before shipping:
0. Does it feel printed and handled (grain, warm paper, one handwritten note)? If it looks like a screen, rebuild.
1. Remove all lines and backgrounds. Does the layout still read as tiles? If yes, rebuild.
2. Count the inks. More than one pillar color: rebuild.
3. Point to the one dominant element. If you cannot, rebuild.
4. Is there a figure number or a real measured value on every plate? If not, add it.
5. Is anything symmetric only because the template was? Offset it.

## 13. Presentations and thumbnails, briefly

- Slides: plates not cards, one idea per slide (25 words or fewer), one ink per slide, and never more than 2 light slides in a row (alternate light editorial, dark plate, own photo when available).
- Five archetypes: Cover, Monumental Metric, Live Scope / Real Trace, Silkscreen System Trace, Asymmetric Split (~62 / 38).
- Thumbnails: own real photo, a neutral directional scrim, a free Sora 800 headline with no box, and honest Fira Code telemetry. Keep the bottom-right `260×84px` clear for the YouTube duration badge.

## Try it: one plate for a measured value

Goal: make a single static plate (SVG or HTML) for one real measurement you have. If you have no real measurement, label the number as illustrative and do not put it next to a board or photo.

1. **Pick the pillar.** A current, thermal or mass value is Marigold. Biology or status is Emerald. A signal path or agent is Cobalt. Use only that ink.
2. **Set the ground.** Canvas `#F3EEE4`, text `#2A1F2D`. Use `#8A5D00` for Marigold text on this canvas.
3. **Make one dominant element.** The number, in Sora 800 at `-0.03em`, at least 10x your smallest text, bled off one edge if you like.
4. **Build the plate.** Add `FIG. 1.1`, a 1px hairline frame, a leader line to a named part (for example `U1` or a net name), and a caption with the value, unit and how it was measured. Put metadata in a `1fr / 3fr` margin column.
5. **Add the hand.** One note in Newsreader italic, 28-38px, clay `#B5653A`, rotated -3 deg, with an arrow or underline. Keep it short, in your own words.
6. **Add grain.** `feTurbulence` at `baseFrequency .8`, 3 octaves, `multiply` at 30%.
7. **Run the slop test.** Check each of the six questions. Fix anything that fails, then check the number against the data honesty rule: measured, cited, or labelled illustrative.

You are done when someone can tell what was measured, with what unit, and how, in under five seconds.
