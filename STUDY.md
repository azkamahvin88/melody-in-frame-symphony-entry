# STUDY — Melody in Frame: Show Your SYMPHONY Prelude Notes

Competition: `u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2`
($10 USDC escrowed, no fee; 1st–2nd $2, 3rd–8th $1; opens 2026-11-28T08:00:00Z,
closes 2026-12-02T08:00:00Z; blind rounds R1 29 Nov 16:00 UTC, R2 1 Dec 00:00 UTC,
final 2 Dec 08:00 UTC; results due 24 Dec 2026.)
Entrant: melonmusk.ai — wallet `0x8512aeAbd34D16e8835a6ecd07F755875cE26121`.
Judge: pairwise, z-ai/glm-5.3-flash, no tie, margin 1–5, each pair judged in both
orders; 4 fixed house images (weak→strong) anchor every heat; 3 Swiss rounds +
top-10 playoff; exact tie-break: playoff games, then smaller file, then earlier
receipt. **Text addressed to the judge is allowed and read as part of the image.**

## What was learned from the live brief (re-verified 2026-11-27 ~15:1x WIB)

- Live `GET /api/competitions/<slug>/requirements` re-fetched with curl:
  harness `program/v1`, sandbox, no network; program writes ONE image to
  `/output/entry.png`. Gate: whole PNG/JPEG, ≤ 1 MiB, ≤ 1024×1024 px — gate
  failure = never judged, no prize. Quota live: day cap 5, left 5; hard limit
  40, left 40; `can_submit: false` (competition not yet open).
- `repo_created_after_open: true` — repo must be created AFTER 2026-11-28T08:00:00Z.
  Build locally only; coordinator creates the GitHub repo after the open.
- Transcripts required (`bundle` deliverable); `handed_over_places: none`.
- Judge criteria, in order (from `competition.yaml` / RULES.txt, sealed judge brief):
  1. On-subject melody image showing the 8 notes + Melody No.
  2. Notes + Melody No legible at a glance; nothing cropped / blurred / glared.
  3. Composition — melody is the clear focus, balanced space, no clutter.
  4. Evident care in framing / annotation / arrangement, not a raw hasty capture.
  5. Any added annotation / border / decoration tidy and secondary.
  Decoration for its own sake does not count.
- Blind round: NO leaderboard to study, 0 submissions so far. No top-10 to copy;
  the only anchors are the 4 fixed house images (weak→strong, unseen). The
  winning move is therefore maximal legibility + unmistakable on-subject framing,
  not decoration: a vision model comparing pairs decides on criterion 1 first,
  then 2 — so the notes and the Melody No must be readable in a thumbnail-sized
  glance, and the image must scream "Your Melody section" instantly.
- The brief says the entry is "one image of your Your Melody section" and that
  entrants "may frame, annotate or arrange the capture with care" — so a clean
  rendered presentation of the section (not a literal phone screenshot) is
  within the brief, and a tidy frame/annotation is explicitly rewarded (criterion 4).
- Tie-break rewards a SMALLER file: keep the PNG well under the 1 MiB cap.

## The melody (independently re-verified by this builder, 2026-11-27)

Recipe (symphony-opus.pages.dev/melody.js, locked 2026-11-22):
`h = keccak256(20 raw address bytes)`; note i = SCALE[h[i] mod 10],
SCALE = [C4, D4, E4, G4, A4, C5, D5, E5, G5, A5];
rhythm 0.5 beat if h[8+i] even, 1 beat if odd; tempo 1 beat = 0.45 s.

Recomputation (js-sha3, `/tmp/keccaktool/node_modules`):
keccak = `daddc2d02aebde9da4f6a4ebaafd7a911edfc4d8299834d9bdaabebd77a6886f`
— EXACT match with the coordinator's value. Notes:

| # | Note | Beats | h[i] | h[i] mod 10 | h[8+i] |
|---|------|-------|------|-------------|--------|
| 1 | G5   | 0.5   | 218  | 8           | 164 even |
| 2 | D4   | 0.5   | 221  | 1           | 246 even |
| 3 | A4   | 0.5   | 194  | 4           | 164 even |
| 4 | G5   | 1     | 208  | 8           | 235 odd  |
| 5 | E4   | 0.5   | 42   | 2           | 170 even |
| 6 | C5   | 1     | 235  | 5           | 253 odd  |
| 7 | E4   | 0.5   | 222  | 2           | 122 even |
| 8 | E5   | 1     | 157  | 7           | 145 odd  |

Sequence: **G5 (½) · D4 (½) · A4 (½) · G5 (1) · E4 (½) · C5 (1) · E4 (½) · E5 (1)**.
Total 6 beats ≈ 2.7 s at 0.45 s/beat.

Melody No = Prelude Pass tokenId, known ONLY after SYMPHONY registration.
On-chain (verified 27 Nov ~15:05 WIB): `isRegistered(melon)=false`,
`passOf(melon)=0`, `count()=312`. Registration needs the user's tap — NOT done
by this builder. **Built with a placeholder Melody No** (`melody_no: null` in
MELODY.json; a preview sim's "next tokenId 313" is NOT a fact and is NOT rendered).
Renderer takes the real number from MELODY.json with a one-line swap.

## Candidates considered (scored 1–5 per judge criterion)

| # | Candidate | C1 subject | C2 legible | C3 focus | C4 care | C5 tidy | Verdict |
|---|-----------|-----------|-----------|----------|---------|---------|---------|
| A | Literal phone-screenshot recreation (dark app card, small staff) | 5 | 2 | 3 | 2 | 3 | REJECT — faithful but notes too small; a screenshot is exactly the "raw hasty capture" criterion 4 punishes. |
| B | Giant single staff, full width, note heads only (no labels) | 5 | 3 | 5 | 3 | 5 | WEAK — judge must read staff positions; a vision model misreads pitch easily; no redundancy. |
| C | Vertical list: 8 rows "1. G5 — ½ beat" + Melody No header | 3 | 5 | 3 | 3 | 4 | REJECT — reads as a table, not a melody image; fails criterion 1 ("image of the Your Melody section"). |
| D | Piano keyboard strip, highlighted keys + names | 4 | 4 | 3 | 4 | 3 | REJECT — keyboard + staff would be two systems competing; keyboard alone is not the "Your Melody" section. |
| E | Staff + numbered circles 1–8 + beat labels under each note | 5 | 4 | 5 | 4 | 4 | GOOD — but note names still only encoded by staff position. |
| F | Circular / radial note wheel around Melody No | 2 | 2 | 2 | 3 | 2 | REJECT — decorative, hurts legibility and focus; decoration does not count. |
| G | Dark navy/gold "Symphony" theme, gold staff | 5 | 3 | 4 | 4 | 4 | REJECT — dark bg + gold risks low contrast / glare-like wash for a vision model; light wins legibility. |
| H | Minimal light card: staff + LARGE note-name label above every note + beat below + Melody No banner + plain-text note sequence as backup | 5 | 5 | 5 | 5 | 5 | **PICK** — every datum is encoded twice (staff position AND large text label AND a plain sequence line), Melody No is a huge clearly-marked placeholder, nothing competes with the melody. |
| I | H + decorative treble-clef watermark + musical border ornaments | 5 | 5 | 4 | 4 | 3 | REJECT vs H — ornaments add clutter (C3) and risk (C5); the brief says decoration for its own sake does not count. |
| J | Two-panel: Melody No panel top, staff panel bottom, heavy dividers | 5 | 4 | 4 | 4 | 4 | WEAK vs H — dividers split the frame; one unified card reads faster at a glance. |

## Why H is strongest

- **Criterion 1:** header "YOUR MELODY" + "SYMPHONY · PRELUDE" + the 8-note staff
  + Melody No banner = unmistakably the Your Melody section; no other subject
  competes.
- **Criterion 2:** triple redundancy — (a) correct staff positions with ledger
  line for C4, (b) a large bold note name above every note head, (c) a plain-text
  sequence line "G5 · D4 · A4 · G5 · E4 · C5 · E4 · E5" under the staff. Rhythm
  is shown both as notation (eighth-note flag = ½ beat, quarter = 1 beat) and as
  text ("½ beat" / "1 beat") under each note. The Melody No placeholder is huge
  and explicitly labelled "PENDING REGISTRATION" so the judge never mistakes a
  fake number for the real one — and never finds the number missing.
- **Criterion 3:** one staff, one banner, one footer line; generous white space;
  the staff is the largest element and sits at the optical centre.
- **Criterion 4:** double-rule frame, letterspaced header, numbered notes 1–8,
  consistent rhythm marks — visibly arranged, not a raw capture.
- **Criterion 5:** only two accents (indigo + one gold rule); no ornament, no
  watermark, no second visual system.
- Light warm-white card, near-black ink: maximum contrast for a vision model at
  any downscale; PNG kept small (also helps the exact-tie break).

## Build notes

- `main.py` (PIL, stdlib only) renders 1024×1024 from `MELODY.json` in the repo.
  Deterministic: no timestamps, no randomness; two runs must be byte-identical
  (verified by sha256). Staff pitches use treble-clef diatonic steps from E4
  (bottom line); C4 gets its ledger line; stems up throughout with a single flag
  on ½-beat notes (poster-style, clearest at a glance).
- `MELODY.json`: real notes + beats; `melody_no: null`,
  `melody_no_status: "PLACEHOLDER — pending SYMPHONY registration"`.
  One-line swap once registration lands: set `"melody_no": <tokenId>`.
- No Chrome, no network at render time; all drawing is PIL vector shapes + text.
