# TRMK Brand: Short Version

One-page working summary of the TRMK Brand Guide V2. The source of truth is `brand-guide.md`; if this file disagrees, the guide wins.

## Who TRMK is

TRMK (`trmk.de`, YouTube, talks, slides, web projects, agentic AI workflows) is the work of Tobias R.M.K. Meyer, who builds where bits meet biology and battery budgets. It is built on years of low-power embedded experience, from energy-harvesting devices and industrial sensors to autonomous forest bioacoustics. It documents how agentic AI changes real engineering, with every result checked against real hardware. No glossy marketing, just field and bench notes.

## Claim and tagline

- **Claim:** *Built on years of low-power embedded experience — creating new ideas from real-world constraints.*
- **Tagline:** *Low-power embedded craft. Turning constraints into ideas.*
- **Manifesto hook:** *Green CI pipelines don't measure watts.*

## Three pillars and ink colors

Every artifact uses exactly ONE pillar ink, plus aubergine on canvas. Never two.

| Pillar | Ink | Text on light |
| :--- | :--- | :--- |
| 01 Hardware & Power | Marigold `#FFB703` | `#8A5D00` |
| 02 Biodiversity & Edge ML | Emerald `#00A859` | n/a |
| 03 Agentic AI & Workflows | Cobalt `#0077E6` | `#0063C2` |

**Fixed color jobs** (a color is never decoration):
- Marigold = measurement (current, thermal, mass)
- Emerald = field / biology / status
- Cobalt = signal path / agent

Marigold on light is never text or a 1px line. Use `#FFB703` only as fills, bars, nodes, or on dark.

## Voice rules

- Process over polished illusion: show real iterations and failures.
- Biology meets bit-width: ecology terms sit beside hardware metrics (`kHz`, `INT8`, `mWh`, `SRAM`, `µA`).
- Measurement over opinion: back every claim with traces, logs, or numbers.
- English by default. Telemetry tags, pin labels and diagram keys are always English/Uppercase (`SLEEP_UA`, `CONF: 0.94`).
- Caps are rationed: monospace caps only for measured values, pin and net names (max 6 per artifact). Headers and captions are sentence case.

## Core typography

| Role | Font |
| :--- | :--- |
| Display | Sora 800, `-0.03em` |
| Body | IBM Plex Sans |
| Labels / numbers | Fira Code (tabular figures, ligatures) |
| The one handwritten note | Newsreader italic, 28-38px, never for UI |

Scale contrast is 10:1: the largest type is at least 10x the smallest.

## Warm neutrals and clay

- Canvas `#F3EEE4` (bone paper)
- Ink `#2A1F2D` (aubergine; dark plates use it too, soot not black)
- Secondary `#6B5F5A` (warm graphite)
- Inverted text `#EFE6D6`
- Clay `#B5653A` (`#E0976A` on dark): paper-only tone for the handwritten note, underlines, strike-throughs, stamps. Never data, not an ink.

## Token table

| Token | Value |
| :--- | :--- |
| surface.canvas | `#F3EEE4` |
| surface.inverted | `#2A1F2D` |
| surface.hairline | `rgba(42, 31, 45, 0.14)` |
| ink.primary | `#2A1F2D` |
| ink.secondary | `#6B5F5A` |
| ink.inverted | `#EFE6D6` |
| ink.inverted_secondary | `rgba(239, 230, 214, 0.68)` |
| paper_tone.clay | `#B5653A` / `#E0976A` on dark |
| signal.measure | `#FFB703` (text `#8A5D00`) |
| signal.field | `#00A859` |
| signal.agent | `#0077E6` (text `#0063C2`, on dark `#4DA6FF`) |
| grain | `feTurbulence` 0.8, 3 octaves; multiply 30% light, screen 10% dark |
| geometry | radius 0-2px, hairline 1px, module 24px, margin column `1fr / 3fr` |
| motion | `cubic-bezier(0.22, 1, 0.36, 1)`, UI 220ms, trace 1200ms |

The spectrum gradient (`#FFB703 -> #00A859 -> #0077E6`) is allowed only as a 2-3px rule or a real spectrogram scale.

## 5 quick do's

1. One pillar ink per artifact, in its fixed color job.
2. One dominant element fills the view; everything else is subordinate.
3. Structure with 1px hairlines, a module grid and whitespace. Build plates (`FIG. 3.2`, leader lines, caption with units), not cards.
4. Annotate with real numbers. Every number is measured, modeled from a cited datasheet value, or labelled illustrative/synthetic.
5. Add grain and exactly one clay handwritten note in Newsreader italic, rotated -3 deg, with a hand-drawn arrow or underline.

## Reject list

- Rounded containers (>4px radius), drop shadows, glow, glassmorphism, bordered pill badges, emoji as icons.
- Rainbow or multi-ink fills; pink, purple or cyan.
- Buzzwords ("Elevate", "Unleash", "Seamless", "Next-Gen", "Vibe-Coding").
- Flat fills, equal-weight N-up rows, stock or generated photos, interaction copy on static exports.

## Slop test (run before shipping)

1. Does it feel printed and handled (grain, warm paper, one handwritten note)?
2. Remove all lines and backgrounds. Does it still read as tiles? If yes, rebuild.
3. Count the inks. More than one pillar color? Rebuild.
4. Can you point to the one dominant element?
5. Does every plate have a figure number or a real measured value, and is nothing symmetric only because the template was?

(The guide lists six steps, 0-5. Step 5 here merges its last two.)
