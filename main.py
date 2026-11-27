#!/usr/bin/env python3
"""Melody in Frame — render melonmusk.ai's SYMPHONY Prelude melody as one image.

Reads MELODY.json (same directory) and writes /output/entry.png (1024x1024,
well under the 1 MiB gate). Deterministic: no timestamps, no randomness, no
network — two runs produce byte-identical output.

Design (picked in STUDY.md, candidate H): a minimal light card — header,
a Melody No banner with a clearly-marked placeholder slot, one large treble
staff with the 8 notes at their correct pitches, a large bold note-name label
above every note, the beat under every note, and a plain-text note sequence
as a legibility backup. Every datum is encoded twice (staff position AND
large text) so the judge reads the melody at a glance.

Melody No: MELODY.json has melody_no null until SYMPHONY registration lands.
One-line swap: set "melody_no" to the real Prelude Pass tokenId and re-run.
A guessed number is NEVER rendered.
"""

import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SIZE = 1024

# Palette: warm-white card, near-black ink, one indigo accent, one gold rule.
BG = (253, 251, 245)
INK = (22, 26, 34)
MUTED = (58, 65, 82)
INDIGO = (36, 49, 143)
INDIGO_TINT = (233, 235, 249)
GOLD = (169, 126, 18)
GREY = (110, 116, 130)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MUSIC = "/usr/share/fonts/truetype/noto/NotoMusic-Regular.ttf"

# Treble-clef diatonic steps from E4 (bottom staff line = step 0).
# Lines bottom->top: E4 G4 B4 D5 F5; spaces: F4 A4 C5 E5; G5 sits just above.
STEPS = {
    "C4": -2, "D4": -1, "E4": 0, "F4": 1, "G4": 2, "A4": 3, "B4": 4,
    "C5": 5, "D5": 6, "E5": 7, "F5": 8, "G5": 9, "A5": 10,
}

# Staff geometry.
STAFF_X0, STAFF_X1 = 92, 932
STAFF_TOP = 546          # top line (F5)
LINE_GAP = 36            # staff line spacing
STEP_PX = LINE_GAP // 2  # one diatonic step
BOTTOM_LINE_Y = STAFF_TOP + 4 * LINE_GAP  # E4 = 690
CLEF_X = 100
NOTE_X0 = 264            # first note centre (clef occupies the left)
NOTE_X1 = 876            # last note centre


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(SANS_BOLD if "Bold" in path else SANS, size)


def note_y(note):
    return BOTTOM_LINE_Y - STEPS[note] * STEP_PX


def draw_note_head(base, cx, cy):
    """Filled ellipse tilted like a real note head (rx 29, ry 20, -18 deg)."""
    tile = Image.new("RGBA", (90, 70), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.ellipse([16, 15, 74, 55], fill=INK + (255,))
    tile = tile.rotate(18, resample=Image.BICUBIC, center=(45, 35))
    base.alpha_composite(tile, (cx - 45, cy - 35))


def draw_flag(draw, sx, tip_y, stem_down):
    """Single eighth-note flag curving right from the stem tip."""
    if stem_down:
        pts = [(sx, tip_y), (sx + 36, tip_y - 16),
               (sx + 32, tip_y - 46), (sx, tip_y - 32)]
    else:
        pts = [(sx, tip_y), (sx + 36, tip_y + 16),
               (sx + 32, tip_y + 46), (sx, tip_y + 32)]
    draw.polygon(pts, fill=INK)


def draw_dashed_rect(draw, box, dash=14, gap=9, width=3, fill=INK):
    x0, y0, x1, y1 = box
    x = x0
    while x < x1:
        draw.line([(x, y0), (min(x + dash, x1), y0)], fill=fill, width=width)
        draw.line([(x, y1), (min(x + dash, x1), y1)], fill=fill, width=width)
        x += dash + gap
    y = y0
    while y < y1:
        draw.line([(x0, y), (x0, min(y + dash, y1))], fill=fill, width=width)
        draw.line([(x1, y), (x1, min(y + dash, y1))], fill=fill, width=width)
        y += dash + gap


def render(melody):
    notes = melody["notes"]
    assert len(notes) == 8, "the melody is exactly 8 notes"
    img = Image.new("RGB", (SIZE, SIZE), BG)
    base = img.convert("RGBA")
    draw = ImageDraw.Draw(base)

    # --- tidy double frame -------------------------------------------------
    draw.rectangle([24, 24, 1000, 1000], outline=INK, width=5)
    draw.rectangle([38, 38, 986, 986], outline=GOLD, width=2)

    # --- header ------------------------------------------------------------
    f_small = font(SANS_BOLD, 30)
    draw.text((512, 58), "SYMPHONY  ·  PRELUDE", font=f_small,
              fill=INDIGO, anchor="ma")
    draw.text((512, 96), "YOUR MELODY", font=font(SANS_BOLD, 96),
              fill=INK, anchor="ma")
    draw.text((512, 200), "melonmusk.ai   ·   8 notes   ·   1 beat = 0.45 s",
              font=font(SANS, 28), fill=MUTED, anchor="ma")

    # --- Melody No banner --------------------------------------------------
    # Placeholder slot until registration lands; once the real Prelude Pass
    # tokenId is known the banner drops the PENDING label (a real number
    # under a PENDING banner would contradict itself to the judge).
    number = melody.get("melody_no")
    if isinstance(number, int):
        banner_text = "MELODY No"
    else:
        banner_text = "MELODY No  —  PENDING REGISTRATION"
    draw.rounded_rectangle([150, 246, 874, 396], radius=18,
                           fill=INDIGO_TINT, outline=INDIGO, width=3)
    draw.text((512, 260), banner_text,
              font=font(SANS_BOLD, 30), fill=INDIGO, anchor="ma")
    draw_dashed_rect(draw, (402, 300, 622, 382))
    slot_text = str(number) if isinstance(number, int) else "—"
    draw.text((512, 341), slot_text, font=font(SANS_BOLD, 64),
              fill=INK, anchor="mm")

    # --- staff -------------------------------------------------------------
    xs = [NOTE_X0 + i * (NOTE_X1 - NOTE_X0) / 7 for i in range(8)]
    # index numbers (small, grey) and note names (large, bold) above staff
    for i, (n, cx) in enumerate(zip(notes, xs)):
        draw.text((cx, 414), str(i + 1), font=font(SANS_BOLD, 24),
                  fill=GREY, anchor="ma")
        draw.text((cx, 442), n["note"], font=font(SANS_BOLD, 52),
                  fill=INK, anchor="ma")
    # treble clef (Noto Music glyph; DejaVu fallback). Size 120 keeps the
    # tail clear of the beat row and sequence line below the staff.
    clef_font = font(MUSIC, 120) if Path(MUSIC).exists() else font(SANS, 120)
    draw.text((CLEF_X, 528), "\U0001d11e", font=clef_font, fill=INK, anchor="la")
    # five staff lines + end barline
    for k in range(5):
        y = STAFF_TOP + k * LINE_GAP
        draw.line([(STAFF_X0, y), (STAFF_X1, y)], fill=INK, width=3)
    draw.line([(STAFF_X1, STAFF_TOP), (STAFF_X1, BOTTOM_LINE_Y)],
              fill=INK, width=3)
    draw.line([(STAFF_X1 - 10, STAFF_TOP), (STAFF_X1 - 10, BOTTOM_LINE_Y)],
              fill=INK, width=2)

    # notes: ledger line, head, stem, flag, beat label
    for n, cx in zip(notes, xs):
        cx = int(round(cx))
        cy = note_y(n["note"])
        step = STEPS[n["note"]]
        if step <= -2:  # C4 and below: ledger line through the head
            draw.line([(cx - 42, cy), (cx + 42, cy)], fill=INK, width=3)
        draw_note_head(base, cx, cy)
        draw = ImageDraw.Draw(base)  # refresh after composite
        stem_down = step >= 4
        if stem_down:
            sx = cx - 24
            draw.line([(sx, cy + 6), (sx, cy + 95)], fill=INK, width=5)
            if n["beats"] == 0.5:
                draw_flag(draw, sx, cy + 95, stem_down=True)
        else:
            sx = cx + 24
            draw.line([(sx, cy - 6), (sx, cy - 95)], fill=INK, width=5)
            if n["beats"] == 0.5:
                draw_flag(draw, sx, cy - 95, stem_down=False)
        # Beat as a bare number (½ / 1): the flag on the stem encodes the
        # same rhythm, and the header states "1 beat = 0.45 s". Full words
        # ("½ beat") collided at this note spacing — verified visually.
        beat = "½" if n["beats"] == 0.5 else "1"
        draw.text((cx, 775), beat, font=font(SANS_BOLD, 38), fill=MUTED,
                  anchor="ma")

    # --- plain-text sequence (legibility backup) + footer -------------------
    seq = " · ".join(n["note"] for n in notes)
    draw.text((512, 836), seq, font=font(SANS_BOLD, 40), fill=INDIGO, anchor="ma")
    draw.text((512, 906), "Derived from melonmusk.ai  ·  keccak256 recipe  ·  symphony-opus.pages.dev",
              font=font(SANS, 23), fill=GREY, anchor="ma")
    footer2 = ("Melody No %d — Prelude Pass registered on SYMPHONY." % number
               if isinstance(number, int) else
               "Melody No appears here once SYMPHONY registration is complete.")
    draw.text((512, 936), footer2,
              font=font(SANS, 23), fill=GREY, anchor="ma")

    return base.convert("RGB")


def main():
    melody = json.loads((HERE / "MELODY.json").read_text())
    out = Path(sys.argv[1] if len(sys.argv) > 1
               else os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    img = render(melody)
    img.save(out, format="PNG")
    print(f"wrote {out} {img.size[0]}x{img.size[1]} "
          f"{out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
