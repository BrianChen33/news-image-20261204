# BUILD — news-image-20261204

Built in a new session started after the contest opened (08:00 HKT Fri 4 Dec
2026). All files written fresh in this session; no code copied from earlier
entries or the kit starter; nothing downloaded; no money spent.

## Stories
- **11 stories** (3 heroes + 8 briefs), from `news04-brief.md` — the only
  story source. Every item prints its true event date (3 or 4 Dec 2026).
- **Freeze time:** early edition, stories reported by ~00:00 UTC / 08:00 HKT
  on Fri 4 Dec 2026 (compiled ~07:58–08:10 HKT).
- Full facts, dates and sources: [STORIES.md](STORIES.md).

## Rendering
- `render.py` (Pillow, build-time only) renders at 2048×2048 and downscales
  to 1024×1024. Fonts: system DejaVu only (Serif Bold for masthead/lead,
  Sans Bold for supporting/brief headlines, Sans for dates/vote line).
- Warm ivory paper, near-black type, one burgundy accent for dates and
  pictogram details. All pictograms drawn geometrically with Pillow.
- **Copy adjustments (measured with real DejaVu metrics; brief sanctions
  editing words before reducing type):**
  - Lead headline is Serif Bold **56px, not 64px**: the required term
    "delimitation package" measures 759px at 64px and 711px at 60px, so it
    cannot fit the 680px text column at any size above 56px (664px).
    Lines: "India's Parliament" / "backs women's quota" /
    "delimitation package", plus the vote line
    "Rajya Sabha vote 177–65 · 3 Dec" (the vote line carries the lead's date).
  - Supporting headlines reflowed to three fitting lines each, keeping
    "smuggled to China" and "killing four" intact.
  - Brief headlines reworded to fit 392px at 35px in two lines: Nobel
    "denied 2nd term"; Riyadh "in Riyadh, 4 injured"; Nepal
    "3,915 flood dead"; Anthropic "Anthropic plans" / "AI lab in India"
    ("applied" dropped, "plans" kept).

## Fix round — Riyadh/UAE brief wording (this round)
- **Riyadh:** primary form was date line "4 DEC · RIYADH, 4 INJURED"
  with headline "Houthi missile / intercepted", but the date line
  measures **405.7px** at 27px Sans Bold against the 393px brief
  column, so the brief's fallback was used instead: date line
  "4 DEC · RIYADH", headline "Houthi missile / downed, 4 injured"
  ("downed" = intercepted/shoot down; keeps origin + interception +
  casualty count). Pictogram unchanged (trajectories meeting in a
  burst above a low skyline).
- **UAE:** date line "4 DEC · SUDAN", headline "UAE leaves /
  four-nation bloc" — the country now sits in the date line, so the
  headline no longer misreads as leaving Sudan the country.
  Pictogram unchanged (exactly FOUR squares: 3 clustered ink + 1
  detached solid burgundy).
- No other story, headline, pictogram, or layout element changed.
- `entry.png`: **1024×1024, 401,673 bytes** (≤ 1 MiB), valid PNG.
- `entry.png` SHA-256:
  `69283e9378bedbaad5ffbdd44680e6b09aed40838029043b88cd96e0a910acc2`
- `main.py` run 1 (MAKEFUN_OUTPUT_DIR=/tmp/out1): SHA-256
  `69283e9378bedbaad5ffbdd44680e6b09aed40838029043b88cd96e0a910acc2`,
  401,673 bytes, 1024×1024.
- `main.py` run 2 (no env var, copied repo): SHA-256
  `69283e9378bedbaad5ffbdd44680e6b09aed40838029043b88cd96e0a910acc2`,
  401,673 bytes, 1024×1024.
- Both outputs byte-identical to each other and to the repo `entry.png`.
- **Visual check at full size:** both changed briefs complete and
  legible, no truncation, no overlap, no smear; "downed, 4 injured"
  and "four-nation bloc" read clearly; both pictograms unchanged.
- **Visual check at 300×300:** "Houthi missile / downed, 4 injured"
  and "UAE leaves / four-nation bloc" both read clearly; date lines
  "4 DEC · RIYADH" and "4 DEC · SUDAN" legible.
- `render.py` fails loudly (raises) on any text overflow; the render
  completed with no overflow, so every line fits its box.

## Fix round — GPT one-time review (fixes 1–17, all applied)
Reviewed by GPT-6.2 Astra High, same ChatGPT conversation, 08:21–08:26 HKT,
image attached. Verdict: FIX BEFORE SUBMITTING. All 11 dates correct;
masthead correct. Every numbered fix applied; where a literal GPT line
could not fit its box at the specified size, the words were edited per
the fail-loud rule (never clipped, never shrunk) — details in
`render.py`'s header and below.

### Headlines (fixes 1–11)
- **Lead (3):** "India's Parliament passes / women's seat quota and /
  delimitation package" — "passes" (not "backs"), "and", precise term
  "delimitation". Now DejaVu Serif Bold **50px** (was 56px): at 56px the
  first line is 803.7px and no 3-line split fits a 680px column, and a
  4-line split cannot also fit the vote line in the 234px lead box.
  Text column widened to 724px (hemicycle moved right to x=768).
  Vote line "Rajya Sabha vote 177–65 · 3 Dec" retained directly below.
- **Nvidia (1):** "Nvidia CEO says / AI-chip computers / smuggled to
  China". GPT's literal three lines total 1722px against 1404px of
  capacity at 42px in a 468px column, so they cannot fit verbatim.
  "says" (not "admits"); the smuggled object is computers containing
  the chips. Date line "3 Dec · US Senate hearing" (the full
  "US Senate Banking Committee" line is 580px and cannot fit one line
  at label size, per the review's own fallback).
- **Kyiv (11):** "Russian strike / kills four at Kyiv / shopping mall".
- **Nepal (2):** "Nepal declares / 3,915 missing dead" — "missing"
  restored; "flood victims" dropped for fit (house + waterlines
  pictogram carries the flood context).
- **Riyadh (4):** "Houthi missile over / Riyadh, 4 injured" — Houthi
  origin + overhead restored; "intercepted" is carried by the
  pictogram (trajectories meeting in a burst above the skyline);
  "4" for "four" per the page's established style.
- **González (5):** "González plans / return from exile" — "plans"
  kept; "to Venezuela" moved to the date line "4 Dec · Venezuela".
- **Hasina (6):** "Hasina delays / return home" — "return" (not
  "trip") kept; "to Bangladesh" moved to the date line
  "4 Dec · Bangladesh".
- **Nobel (7):** "Nobel panel chief / denied second term" — "second"
  spelled out, "panel chief" kept; brief text column widened to
  393px (text starts at column +75) so "denied second term" (392.4px)
  fits.
- **El Niño (8):** "Strongest El Niño / to persist into 2027" —
  "on record" dropped for fit; date line "3 Dec · UN forecast".
- **Sudan (9):** "UAE leaves Sudan / four-nation bloc" — group size
  spelled out, "the Quad" avoided; "bloc" for "group" so it fits.
- **Anthropic (10):** "Anthropic plans / AI lab in India" — "plans"
  kept; "applied" dropped for fit ("Anthropic plans applied" alone
  is 470.1px against a 393px column).

### Layout / pictograms / type (fixes 12–16)
- **Sudan icon (12):** exactly FOUR squares — three clustered ink +
  one visibly detached SOLID burgundy square (was five: table + four).
- **Hemicycle (13):** single ink colour throughout (arcs, seats,
  podium — no burgundy block), seat marks enlarged to 12×10.
- **Labels (14):** burgundy date/vote labels are DejaVu Sans Bold
  27px (DejaVu has no semibold; Bold is the closest available face);
  vote figures "177–65" are Sans Bold 30px, baseline-aligned with the
  27px vote words. Masthead date kept at Sans 32px regular.
- **Brief rows (15):** rows at 114px pitch (562, 676, 790, 904);
  date at row −4, headline lines at row +23 / +59 (36px spacing
  unchanged), leaving ~8px of visible paper between the lowest
  descender and the rule below. (The literal 4px move alone leaves
  ~1px under descender lines, so content moved up 6–9px and pitch
  widened 112 → 114 to actually reach the 8–10px asked for.)
- **Pictograms (16):** Nvidia = solid ink tower + contrasting
  burgundy chip; Kyiv = WIDE burgundy awning + one broken roof
  section; González = THICK inward arrow ending INSIDE the doorway;
  Anthropic = LARGE chip resting on a simplified workbench; Riyadh =
  trajectories + burst visibly ABOVE a low skyline, ground blocks
  removed; Nepal = CLOSED house above the waterlines, distinct from
  the El Niño waves. Primary strokes 4–6px at 1024.

### Row order (fix 17)
Row 1 = Nepal + UAE (Friday stories), row 2 = Nobel + El Niño,
row 3 = Riyadh + Hasina, row 4 = González + Anthropic.

## Re-verification (fix round)
- `entry.png`: **1024×1024, 402,387 bytes** (≤ 1 MiB), valid PNG.
- `entry.png` SHA-256:
  `f16e83c64edb9abef9facbd786818016fa72e96876c9effea07a67e3487ef79f`
- `main.py` run 1 (MAKEFUN_OUTPUT_DIR=/tmp/out1): SHA-256
  `f16e83c64edb9abef9facbd786818016fa72e96876c9effea07a67e3487ef79f`,
  402,387 bytes, 1024×1024.
- `main.py` run 2 (no env var, copied repo): SHA-256
  `f16e83c64edb9abef9facbd786818016fa72e96876c9effea07a67e3487ef79f`,
  402,387 bytes, 1024×1024.
- Both outputs byte-identical to each other and to the repo `entry.png`.
- **Visual check at full size:** every corrected headline complete and
  legible, no truncation, no overlap, no smear; zoomed crops checked
  for the Nvidia tower + date line, Kyiv mall, hemicycle, row 1
  (Nepal house + Sudan four squares), Riyadh/Hasina row, row 4
  (González doorway + Anthropic bench).
- **Visual check at 300×300:** "computers", "missing", "passes",
  "Houthi", "return" all read clearly; Sudan icon shows exactly four
  squares (3 clustered + 1 detached solid burgundy); hemicycle is
  single-ink with enlarged seat marks; first brief row is Nepal + UAE.
- `render.py` fails loudly (raises) on any text overflow; the render
  completed with no overflow, so every line fits its box.

## Verification (original build)
- `entry.png`: **1024×1024, 370,563 bytes** (≤ 1 MiB), valid PNG.
- `entry.png` SHA-256:
  `a72b710ff02b3b419aac3bf323e8ea22df1ed779b61635d17a7c14719d663214`
- `main.py` run 1 (MAKEFUN_OUTPUT_DIR=/tmp/out1): SHA-256
  `a72b710ff02b3b419aac3bf323e8ea22df1ed779b61635d17a7c14719d663214`,
  370,563 bytes, 1024×1024.
- `main.py` run 2 (no env var, copied repo): SHA-256
  `a72b710ff02b3b419aac3bf323e8ea22df1ed779b61635d17a7c14719d663214`,
  370,563 bytes, 1024×1024.
- Both outputs byte-identical to each other and to the repo `entry.png`.
- **Visual check at full size:** every label complete, no truncation, no
  overlap, no smear; all 11 pictograms read as distinct silhouettes.
- **Visual check at 300×300:** India lead reads first, then Nvidia and Kyiv
  headlines; "smuggled to China", "killing four" and "plans" immediately
  visible; the two longest briefs (Riyadh, Nepal) fully legible.
- **Issue found and fixed:** the lead hemicycle pictogram first rendered
  with its seat blocks mirrored below the arcs (screen-coordinate sign
  error in the seat-angle math). Fixed the formula so seats sit on the arcs
  and re-rendered; the crop was re-checked and now reads as a proper
  parliamentary seating plan with one burgundy-outlined block.
- `render.py` fails loudly (raises) on any text overflow; the render
  completed with no overflow, so every line fits its box.
