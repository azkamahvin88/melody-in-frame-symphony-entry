# Vendored fonts

The three files in this folder are copies of the system fonts the render
used in r3, vendored so `main.py` renders identically on a machine with
no system fonts installed — the make.fun grader image
(python:3.13-slim) ships no fonts at all, which is why r3 exited 1
there. `main.py` tries the vendored copy first and falls back to the
system copy only when the vendored file cannot be read.

## DejaVu Sans — all text on the card

- `DejaVuSans.ttf` — regular weight, used for the header subline, the
  banner subline, the small "beat" labels under the notes, and the
  footer.
- `DejaVuSans-Bold.ttf` — bold weight, used for the "SYMPHONY ·
  PRELUDE" eyebrow, the "YOUR MELODY" title, the "MELODY No" label,
  the big note names above the staff, the note numbers, the beat
  values, and the sequence line.
- Licence: free, under the Bitstream Vera licence plus public-domain
  additions. Same files as `/usr/share/fonts/truetype/dejavu/` on
  Debian/Ubuntu. DejaVu covers the special characters the card needs
  in the basic multilingual plane: ½ (U+00BD, beat value), · (U+00B7,
  separators), — (U+2014, footer dash).

## Noto Music — the treble clef only

- `NotoMusic-Regular.ttf` — Noto Music, SIL Open Font License 1.1.
  This is the only font in the folder containing the treble-clef glyph
  U+1D11E (𝄞). DejaVu does not contain it, so the clef must come from
  this file: `main.py` renders it with `load_clef_font()`, which
  checks `font.gid(0x1D11E)` and refuses any font that lacks the
  glyph — a missing clef would otherwise render silently as a tofu
  box. U+1D11E lives in the supplementary planes, so the renderer
  reads the font's cmap format 12 table (not just format 4) to find
  it. If neither the vendored nor the system copy of Noto Music is
  usable, `main.py` draws a hand-drawn clef instead
  (`draw_clef_fallback`); with the vendored file present that path
  is never taken in practice.

## Load order (see `load_dejavu` / `load_clef_font` in `main.py`)

1. Vendored copy in this folder (`fonts/` next to `main.py`).
2. System copy under `/usr/share/fonts/truetype/dejavu/` or
   `/usr/share/fonts/truetype/noto/`.
3. No further fallback: a missing DejaVu is fatal (the card cannot be
   drawn without text), a missing Noto Music falls back to the
   hand-drawn clef. There is no Pillow dependency anywhere in r5 —
   the renderer reads these TrueType files itself.

## Verification

Render twice and compare: `python3 main.py /tmp/a.png` then
`python3 main.py /tmp/b.png` — the two files must be byte-identical
(SHA-256 `3fd0dd209f0ce1ae717baa810fcf7e31259416c08638d2ace3b7cb684401a980`,
34,910 bytes). A wrong or missing clef font changes the pixels, so a
matching hash also proves the vendored Noto Music was used.
