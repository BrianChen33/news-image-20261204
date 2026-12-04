#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261204.

Build-time only; the graded entrypoint is main.py (stdlib only).
Renders at 2048x2048 and downscales to 1024x1024.

Layout (1024 coordinates, x2 at render time) follows the GPT geometry in
news04-build-brief.md, as corrected by the GPT one-time review
(news04-gpt-review.md, fixes 1-17, all applied in this fix round).

Copy decisions (every line measured with the real DejaVu metrics; the
fail-loud rule sanctions editing words before reducing type, and the
review's literal line breaks were kept wherever they fit):
- Lead is DejaVu Serif Bold 50px, not 64px: GPT's exact three lines
  ("India's Parliament passes / women's seat quota and / delimitation
  package") measure 717.5/672.5/593.0px at 50px. At 56px the first line
  is 803.7px and no 3-line split of the words fits a 680px column, and a
  4-line split cannot also fit the vote line in the 234px lead box. The
  text column is widened to 724px (hemicycle moved right to x=768) so
  the 50px lines fit with margin. "passes" (not "backs"), "and", and
  the precise term "delimitation package" are all kept.
- Nvidia: GPT's literal three lines total 1722px against 1404px of
  capacity at 42px in a 468px column, so they cannot fit verbatim.
  Used "Nvidia CEO says / AI-chip computers / smuggled to China":
  "says" (not "admits"), and the smuggled object is computers
  containing the chips, not bare chips. The tower pictogram shows the
  computer with its chip. Date line: "3 Dec · US Senate hearing"
  (the full "US Senate Banking Committee" line is 580px and cannot fit
  on one line at label size, per the review's own fallback).
- Kyiv reflowed to GPT's words: "Russian strike / kills four at Kyiv /
  shopping mall".
- Nepal: "Nepal declares / 3,915 missing dead" — "missing" restored;
  "flood victims" dropped for fit (the house + waterlines pictogram
  carries the flood context).
- UAE: "UAE leaves / four-nation bloc" — group size spelled out,
  "the Quad" avoided; "bloc" for "group" so the line fits. Date line
  "4 DEC · SUDAN" (the country is in the date line, so the headline
  cannot misread as "leaves Sudan" the country).
- Nobel: "Nobel panel chief / denied second term" — "second" spelled
  out, "panel chief" kept; brief text column widened to 393px
  (text starts at column +75) so line 2 (392.4px) fits.
- El Nino: "Strongest El Nino / to persist into 2027" — "on record"
  dropped for fit; date line "3 Dec - UN forecast" per the review.
- Riyadh: "Houthi missile / downed, 4 injured" — "downed" carries the
  interception in text; the full date line "4 DEC · RIYADH, 4 INJURED"
  measures 405.7px at 27px Sans Bold against the 393px brief column,
  so the fallback was used: date line "4 DEC · RIYADH" with the
  casualty count kept on headline line 2. The pictogram still shows
  the interception (trajectories meeting in a burst above the skyline).
  "4" for "four" per the page's established style. Date line
  "4 DEC · RIYADH" (not plain "4 DEC").
- Hasina: "Hasina delays / return home" with date line
  "4 Dec - Bangladesh" (the destination, per the review's date-line
  pattern) — "return" (not "trip") kept.
- Gonzalez: "Gonzalez plans / return from exile" with date line
  "4 Dec - Venezuela" — "plans" kept.
- Anthropic: "Anthropic plans / AI lab in India" — "plans" kept;
  "applied" dropped for fit ("Anthropic plans applied" alone is
  470.1px against a 393px column).
- Row order (review fix 17): row 1 = Nepal + UAE (Friday stories),
  row 2 = Nobel + El Nino, row 3 = Riyadh + Hasina,
  row 4 = Gonzalez + Anthropic.
- Labels (fix 14): burgundy date/vote labels are DejaVu Sans Bold
  27px (DejaVu has no semibold; Bold is the closest available face);
  the vote figures "177-65" are Sans Bold 30px, baseline-aligned with
  the 27px vote words, so the tally stands out. Masthead date kept
  as DejaVu Sans 32px regular (it already reads clearly).
- Brief rows (fix 15): rows run at 114px pitch (562, 676, 790, 904);
  each brief's date sits at row -4 and its two headline lines at
  row +23 / +59 (36px spacing, unchanged), leaving ~8px of visible
  paper between the lowest descender and the rule below. (The literal
  4px move alone leaves ~1px under descender lines, so the content
  was moved up 6-9px and the pitch widened 112 -> 114 to actually
  reach the 8-10px the review asks for.)
- Pictograms (fixes 12, 13, 16): Sudan = exactly FOUR squares
  (three clustered ink + one detached solid burgundy); hemicycle =
  single ink colour throughout (arcs, seats, podium) with enlarged
  12x10 seat marks; Nvidia = solid ink computer tower with one
  contrasting burgundy chip; Kyiv = wide burgundy awning with one
  broken roof section; Gonzalez = thick inward arrow ending INSIDE
  the open doorway; Anthropic = LARGE chip resting on a simplified
  workbench; Riyadh = trajectories + burst visibly ABOVE a low
  skyline, ground blocks removed; Nepal = closed house above the
  waterlines, distinct from the El Nino waves.

Every text draw is measured first; any overflow raises instead of
clipping.
"""
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2  # render scale
W, H = 1024, 1024
PAPER = (248, 243, 232)   # warm ivory
INK = (25, 25, 23)        # near-black
BURG = (122, 31, 43)      # burgundy accent
RULE = (201, 194, 178)    # thin rules
FAINT = (150, 142, 126)   # faint pictogram structure (unused now; kept for reference)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
for _p in (SERIF_B, SANS, SANS_B):
    if not os.path.isfile(_p):
        raise SystemExit("missing required font: %s" % _p)


def font(path, size1024):
    return ImageFont.truetype(path, size1024 * S)


def fit(text, f, max_w, label):
    """Measure text in 1024 coordinates; raise loudly on overflow."""
    w = f.getlength(text) / S
    if w > max_w:
        raise ValueError("OVERFLOW %s: %r is %.1fpx > %dpx" % (label, text, w, max_w))
    return w


def text(d, x, y, s, f, fill, anchor="la"):
    d.text((x * S, y * S), s, font=f, fill=fill, anchor=anchor)


def rect(d, x0, y0, x1, y1, **kw):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], **kw)


def line(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S)


def ellipse(d, x0, y0, x1, y1, **kw):
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], **kw)


def arc(d, x0, y0, x1, y1, a0, a1, fill, width):
    d.arc([x0 * S, y0 * S, x1 * S, y1 * S], a0, a1, fill=fill, width=width * S)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def wave_pts(x0, x1, y, amp, phase=0.0, n=24):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y + amp * math.sin(phase + 2 * math.pi * i / n)))
    return pts


# ---------------------------------------------------------------- pictograms
def pic_hemicycle(d, x, y, w, h):
    """Parliamentary seating plan: one ink colour throughout, enlarged seats."""
    cx, cy = x + w // 2, y + h - 4
    for r in (45, 80, 115):
        arc(d, cx - r, cy - r, cx + r, cy + r, 180, 360, INK, 2)
    for r in (45, 80, 115):
        for a in range(195, 346, 15):
            rad = math.radians(a)
            px = cx + r * math.cos(rad)
            # PIL angles run clockwise from 3 o'clock with y down, so the
            # upper semicircle is py = cy + r*sin(a) (sin is negative there).
            py = cy + r * math.sin(rad)
            rect(d, px - 6, py - 5, px + 6, py + 5, fill=INK)
    rect(d, cx - 9, cy - 16, cx + 9, cy - 2, fill=INK)  # podium


def pic_tower(d, x, y, w, h):
    """Solid computer-tower silhouette with one contrasting chip."""
    rect(d, x + 2, y + 4, x + 62, y + 44, fill=INK)  # solid tower
    # drive-bay slits, paper on ink
    line(d, [(x + 8, y + 10), (x + 16, y + 10)], PAPER, 2)
    line(d, [(x + 8, y + 14), (x + 16, y + 14)], PAPER, 2)
    # contrasting burgundy chip with paper core
    rect(d, x + 22, y + 14, x + 42, y + 34, fill=BURG)
    rect(d, x + 28, y + 20, x + 36, y + 28, fill=PAPER)
    ellipse(d, x + 52, y + 9, x + 56, y + 13, fill=PAPER)  # LED


def pic_mall(d, x, y, w, h):
    """Low shopping frontage: WIDE awning, one broken roof section."""
    rect(d, x + 2, y + 20, x + 62, y + 44, outline=INK, width=3)
    # erase the roofline where the section broke away
    rect(d, x + 27, y + 17, x + 41, y + 23, fill=PAPER)
    poly(d, [(x + 28, y + 20), (x + 40, y + 20), (x + 37, y + 11),
             (x + 29, y + 14)], fill=BURG)  # tilted broken fragment
    for dx, dy in ((-8, -9), (0, -11), (8, -9)):
        line(d, [(x + 34, y + 13), (x + 34 + dx, y + 13 + dy)], BURG, 2)
    rect(d, x + 4, y + 26, x + 60, y + 32, fill=BURG)  # wide awning
    rect(d, x + 28, y + 34, x + 36, y + 44, outline=INK, width=2)
    rect(d, x + 8, y + 34, x + 14, y + 40, outline=INK, width=2)
    rect(d, x + 50, y + 34, x + 56, y + 40, outline=INK, width=2)


def pic_medal(d, x, y, w, h):
    """Nobel medal with forked ribbon."""
    line(d, [(x + 32, y + 2), (x + 22, y + 20)], BURG, 5)
    line(d, [(x + 32, y + 2), (x + 42, y + 20)], BURG, 5)
    ellipse(d, x + 22, y + 16, x + 42, y + 38, outline=INK, width=3, fill=PAPER)
    poly(d, [(x + 32, y + 20), (x + 35, y + 26), (x + 32, y + 34),
             (x + 29, y + 26)], fill=BURG)


def pic_wave(d, x, y, w, h):
    """One broad ocean wave with a thick warm band."""
    line(d, wave_pts(x + 2, x + 62, y + 14, 4), BURG, 9)
    line(d, wave_pts(x + 2, x + 62, y + 28, 4, phase=1.0), INK, 4)
    line(d, wave_pts(x + 2, x + 62, y + 40, 4, phase=2.0), INK, 4)


def pic_quad(d, x, y, w, h):
    """Four squares: three clustered ink + one detached solid burgundy."""
    rect(d, x + 12, y + 8, x + 24, y + 20, fill=INK)
    rect(d, x + 28, y + 8, x + 40, y + 20, fill=INK)
    rect(d, x + 12, y + 24, x + 24, y + 36, fill=INK)
    rect(d, x + 46, y + 28, x + 58, y + 40, fill=BURG)  # departing member


def pic_door(d, x, y, w, h):
    """Open doorway; thick inward arrow ends INSIDE the doorway."""
    rect(d, x + 24, y + 4, x + 48, y + 44, outline=INK, width=3)
    line(d, [(x + 24, y + 4), (x + 38, y + 20)], INK, 3)  # open door panel
    line(d, [(x + 24, y + 28), (x + 24, y + 40)], BURG, 3)  # threshold
    line(d, [(x + 4, y + 34), (x + 38, y + 34)], INK, 6)  # thick arrow shaft
    poly(d, [(x + 44, y + 34), (x + 36, y + 28), (x + 36, y + 40)],
         fill=INK)  # arrowhead inside the doorway


def pic_intercept(d, x, y, w, h):
    """Two trajectories meeting in a burst ABOVE a low skyline."""
    # low stepped skyline along the bottom (no ground-level blocks)
    for (bx0, bx1, by0) in ((4, 14, 38), (18, 26, 34), (30, 38, 40),
                            (42, 50, 36), (54, 60, 40)):
        rect(d, x + bx0, y + by0, x + bx1, y + 44, fill=INK)
    line(d, [(x + 10, y + 36), (x + 32, y + 12)], INK, 3)
    line(d, [(x + 54, y + 36), (x + 32, y + 12)], INK, 3)
    ellipse(d, x + 20, y + 22, x + 25, y + 27, fill=BURG)  # missile
    for dx, dy in ((-7, -7), (7, -7), (-7, 7), (7, 7), (0, -9), (0, 9)):
        line(d, [(x + 32, y + 12), (x + 32 + dx, y + 12 + dy)], BURG, 2)


def pic_suitcase(d, x, y, w, h):
    """Travel suitcase with two large pause bars on its face."""
    rect(d, x + 26, y + 4, x + 38, y + 12, outline=INK, width=3)  # handle
    rect(d, x + 8, y + 12, x + 56, y + 44, outline=INK, width=3)
    rect(d, x + 27, y + 20, x + 32, y + 36, fill=BURG)
    rect(d, x + 35, y + 20, x + 40, y + 36, fill=BURG)


def pic_flood(d, x, y, w, h):
    """Closed house above two high waterlines."""
    rect(d, x + 16, y + 20, x + 48, y + 36, outline=INK, width=3, fill=PAPER)
    poly(d, [(x + 10, y + 20), (x + 32, y + 4), (x + 54, y + 20)],
         fill=INK)  # solid roof closes the house
    rect(d, x + 28, y + 27, x + 36, y + 36, fill=INK)  # door
    line(d, wave_pts(x + 4, x + 60, y + 41, 2.5), BURG, 3)
    line(d, wave_pts(x + 4, x + 60, y + 46, 2.5, phase=1.5), BURG, 3)


def pic_bench(d, x, y, w, h):
    """LARGE chip resting on a simplified workbench."""
    rect(d, x + 18, y + 6, x + 46, y + 36, outline=BURG, width=3, fill=PAPER)
    rect(d, x + 27, y + 15, x + 37, y + 25, fill=INK)  # chip core
    for py in (12, 20, 28):
        line(d, [(x + 13, y + py), (x + 18, y + py)], BURG, 2)
        line(d, [(x + 46, y + py), (x + 51, y + py)], BURG, 2)
    line(d, [(x + 4, y + 36), (x + 60, y + 36)], INK, 4)  # bench top
    line(d, [(x + 10, y + 36), (x + 10, y + 44)], INK, 3)
    line(d, [(x + 54, y + 36), (x + 54, y + 44)], INK, 3)


# ---------------------------------------------------------------- layout
MASTHEAD = font(SERIF_B, 60)
DATE_FONT = font(SANS, 32)
LEAD_FONT = font(SERIF_B, 50)
VOTE_FONT = font(SANS_B, 27)
VOTE_FIG_FONT = font(SANS_B, 30)
SUP_FONT = font(SANS_B, 42)
BRIEF_FONT = font(SANS_B, 35)
SMALL_DATE = font(SANS_B, 27)

LEAD_LINES = ["India's Parliament passes", "women's seat quota and",
              "delimitation package"]
LEAD_TEXT_W = 724  # hemicycle moved right to x=768

SUP_LEFT = (["Nvidia CEO says", "AI-chip computers", "smuggled to China"],
            pic_tower, "3 Dec \u00b7 US Senate hearing")
SUP_RIGHT = (["Russian strike", "kills four at Kyiv", "shopping mall"],
             pic_mall, "3 DEC")

# (lines, pictogram, date) — row order per review fix 17
BRIEFS = [
    (["Nepal declares", "3,915 missing dead"], pic_flood, "4 DEC"),
    (["UAE leaves", "four-nation bloc"], pic_quad, "4 DEC \u00b7 SUDAN"),
    (["Nobel panel chief", "denied second term"], pic_medal, "3 DEC"),
    (["Strongest El Ni\u00f1o", "to persist into 2027"], pic_wave,
     "3 Dec \u00b7 UN forecast"),
    (["Houthi missile", "downed, 4 injured"], pic_intercept,
     "4 DEC \u00b7 RIYADH"),
    (["Hasina delays", "return home"], pic_suitcase, "4 Dec \u00b7 Bangladesh"),
    (["Gonz\u00e1lez plans", "return from exile"], pic_door,
     "4 Dec \u00b7 Venezuela"),
    (["Anthropic plans", "AI lab in India"], pic_bench, "4 DEC"),
]


def render():
    img = Image.new("RGB", (W * S, H * S), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead: name left, issue date right, 3px rule underneath
    name = "WORLD TODAY"
    date = "Friday 4 December 2026"
    nw = fit(name, MASTHEAD, 960, "masthead name")
    dw = fit(date, DATE_FONT, 960, "masthead date")
    if nw + 20 + dw > 960:
        raise ValueError("OVERFLOW masthead: name + date exceed 960px")
    text(d, 32, 26, name, MASTHEAD, INK)
    text(d, 992, 38, date, DATE_FONT, INK, anchor="ra")
    rect(d, 32, 104, 992, 107, fill=INK)

    # --- lead story: India (3 lines at 50px, vote line below)
    for i, ln_text in enumerate(LEAD_LINES):
        fit(ln_text, LEAD_FONT, LEAD_TEXT_W, "lead line %d" % (i + 1))
        text(d, 32, 124 + i * 58, ln_text, LEAD_FONT, INK)
    # vote line: words 27px bold, figures "177-65" 30px bold, baseline-aligned
    seg1 = "Rajya Sabha vote "
    seg2 = "177\u201365"
    seg3 = " \u00b7 3 Dec"
    w1 = fit(seg1, VOTE_FONT, LEAD_TEXT_W, "vote line words")
    w2 = fit(seg2, VOTE_FIG_FONT, LEAD_TEXT_W, "vote figures")
    w3 = fit(seg3, VOTE_FONT, LEAD_TEXT_W, "vote line tail")
    if w1 + w2 + w3 > LEAD_TEXT_W:
        raise ValueError("OVERFLOW vote line: %.1fpx > %dpx"
                         % (w1 + w2 + w3, LEAD_TEXT_W))
    vbase = 314 + VOTE_FONT.getmetrics()[0]
    text(d, 32, vbase, seg1, VOTE_FONT, BURG, anchor="ls")
    text(d, 32 + w1, vbase, seg2, VOTE_FIG_FONT, BURG, anchor="ls")
    text(d, 32 + w1 + w2, vbase, seg3, VOTE_FONT, BURG, anchor="ls")
    pic_hemicycle(d, 768, 140, 210, 160)

    # --- supporting heroes
    for col_x, (lines, pic, sdate) in ((32, SUP_LEFT), (524, SUP_RIGHT)):
        fit(sdate, SMALL_DATE, 398, "support date")
        text(d, col_x, 366, sdate, SMALL_DATE, BURG)
        pic(d, col_x + 404, 366, 64, 48)
        for i, ln_text in enumerate(lines):
            fit(ln_text, SUP_FONT, 468, "support headline")
            text(d, col_x, 418 + i * 42, ln_text, SUP_FONT, INK)

    # --- section rule above the briefs
    rect(d, 32, 556, 992, 557, fill=RULE)

    # --- eight briefs, two columns x four rows (114px pitch)
    rows_y = (562, 676, 790, 904)
    for row_i, y0 in enumerate(rows_y):
        if row_i:
            rect(d, 32, y0 - 6, 992, y0 - 5, fill=RULE)
        for col_i, col_x in enumerate((32, 524)):
            lines, pic, bdate = BRIEFS[row_i * 2 + col_i]
            pic(d, col_x, y0 + 23, 64, 48)
            fit(bdate, SMALL_DATE, 393, "brief date")
            text(d, col_x + 75, y0 - 4, bdate, SMALL_DATE, BURG)
            for i, ln_text in enumerate(lines):
                fit(ln_text, BRIEF_FONT, 393, "brief headline")
                text(d, col_x + 75, y0 + 23 + i * 36, ln_text, BRIEF_FONT, INK)

    out = img.resize((W, H), Image.LANCZOS)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "entry.png")
    img = render()
    img.save(out_path, "PNG", optimize=True)
    data = open(out_path, "rb").read()
    print("wrote %s" % out_path)
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
