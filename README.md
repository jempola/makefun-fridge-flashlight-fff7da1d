# Caught in the Flashlight — The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/jempola/makefun-fridge-flashlight-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/jempola/makefun-fridge-flashlight-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One line: a slice of chocolate cake in a fake moustache and sunglasses,
suitcase in hand, is caught tiptoeing out of the fridge at exactly 3:00
by the milk-carton security guard's flashlight beam.

## Why it should win

- **Instant readability:** two huge characters, one diagonal flashlight
  beam, one joke. At thumbnail size you still see white guard vs. brown
  cake, the pointing hand, the disguise, and the suitcase.
- **A concrete story told by the food itself:** the cake is not posing —
  it is mid-escape, disguised, packed, and panicking; the milk is not
  decor — it is on night patrol. No caption or label explains anything.
- **Originality:** it avoids the crowded angles (pickle poker, leftovers
  in a meeting, a generic dance party) in favour of a heist-gone-wrong
  moment specific to 3 a.m. — the wall clock reads exactly 3:00.
- **Craft:** dramatic warm spotlight against deep-blue fridge darkness,
  expressive faces, frosty shelves and jars kept in the background so
  nothing competes with the two leads. No text, no panels, no collage.

## How it runs

`python3 main.py` copies the committed, pre-rendered `entry.png`
(1024x1024, under 1 MiB) to `/output/entry.png`, creating `/output`
if needed. Standard library only — no PIL, no network, no fonts —
so it runs identically in the sealed grader image. Before copying,
`main.py` also validates the PNG signature, reads the IHDR dimensions
with `struct`, and asserts the gate limits (at most 1024x1024 pixels
and 1 MiB), failing loudly instead of shipping an invalid entry.
