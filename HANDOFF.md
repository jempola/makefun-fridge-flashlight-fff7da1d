# HANDOFF — u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

Builder-only build. Parent bundles/checks/submits. No GitHub repo created,
no API key/keypair/credentials touched, no money spent (free entry).

## Concept chosen

**"Caught in the Flashlight"** — a slice of chocolate layer cake wearing a
fake moustache and sunglasses, tiny suitcase in hand, frozen mid-tiptoe in
the flashlight beam of a stern milk-carton security guard (blue guard cap,
accusing pointing hand) inside a dark fridge; wall clock reads exactly 3:00.

Three variants were generated and viewed:

1. **Cake caught by milk guard (CHOSEN)** — two huge characters, one diagonal
   beam, disguise + suitcase + panic face; joke lands in two seconds and at
   thumbnail size; avoids pickle-poker / leftovers-meeting clichés.
2. Dance party frozen, pickle still dancing — bright and readable, but the
   party/pickle angle is the crowded generic one; five characters compete.
3. Yogurt funeral — charming and original, but sadder than funny and the
   "expired" story needs a beat longer to read; weaker pairwise punch.

## Files (scratch dir)

- `entry.png` — final artwork, pre-rendered and committed beside main.py
- `main.py` — stdlib only (os/shutil/struct/sys), no third-party imaging
  library, no network; validates PNG signature + IHDR dims + gate limits,
  copies entry.png to /output/entry.png (creates /output).
  Written with write tool + genuine follow-up edits (header validation).
- `README.md` — title, one-line joke, why it wins, how it runs;
  write + genuine second edit.
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet A8qPPcak5gg9Z3GafxMzPd7c7s63u3CjCtM7D7tGwr1D
- `variants/` — the 3 generated candidates (1600x1600 originals);
  do NOT commit these to the entry repo.

## Image specs

- Dimensions: 1024x1024 (resized from 1600x1600, 256-color quantized locally;
  quantization artifacts not visible on inspection)
- Bytes: 591,687 (gate: at most 1,048,576) ✓
- sha256: 97db80927778280b373059cdcc3255ca63627b5f8af45600d96f0d4cf9b4d793
- No text/labels/watermark; only the 3:00 clock numerals.

## Playtest

Ran `python3 main.py` from the scratch dir (twice, incl. after final edit):

    wrote /output/entry.png (1024x1024, 591687 bytes)

Verified /output/entry.png: valid PNG signature, IHDR dims (1024, 1024),
591,687 bytes < 1 MiB, sha256 identical to committed entry.png.
Final image viewed again: thumbnail readability strong — white guard,
warm beam, brown disguised cake with suitcase all read instantly;
expressions and clock clear at full size.

## Suggested submission title (no dollar sign)

Caught in the Flashlight: The Cake Tried to Leave at 3 A.M.
