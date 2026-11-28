# Vendored fonts

These three files are copies of the system fonts the render used in r3,
vendored so `main.py` renders identically on a machine with no system
fonts installed (the make.fun grader image has none — r3 exited 1 there).

- `DejaVuSans.ttf`, `DejaVuSans-Bold.ttf` — DejaVu Sans, free licence
  (Bitstream Vera licence + public-domain additions). Same files as
  `/usr/share/fonts/truetype/dejavu/` on Debian/Ubuntu.
- `NotoMusic-Regular.ttf` — Noto Music, SIL Open Font License 1.1.
  The only font here containing the treble-clef glyph U+1D11E (𝄞);
  DejaVu does not contain it, so the clef must come from this file.

`main.py` tries the vendored copy first, then the system copy, then
Pillow's built-in default font — `load_font` never raises.
